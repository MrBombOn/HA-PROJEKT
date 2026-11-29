"""Minimal synthetic SSL smoke-test POC for HA-PROJEKT (2026-ST-02).

This module implements:
- Strict normal-only preprocessing & leakage guards (FR-03, FR-07, FR-08, BR-02).
- Model A: Masked Denoising Autoencoder (Masked DAE) with per-feature residual attribution (FR-19).
- Model B: NeuTraL AD with learnable transformations and Deterministic Contrastive Loss (DCL).
- Validation-only normal FPR threshold calibration (ADR-004, threshold symbol gamma != temp tau).
- Explicit separation of Average Precision (AP) vs trapezoidal PR-AUC, and validation-calibrated
  test TPR/FPR vs ROC-derived TPR@FPR.

Note: Runs strictly on synthetic smoke data. It does NOT report CIC-IDS2017 metrics.
"""

from __future__ import annotations

import json
import math
import random
from dataclasses import dataclass

import numpy as np
import torch
import torch.nn.functional as F
from sklearn.metrics import (
    auc,
    average_precision_score,
    precision_recall_curve,
    roc_auc_score,
    roc_curve,
)
from sklearn.preprocessing import RobustScaler
from torch import nn

METADATA_COLUMNS = frozenset(
    {
        "flow id",
        "source ip",
        "src ip",
        "destination ip",
        "dst ip",
        "timestamp",
    }
)

FORBIDDEN_LABEL_COLUMNS = frozenset(
    {
        "label",
        "labels",
        "target",
        "class",
        "y",
        "attack_cat",
        "attack_category",
        "is_attack",
    }
)


def set_seed(seed: int = 42) -> None:
    """Fix RNG seeds across Python, NumPy, and PyTorch for reproducibility."""
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)


@dataclass(frozen=True)
class PreparedSplits:
    """Leakage-free scaled feature matrices and binary test labels."""

    feature_names: list[str]
    train_normal: np.ndarray
    val_normal: np.ndarray
    test_x: np.ndarray
    test_y: np.ndarray
    scaler: RobustScaler


def _validate_labels(labels: np.ndarray | None, split_name: str, expected_rows: int) -> np.ndarray:
    """Validate label array: non-null, 1D, exact integer dtype, and matching row count."""
    if labels is None:
        raise ValueError(f"Missing label array for split '{split_name}'.")
    arr = np.asarray(labels)
    if arr.ndim != 1:
        raise ValueError(f"Expected 1D label array for '{split_name}', got shape {arr.shape}.")
    if arr.shape[0] == 0:
        raise ValueError(f"Label array for '{split_name}' cannot be empty.")
    if arr.shape[0] != expected_rows:
        raise ValueError(
            f"Row count mismatch for '{split_name}': features have {expected_rows} rows, "
            f"labels have {arr.shape[0]}."
        )
    if not np.issubdtype(arr.dtype, np.integer):
        raise ValueError(
            f"Invalid label dtype for '{split_name}': got {arr.dtype}; "
            "exact integer binary labels {0, 1} are required."
        )
    return arr.astype(np.int64, copy=False)


def _validate_and_filter_matrix(
    rows: np.ndarray,
    column_names: list[str],
) -> tuple[np.ndarray, list[str]]:
    arr = np.asarray(rows)
    if arr.ndim != 2:
        raise ValueError(f"Expected 2D feature matrix, got shape {arr.shape}.")
    if arr.shape[0] == 0:
        raise ValueError("Input split must contain at least one row.")
    if arr.shape[1] != len(column_names):
        raise ValueError(
            f"Column count mismatch: matrix has {arr.shape[1]}, names has {len(column_names)}."
        )

    cleaned_names: list[str] = []
    seen_lower: set[str] = set()
    for raw_name in column_names:
        stripped = raw_name.strip()
        if not stripped:
            raise ValueError("Feature column names must be non-empty strings.")
        lowered = stripped.lower()
        if lowered in seen_lower:
            raise ValueError(f"Duplicate feature column name detected: '{stripped}'.")
        seen_lower.add(lowered)
        if lowered in FORBIDDEN_LABEL_COLUMNS:
            raise ValueError(
                f"BR-02 label leakage violation: label column '{stripped}' "
                "must not appear inside feature columns."
            )
        cleaned_names.append(stripped)

    keep_idx = [i for i, name in enumerate(cleaned_names) if name.lower() not in METADATA_COLUMNS]
    if not keep_idx:
        raise ValueError("No numeric feature columns remain after removing metadata columns.")

    filtered = np.asarray(arr[:, keep_idx], dtype=np.float32)
    if not np.all(np.isfinite(filtered)):
        raise ValueError("Input contains NaN or Inf values; sanitize or reject before training.")
    kept_names = [cleaned_names[i] for i in keep_idx]
    return filtered, kept_names


def prepare_splits(
    train_x: np.ndarray,
    train_y: np.ndarray | None,
    val_x: np.ndarray,
    val_y: np.ndarray | None,
    test_x: np.ndarray,
    test_y: np.ndarray | None,
    column_names: list[str],
) -> PreparedSplits:
    """Validate normal-only invariants and fit RobustScaler strictly on train_normal."""
    tr_clean, feat_names = _validate_and_filter_matrix(train_x, column_names)
    va_clean, va_names = _validate_and_filter_matrix(val_x, column_names)
    te_clean, te_names = _validate_and_filter_matrix(test_x, column_names)

    if feat_names != va_names or feat_names != te_names:
        raise ValueError("Feature column mismatch across splits.")

    train_y_arr = _validate_labels(train_y, "train_normal", tr_clean.shape[0])
    val_y_arr = _validate_labels(val_y, "val_normal", va_clean.shape[0])
    test_y_arr = _validate_labels(test_y, "test", te_clean.shape[0])

    if np.any(train_y_arr != 0):
        raise ValueError("FR-07 violation: train_normal must contain zero attack samples (label != 0).")
    if np.any(val_y_arr != 0):
        raise ValueError("ADR-004 violation: val_normal must contain zero attack samples (label != 0).")
    if not set(np.unique(test_y_arr).tolist()).issubset({0, 1}):
        raise ValueError("test_y must contain binary labels {0, 1}.")

    scaler = RobustScaler()
    tr_scaled = scaler.fit_transform(tr_clean).astype(np.float32)
    va_scaled = scaler.transform(va_clean).astype(np.float32)
    te_scaled = scaler.transform(te_clean).astype(np.float32)

    return PreparedSplits(
        feature_names=feat_names,
        train_normal=tr_scaled,
        val_normal=va_scaled,
        test_x=te_scaled,
        test_y=test_y_arr,
        scaler=scaler,
    )


class MaskedDAE(nn.Module):
    """Model A: Masked Denoising Autoencoder for tabular anomaly detection."""

    def __init__(
        self,
        in_features: int,
        hidden_dim: int = 32,
        latent_dim: int = 12,
        mask_prob: float = 0.25,
        noise_std: float = 0.1,
    ) -> None:
        super().__init__()
        if in_features < 1 or hidden_dim < 1 or latent_dim < 1:
            raise ValueError("in_features, hidden_dim, and latent_dim must be positive integers.")
        if not (math.isfinite(mask_prob) and 0.0 <= mask_prob < 1.0):
            raise ValueError("mask_prob must be finite and in [0.0, 1.0).")
        if not (math.isfinite(noise_std) and noise_std >= 0.0):
            raise ValueError("noise_std must be finite and >= 0.0.")

        self.in_features = in_features
        self.mask_prob = mask_prob
        self.noise_std = noise_std
        self.encoder = nn.Sequential(
            nn.Linear(in_features, hidden_dim),
            nn.GELU(),
            nn.Linear(hidden_dim, latent_dim),
            nn.GELU(),
        )
        self.decoder = nn.Sequential(
            nn.Linear(latent_dim, hidden_dim),
            nn.GELU(),
            nn.Linear(hidden_dim, in_features),
        )

    def corrupt(self, x: torch.Tensor) -> torch.Tensor:
        """Apply m ~ Bernoulli(p) mask indicator and Gaussian noise: x_tilde = (1 - m) * x + eps."""
        mask = (torch.rand_like(x) < self.mask_prob).float()
        noise = torch.randn_like(x) * self.noise_std
        return (1.0 - mask) * x + noise

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.decoder(self.encoder(x))

    def training_loss(self, x: torch.Tensor) -> torch.Tensor:
        corrupted = self.corrupt(x)
        recon = self.forward(corrupted)
        return F.mse_loss(recon, x)

    @torch.no_grad()
    def anomaly_score(self, x: torch.Tensor) -> torch.Tensor:
        """Deterministic inference score on clean input (no masking, no noise)."""
        self.eval()
        recon = self.forward(x)
        return torch.mean((recon - x) ** 2, dim=-1)

    @torch.no_grad()
    def explain_top_k(
        self,
        x_single: torch.Tensor,
        feature_names: list[str],
        k: int = 5,
    ) -> list[tuple[str, float]]:
        if k < 1:
            raise ValueError("k must be a positive integer.")
        self.eval()
        if x_single.ndim == 1:
            x_single = x_single.unsqueeze(0)
        if x_single.shape[0] != 1 or x_single.shape[1] != len(feature_names):
            raise ValueError(
                f"Expected single sample matching {len(feature_names)} features, "
                f"got shape {tuple(x_single.shape)}."
            )
        recon = self.forward(x_single)
        residuals = ((recon - x_single) ** 2).squeeze(0).cpu().numpy()
        top_idx = np.argsort(-residuals)[: min(k, len(feature_names))]
        return [(feature_names[i], float(residuals[i])) for i in top_idx]


class NeuTraLAD(nn.Module):
    """Model B: NeuTraL AD with K learnable transforms and Deterministic Contrastive Loss."""

    def __init__(
        self,
        in_features: int,
        num_transforms: int = 5,
        hidden_dim: int = 32,
        embed_dim: int = 16,
        temperature: float = 0.2,
    ) -> None:
        super().__init__()
        if in_features < 1 or hidden_dim < 1 or embed_dim < 1:
            raise ValueError("in_features, hidden_dim, and embed_dim must be positive integers.")
        if num_transforms < 2:
            raise ValueError("NeuTraL AD requires at least 2 learnable transformations.")
        if not (math.isfinite(temperature) and temperature > 0.0):
            raise ValueError("temperature (tau) must be finite and strictly positive.")

        self.in_features = in_features
        self.num_transforms = num_transforms
        self.temperature = temperature
        self.transforms = nn.ModuleList(
            [
                nn.Sequential(
                    nn.Linear(in_features, hidden_dim),
                    nn.GELU(),
                    nn.Linear(hidden_dim, in_features),
                )
                for _ in range(num_transforms)
            ]
        )
        self.encoder = nn.Sequential(
            nn.Linear(in_features, hidden_dim),
            nn.GELU(),
            nn.Linear(hidden_dim, embed_dim),
        )

    def dcl_per_sample(self, x: torch.Tensor) -> torch.Tensor:
        """Compute Deterministic Contrastive Loss per sample (Qiu et al., ICML 2021)."""
        z0 = F.normalize(self.encoder(x), dim=-1)
        zk_list = [F.normalize(self.encoder(t(x)), dim=-1) for t in self.transforms]
        zk = torch.stack(zk_list, dim=1)

        # Positive logits: sim(z_k, z_0) / tau -> (batch, K)
        pos_logits = torch.sum(zk * z0.unsqueeze(1), dim=-1) / self.temperature

        # Pairwise transformed logits: sim(z_k, z_l) / tau -> (batch, K, K), l != k
        pair_logits = torch.bmm(zk, zk.transpose(1, 2)) / self.temperature
        eye_mask = torch.eye(self.num_transforms, device=x.device, dtype=torch.bool).unsqueeze(0)
        pair_logits = pair_logits.masked_fill(eye_mask, float("-inf"))

        # Log-sum-exp over {z_0} U {z_l : l != k}
        all_logits = torch.cat([pos_logits.unsqueeze(-1), pair_logits], dim=-1)
        log_denom = torch.logsumexp(all_logits, dim=-1)
        return torch.sum(log_denom - pos_logits, dim=-1)

    def training_loss(self, x: torch.Tensor) -> torch.Tensor:
        return torch.mean(self.dcl_per_sample(x))

    @torch.no_grad()
    def anomaly_score(self, x: torch.Tensor) -> torch.Tensor:
        self.eval()
        return self.dcl_per_sample(x)


def train_ssl_model(
    model: MaskedDAE | NeuTraLAD,
    train_normal: np.ndarray,
    epochs: int = 25,
    batch_size: int = 64,
    lr: float = 1e-3,
) -> None:
    """Train an SSL model exclusively on normal training samples."""
    if epochs < 1 or batch_size < 1:
        raise ValueError("epochs and batch_size must be positive integers.")
    if not (math.isfinite(lr) and lr > 0.0):
        raise ValueError("lr must be finite and strictly positive.")
    arr = np.asarray(train_normal, dtype=np.float32)
    if arr.ndim != 2 or arr.shape[0] == 0:
        raise ValueError("train_normal must be a non-empty 2D array.")
    if not np.all(np.isfinite(arr)):
        raise ValueError("train_normal contains non-finite values.")

    model.train()
    optimizer = torch.optim.AdamW(model.parameters(), lr=lr, weight_decay=1e-4)
    tensor_x = torch.from_numpy(arr)
    n = tensor_x.shape[0]

    for _ in range(epochs):
        perm = torch.randperm(n)
        for start in range(0, n, batch_size):
            batch = tensor_x[perm[start : start + batch_size]]
            optimizer.zero_grad()
            loss = model.training_loss(batch)
            loss.backward()
            optimizer.step()


def calibrate_threshold(val_normal_scores: np.ndarray, target_fpr: float = 0.05) -> float:
    """Calibrate decision threshold gamma strictly on validation normal scores (ADR-004)."""
    if not (math.isfinite(target_fpr) and 0.0 < target_fpr < 1.0):
        raise ValueError("target_fpr must be finite and lie strictly in (0, 1).")
    scores_arr = np.asarray(val_normal_scores, dtype=np.float64)
    if scores_arr.ndim != 1 or scores_arr.size == 0:
        raise ValueError("val_normal_scores must be a non-empty 1D array.")
    if not np.all(np.isfinite(scores_arr)):
        raise ValueError("val_normal_scores contains non-finite values.")
    return float(np.quantile(scores_arr, 1.0 - target_fpr))


def evaluate_binary(
    y_true: np.ndarray,
    scores: np.ndarray,
    threshold_gamma: float,
    target_val_fpr: float | None = None,
) -> dict[str, float | bool]:
    """Compute AUROC, Average Precision (AP), trapezoidal PR-AUC, and thresholded vs ROC TPR/FPR.

    Decision rule: alert (1) iff score >= threshold_gamma (inclusive upper-tail boundary).
    Handles single-class test sets cleanly by returning NaN for ranking metrics + warning flag.
    """
    scores_arr = np.asarray(scores, dtype=np.float64)
    if scores_arr.ndim != 1 or scores_arr.size == 0:
        raise ValueError("scores must be a non-empty 1D array.")
    if not np.all(np.isfinite(scores_arr)):
        raise ValueError("Anomaly scores contain non-finite values.")
    if not math.isfinite(threshold_gamma):
        raise ValueError("threshold_gamma must be finite.")
    if target_val_fpr is not None and not (math.isfinite(target_val_fpr) and 0.0 < target_val_fpr < 1.0):
        raise ValueError("target_val_fpr must be finite and in (0, 1) when provided.")

    y_arr = _validate_labels(y_true, "y_true", scores_arr.shape[0])
    if not set(np.unique(y_arr).tolist()).issubset({0, 1}):
        raise ValueError("y_true must contain binary labels {0, 1}.")

    preds = (scores_arr >= threshold_gamma).astype(np.int64)
    neg_mask = y_arr == 0
    pos_mask = y_arr == 1
    has_neg = bool(np.any(neg_mask))
    has_pos = bool(np.any(pos_mask))

    observed_test_fpr = float(np.mean(preds[neg_mask])) if has_neg else math.nan
    tpr_at_val_threshold = float(np.mean(preds[pos_mask])) if has_pos else math.nan

    single_class = not (has_neg and has_pos)
    if single_class:
        auroc = math.nan
        avg_precision = math.nan
        pr_auc_trap = math.nan
        roc_tpr_at_target = math.nan
    else:
        auroc = float(roc_auc_score(y_arr, scores_arr))
        avg_precision = float(average_precision_score(y_arr, scores_arr))
        prec_curve, rec_curve, _ = precision_recall_curve(y_arr, scores_arr)
        pr_auc_trap = float(auc(rec_curve, prec_curve))
        if target_val_fpr is not None:
            fpr_curve, tpr_curve, _ = roc_curve(y_arr, scores_arr)
            roc_tpr_at_target = float(np.interp(target_val_fpr, fpr_curve, tpr_curve))
        else:
            roc_tpr_at_target = math.nan

    return {
        "auroc": auroc,
        "average_precision": avg_precision,
        "pr_auc_trapezoidal": pr_auc_trap,
        "threshold_gamma": float(threshold_gamma),
        "target_val_fpr": float(target_val_fpr) if target_val_fpr is not None else math.nan,
        "observed_test_fpr": observed_test_fpr,
        "tpr_at_val_threshold": tpr_at_val_threshold,
        "roc_tpr_at_target_fpr": roc_tpr_at_target,
        "single_class_warning": single_class,
    }


def make_synthetic_smoke_dataset(
    n_train: int = 500,
    n_val: int = 200,
    n_test_normal: int = 200,
    n_test_attack: int = 100,
    n_features: int = 12,
    seed: int = 42,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray, list[str]]:
    """Generate synthetic normal vs shifted-attack data purely for software contract testing."""
    rng = np.random.default_rng(seed)
    cov_base = rng.normal(0.0, 0.4, size=(n_features, n_features))

    def sample_normal(n: int) -> np.ndarray:
        z = rng.normal(0.0, 1.0, size=(n, n_features))
        return (z @ cov_base.T + rng.normal(0.0, 0.15, size=(n, n_features))).astype(np.float32)

    train_x = sample_normal(n_train)
    val_x = sample_normal(n_val)
    test_norm = sample_normal(n_test_normal)

    test_atk = sample_normal(n_test_attack)
    # Shift first 3 features to simulate anomalous network flow deviations
    test_atk[:, :3] += rng.normal(3.0, 0.5, size=(n_test_attack, 3)).astype(np.float32)

    test_x = np.vstack([test_norm, test_atk])
    test_y = np.concatenate(
        [np.zeros(n_test_normal, dtype=np.int64), np.ones(n_test_attack, dtype=np.int64)]
    )
    col_names = [f"feat_{i}" for i in range(n_features)]
    return (
        train_x,
        np.zeros(n_train, dtype=np.int64),
        val_x,
        np.zeros(n_val, dtype=np.int64),
        test_x,
        test_y,
        col_names,
    )


def run_synthetic_smoke(seed: int = 42, target_fpr: float = 0.05) -> dict[str, object]:
    """Run an end-to-end synthetic smoke check of both SSL models."""
    set_seed(seed)
    tr_x, tr_y, va_x, va_y, te_x, te_y, cols = make_synthetic_smoke_dataset(seed=seed)
    splits = prepare_splits(tr_x, tr_y, va_x, va_y, te_x, te_y, cols)
    n_feat = splits.train_normal.shape[1]

    dae = MaskedDAE(in_features=n_feat)
    train_ssl_model(dae, splits.train_normal, epochs=20)
    dae_val = dae.anomaly_score(torch.from_numpy(splits.val_normal)).numpy()
    dae_gamma = calibrate_threshold(dae_val, target_fpr=target_fpr)
    dae_test = dae.anomaly_score(torch.from_numpy(splits.test_x)).numpy()
    dae_metrics = evaluate_binary(splits.test_y, dae_test, dae_gamma, target_val_fpr=target_fpr)

    neutral = NeuTraLAD(in_features=n_feat)
    train_ssl_model(neutral, splits.train_normal, epochs=20)
    neutral_val = neutral.anomaly_score(torch.from_numpy(splits.val_normal)).numpy()
    neutral_gamma = calibrate_threshold(neutral_val, target_fpr=target_fpr)
    neutral_test = neutral.anomaly_score(torch.from_numpy(splits.test_x)).numpy()
    neutral_metrics = evaluate_binary(
        splits.test_y, neutral_test, neutral_gamma, target_val_fpr=target_fpr
    )

    top5 = dae.explain_top_k(torch.from_numpy(splits.test_x[-1]), splits.feature_names, k=5)

    return {
        "dataset": "SYNTHETIC_SMOKE_ONLY_NOT_CICIDS2017",
        "seed": seed,
        "target_val_fpr": target_fpr,
        "models": {
            "masked_dae": dae_metrics,
            "neutral_ad_dcl": neutral_metrics,
        },
        "sample_attack_top5_features": top5,
    }


if __name__ == "__main__":
    summary = run_synthetic_smoke()
    print(json.dumps(summary, indent=2))
