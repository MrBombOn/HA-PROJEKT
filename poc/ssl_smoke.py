"""Minimal synthetic SSL smoke-test POC for HA-PROJEKT (2026-ST-02).

This module implements:
- Strict normal-only preprocessing & leakage guards (FR-03, FR-07, FR-08).
- Model A: Masked Denoising Autoencoder (Masked DAE) with per-feature residual attribution (FR-19).
- Model B: NeuTraL AD with learnable transformations and Deterministic Contrastive Loss (DCL).
- Validation-only normal FPR threshold calibration (ADR-004).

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
from sklearn.metrics import average_precision_score, roc_auc_score
from sklearn.preprocessing import RobustScaler
from torch import nn

METADATA_COLUMNS = frozenset(
    {
        "Flow ID",
        "Source IP",
        "Src IP",
        "Destination IP",
        "Dst IP",
        "Timestamp",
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


def _validate_and_filter_matrix(
    rows: np.ndarray,
    column_names: list[str],
) -> tuple[np.ndarray, list[str]]:
    if rows.ndim != 2:
        raise ValueError(f"Expected 2D feature matrix, got shape {rows.shape}.")
    if rows.shape[0] == 0:
        raise ValueError("Input split must contain at least one row.")
    if rows.shape[1] != len(column_names):
        raise ValueError(
            f"Column count mismatch: matrix has {rows.shape[1]}, names has {len(column_names)}."
        )

    keep_idx = [i for i, name in enumerate(column_names) if name not in METADATA_COLUMNS]
    if not keep_idx:
        raise ValueError("No numeric feature columns remain after removing metadata columns.")

    filtered = np.asarray(rows[:, keep_idx], dtype=np.float32)
    if not np.all(np.isfinite(filtered)):
        raise ValueError("Input contains NaN or Inf values; sanitize or reject before training.")
    kept_names = [column_names[i] for i in keep_idx]
    return filtered, kept_names


def prepare_splits(
    train_x: np.ndarray,
    train_y: np.ndarray,
    val_x: np.ndarray,
    val_y: np.ndarray,
    test_x: np.ndarray,
    test_y: np.ndarray,
    column_names: list[str],
) -> PreparedSplits:
    """Validate normal-only invariants and fit RobustScaler strictly on train_normal."""
    train_y_arr = np.asarray(train_y, dtype=np.int64)
    val_y_arr = np.asarray(val_y, dtype=np.int64)
    test_y_arr = np.asarray(test_y, dtype=np.int64)

    if np.any(train_y_arr != 0):
        raise ValueError("FR-07 violation: train_normal must contain zero attack samples (label != 0).")
    if np.any(val_y_arr != 0):
        raise ValueError("ADR-004 violation: val_normal must contain zero attack samples (label != 0).")
    if not set(np.unique(test_y_arr).tolist()).issubset({0, 1}):
        raise ValueError("test_y must contain binary labels {0, 1}.")

    tr_clean, feat_names = _validate_and_filter_matrix(train_x, column_names)
    va_clean, va_names = _validate_and_filter_matrix(val_x, column_names)
    te_clean, te_names = _validate_and_filter_matrix(test_x, column_names)

    if feat_names != va_names or feat_names != te_names:
        raise ValueError("Feature column mismatch across splits.")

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
        keep_mask = (torch.rand_like(x) > self.mask_prob).float()
        noise = torch.randn_like(x) * self.noise_std
        return x * keep_mask + noise

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.decoder(self.encoder(x))

    def training_loss(self, x: torch.Tensor) -> torch.Tensor:
        corrupted = self.corrupt(x)
        recon = self.forward(corrupted)
        return F.mse_loss(recon, x)

    @torch.no_grad()
    def anomaly_score(self, x: torch.Tensor) -> torch.Tensor:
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
        self.eval()
        if x_single.ndim == 1:
            x_single = x_single.unsqueeze(0)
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
        if num_transforms < 2:
            raise ValueError("NeuTraL AD requires at least 2 learnable transformations.")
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
        # Shape: (batch, K, embed_dim)
        zk = torch.stack(zk_list, dim=1)

        # Positive logits: sim(z_k, z_0) / tau -> (batch, K)
        pos_logits = torch.sum(zk * z0.unsqueeze(1), dim=-1) / self.temperature

        # Pairwise transformed logits: sim(z_k, z_l) / tau -> (batch, K, K)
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
    model.train()
    optimizer = torch.optim.AdamW(model.parameters(), lr=lr, weight_decay=1e-4)
    tensor_x = torch.from_numpy(train_normal)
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
    """Calibrate decision threshold strictly on validation normal scores (ADR-004)."""
    if not (0.0 < target_fpr < 1.0):
        raise ValueError("target_fpr must lie strictly in (0, 1).")
    if val_normal_scores.size == 0:
        raise ValueError("val_normal_scores cannot be empty.")
    return float(np.quantile(val_normal_scores, 1.0 - target_fpr))


def evaluate_binary(
    y_true: np.ndarray,
    scores: np.ndarray,
    threshold: float,
) -> dict[str, float]:
    """Compute AUROC, PR-AUC, and thresholded TPR/FPR."""
    if not np.all(np.isfinite(scores)):
        raise ValueError("Anomaly scores contain non-finite values.")
    preds = (scores >= threshold).astype(np.int64)
    neg_mask = y_true == 0
    pos_mask = y_true == 1
    fpr = float(np.mean(preds[neg_mask])) if np.any(neg_mask) else math.nan
    tpr = float(np.mean(preds[pos_mask])) if np.any(pos_mask) else math.nan
    return {
        "auroc": float(roc_auc_score(y_true, scores)),
        "pr_auc": float(average_precision_score(y_true, scores)),
        "threshold": float(threshold),
        "test_fpr": fpr,
        "test_tpr": tpr,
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
    dae_tau = calibrate_threshold(dae_val, target_fpr=target_fpr)
    dae_test = dae.anomaly_score(torch.from_numpy(splits.test_x)).numpy()
    dae_metrics = evaluate_binary(splits.test_y, dae_test, dae_tau)

    neutral = NeuTraLAD(in_features=n_feat)
    train_ssl_model(neutral, splits.train_normal, epochs=20)
    neutral_val = neutral.anomaly_score(torch.from_numpy(splits.val_normal)).numpy()
    neutral_tau = calibrate_threshold(neutral_val, target_fpr=target_fpr)
    neutral_test = neutral.anomaly_score(torch.from_numpy(splits.test_x)).numpy()
    neutral_metrics = evaluate_binary(splits.test_y, neutral_test, neutral_tau)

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
