"""Contract and regression tests for the synthetic SSL smoke-test POC."""

from __future__ import annotations

import ast
import math
from pathlib import Path

import numpy as np
import pytest
import torch

from poc.ssl_smoke import (
    MaskedDAE,
    NeuTraLAD,
    calibrate_threshold,
    evaluate_binary,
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


def test_label_dimensions_row_count_and_dtype_validation() -> None:
    tr_x, tr_y, va_x, va_y, te_x, te_y, cols = make_synthetic_smoke_dataset(
        n_train=30, n_val=15, n_test_normal=10, n_test_attack=5, n_features=6
    )
    # 2D label array rejected
    with pytest.raises(ValueError, match="1D label array"):
        prepare_splits(tr_x, tr_y.reshape(-1, 1), va_x, va_y, te_x, te_y, cols)

    # Row-count mismatch rejected
    with pytest.raises(ValueError, match="Row count mismatch"):
        prepare_splits(tr_x, tr_y[:-1], va_x, va_y, te_x, te_y, cols)

    # Missing (None) label array rejected
    with pytest.raises(ValueError, match="Missing label array"):
        prepare_splits(tr_x, None, va_x, va_y, te_x, te_y, cols)

    # Float labels rejected (prevents silent truncation such as 0.9 -> 0)
    float_test_y = te_y.astype(np.float64)
    float_test_y[0] = 0.9
    with pytest.raises(ValueError, match="Invalid label dtype"):
        prepare_splits(tr_x, tr_y, va_x, va_y, te_x, float_test_y, cols)

    # String labels rejected
    str_test_y = np.array(["0"] * len(te_y))
    with pytest.raises(ValueError, match="Invalid label dtype"):
        prepare_splits(tr_x, tr_y, va_x, va_y, te_x, str_test_y, cols)


def test_label_column_leakage_and_duplicate_feature_columns_rejected() -> None:
    tr_x, tr_y, va_x, va_y, te_x, te_y, cols = make_synthetic_smoke_dataset(
        n_train=30, n_val=15, n_test_normal=10, n_test_attack=5, n_features=6
    )
    leaked_cols = [*cols[:-1], " Label "]
    with pytest.raises(ValueError, match="label leakage"):
        prepare_splits(tr_x, tr_y, va_x, va_y, te_x, te_y, leaked_cols)

    dup_cols = ["feat_0", "FEAT_0", *cols[2:]]
    with pytest.raises(ValueError, match="Duplicate feature column"):
        prepare_splits(tr_x, tr_y, va_x, va_y, te_x, te_y, dup_cols)


def test_invalid_hyperparameters_rejected() -> None:
    with pytest.raises(ValueError, match="positive integers"):
        MaskedDAE(in_features=6, hidden_dim=0)
    with pytest.raises(ValueError, match="mask_prob"):
        MaskedDAE(in_features=6, mask_prob=1.0)
    with pytest.raises(ValueError, match="noise_std"):
        MaskedDAE(in_features=6, noise_std=-0.1)

    with pytest.raises(ValueError, match="at least 2"):
        NeuTraLAD(in_features=6, num_transforms=1)
    with pytest.raises(ValueError, match="temperature"):
        NeuTraLAD(in_features=6, temperature=0.0)
    with pytest.raises(ValueError, match="temperature"):
        NeuTraLAD(in_features=6, temperature=-0.5)

    dae = MaskedDAE(in_features=6)
    dummy = np.zeros((10, 6), dtype=np.float32)
    with pytest.raises(ValueError, match="epochs"):
        train_ssl_model(dae, dummy, epochs=0)
    with pytest.raises(ValueError, match="lr"):
        train_ssl_model(dae, dummy, lr=0.0)


def test_non_finite_scores_single_class_and_threshold_boundary() -> None:
    y = np.array([0, 0, 1, 1], dtype=np.int64)
    scores = np.array([0.1, 0.5, 0.5, 0.9], dtype=np.float64)

    # Non-finite scores rejected in both calibration and evaluation
    with pytest.raises(ValueError, match="non-finite"):
        calibrate_threshold(np.array([0.1, np.nan, 0.2]))
    with pytest.raises(ValueError, match="non-finite"):
        evaluate_binary(y, np.array([0.1, np.inf, 0.5, 0.9]), threshold_gamma=0.5)

    # Inclusive boundary: score == threshold_gamma -> alert (1)
    metrics = evaluate_binary(y, scores, threshold_gamma=0.5, target_val_fpr=0.5)
    assert np.isclose(metrics["observed_test_fpr"], 0.5)  # 1 of 2 negatives >= 0.5
    assert np.isclose(metrics["tpr_at_val_threshold"], 1.0)  # 2 of 2 positives >= 0.5
    assert metrics["single_class_warning"] is False

    # Single-class evaluation does not crash and marks ranking metrics NaN
    y_only_normal = np.array([0, 0, 0, 0], dtype=np.int64)
    sc_metrics = evaluate_binary(y_only_normal, scores, threshold_gamma=0.5, target_val_fpr=0.25)
    assert sc_metrics["single_class_warning"] is True
    assert math.isnan(float(sc_metrics["auroc"]))
    assert math.isnan(float(sc_metrics["average_precision"]))
    assert math.isnan(float(sc_metrics["pr_auc_trapezoidal"]))
    assert np.isclose(float(sc_metrics["observed_test_fpr"]), 0.75)


def test_average_precision_distinct_from_trapezoidal_pr_auc() -> None:
    # Small discrete score vector where step-wise AP and trapezoidal PR-AUC intentionally differ
    y = np.array([0, 1, 0, 1], dtype=np.int64)
    scores = np.array([0.1, 0.4, 0.6, 0.9], dtype=np.float64)
    metrics = evaluate_binary(y, scores, threshold_gamma=0.5, target_val_fpr=0.5)
    assert "average_precision" in metrics
    assert "pr_auc_trapezoidal" in metrics
    assert "pr_auc" not in metrics
    # Manual check: recalls sorted desc by score [0.9(1), 0.6(0), 0.4(1), 0.1(0)]:
    # AP = (0.5 - 0)*1.0 + (1.0 - 0.5)*(2/3) = 0.5 + 1/3 = 5/6 = 0.833333...
    # Trapezoidal PR-AUC uses linear interpolation between (0.5, 0.5) and (1.0, 2/3) -> lower/different
    assert np.isclose(float(metrics["average_precision"]), 5.0 / 6.0)
    assert not np.isclose(float(metrics["average_precision"]), float(metrics["pr_auc_trapezoidal"]))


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
    gamma = calibrate_threshold(val_scores, target_fpr=0.05)
    assert np.isclose(gamma, 0.95)


def test_run_synthetic_smoke_completes() -> None:
    res = run_synthetic_smoke(seed=42, target_fpr=0.05)
    assert res["dataset"] == "SYNTHETIC_SMOKE_ONLY_NOT_CICIDS2017"
    models = res["models"]
    assert isinstance(models, dict)
    for key in ("masked_dae", "neutral_ad_dcl"):
        assert models[key]["auroc"] > 0.7
        assert "average_precision" in models[key]
        assert "pr_auc_trapezoidal" in models[key]
        assert "threshold_gamma" in models[key]
        assert "observed_test_fpr" in models[key]
        assert "tpr_at_val_threshold" in models[key]
        assert "roc_tpr_at_target_fpr" in models[key]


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
