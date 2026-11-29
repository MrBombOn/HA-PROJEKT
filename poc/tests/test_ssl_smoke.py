"""Contract tests for the synthetic SSL smoke-test POC."""

from __future__ import annotations

import ast
from pathlib import Path

import numpy as np
import pytest
import torch

from poc.ssl_smoke import (
    MaskedDAE,
    NeuTraLAD,
    calibrate_threshold,
    make_synthetic_smoke_dataset,
    prepare_splits,
    run_synthetic_smoke,
    set_seed,
    train_ssl_model,
)


def test_train_normal_rejects_attack_labels() -> None:
    tr_x, tr_y, va_x, va_y, te_x, te_y, cols = make_synthetic_smoke_dataset(
        n_train=40, n_val=20, n_test_normal=20, n_test_attack=10, n_features=6
    )
    tr_y[0] = 1
    with pytest.raises(ValueError, match="FR-07"):
        prepare_splits(tr_x, tr_y, va_x, va_y, te_x, te_y, cols)


def test_metadata_columns_excluded_and_nan_rejected() -> None:
    tr_x, tr_y, va_x, va_y, te_x, te_y, cols = make_synthetic_smoke_dataset(
        n_train=40, n_val=20, n_test_normal=20, n_test_attack=10, n_features=6
    )
    cols_with_meta = ["Flow ID", "Source IP", *cols[2:]]
    splits = prepare_splits(tr_x, tr_y, va_x, va_y, te_x, te_y, cols_with_meta)
    assert "Flow ID" not in splits.feature_names
    assert "Source IP" not in splits.feature_names
    assert splits.train_normal.shape[1] == 4

    bad_tr = tr_x.copy()
    bad_tr[0, 3] = np.nan
    with pytest.raises(ValueError, match="NaN or Inf"):
        prepare_splits(bad_tr, tr_y, va_x, va_y, te_x, te_y, cols_with_meta)


def test_scaler_fit_only_on_train_normal() -> None:
    tr_x, tr_y, va_x, va_y, te_x, te_y, cols = make_synthetic_smoke_dataset(
        n_train=60, n_val=20, n_test_normal=20, n_test_attack=10, n_features=6
    )
    splits_a = prepare_splits(tr_x, tr_y, va_x, va_y, te_x, te_y, cols)

    extreme_test_x = te_x.copy()
    extreme_test_x *= 1000.0
    splits_b = prepare_splits(tr_x, tr_y, va_x, va_y, extreme_test_x, te_y, cols)

    np.testing.assert_allclose(splits_a.scaler.center_, splits_b.scaler.center_)
    np.testing.assert_allclose(splits_a.scaler.scale_, splits_b.scaler.scale_)
    np.testing.assert_allclose(splits_a.val_normal, splits_b.val_normal)


def test_masked_dae_scores_and_top_k_explainability() -> None:
    set_seed(7)
    tr_x, tr_y, va_x, va_y, te_x, te_y, cols = make_synthetic_smoke_dataset(
        n_train=150, n_val=50, n_test_normal=40, n_test_attack=20, n_features=8, seed=7
    )
    splits = prepare_splits(tr_x, tr_y, va_x, va_y, te_x, te_y, cols)
    model = MaskedDAE(in_features=8)
    train_ssl_model(model, splits.train_normal, epochs=15)

    scores_1 = model.anomaly_score(torch.from_numpy(splits.test_x)).numpy()
    scores_2 = model.anomaly_score(torch.from_numpy(splits.test_x)).numpy()
    assert np.all(np.isfinite(scores_1))
    np.testing.assert_allclose(scores_1, scores_2)

    top_k = model.explain_top_k(torch.from_numpy(splits.test_x[-1]), splits.feature_names, k=5)
    assert len(top_k) == 5
    top_names = {name for name, _ in top_k}
    assert any(shifted in top_names for shifted in ("feat_0", "feat_1", "feat_2"))


def test_neutral_ad_dcl_deterministic_scoring() -> None:
    set_seed(11)
    tr_x, tr_y, va_x, va_y, te_x, te_y, cols = make_synthetic_smoke_dataset(
        n_train=150, n_val=50, n_test_normal=40, n_test_attack=20, n_features=8, seed=11
    )
    splits = prepare_splits(tr_x, tr_y, va_x, va_y, te_x, te_y, cols)
    model = NeuTraLAD(in_features=8, num_transforms=4)
    train_ssl_model(model, splits.train_normal, epochs=15)

    batch_scores = model.anomaly_score(torch.from_numpy(splits.test_x)).numpy()
    single_score = model.anomaly_score(torch.from_numpy(splits.test_x[0:1])).numpy()[0]
    assert np.all(np.isfinite(batch_scores))
    assert np.isclose(batch_scores[0], single_score, atol=1e-5)


def test_threshold_calibrated_only_on_val_normal() -> None:
    val_scores = np.linspace(0.0, 1.0, 101)
    tau = calibrate_threshold(val_scores, target_fpr=0.05)
    assert np.isclose(tau, 0.95)


def test_run_synthetic_smoke_completes() -> None:
    res = run_synthetic_smoke(seed=42, target_fpr=0.05)
    assert res["dataset"] == "SYNTHETIC_SMOKE_ONLY_NOT_CICIDS2017"
    models = res["models"]
    assert isinstance(models, dict)
    assert models["masked_dae"]["auroc"] > 0.8
    assert models["neutral_ad_dcl"]["auroc"] > 0.7


def test_no_forbidden_classical_baselines_in_poc() -> None:
    src = Path(__file__).resolve().parents[1] / "ssl_smoke.py"
    tree = ast.parse(src.read_text(encoding="utf-8"))
    forbidden = {"IsolationForest", "OneClassSVM", "LocalOutlierFactor", "PCA", "KMeans"}
    found: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom):
            for alias in node.names:
                if alias.name in forbidden:
                    found.add(alias.name)
        elif isinstance(node, ast.Name) and node.id in forbidden:
            found.add(node.id)
    assert not found, f"Forbidden classical baseline symbols found: {sorted(found)}"
