# Minimális szintetikus SSL füstteszt POC (`poc/`)

> **FONTOS ELHATÁROLÁS (`BR-10`):** Ez a modul **kizárólag szintetikus füstteszt-adaton** (`SYNTHETIC_SMOKE_ONLY_NOT_CICIDS2017`) fut. **Nem** jelent CIC-IDS2017 benchmark-mérést és nem váltja ki a 2. féléves teljes implementációt (`00-project/05-project-2-roadmap.md`).

## Mit ellenőriz?

1. **Szivárgásellenes és bemeneti szerződések (`FR-03`, `FR-07`, `FR-08`, `BR-02`):**
   - `train_normal` és `val_normal` elutasítja a támadó címkéket (`label != 0`).
   - 1D egzakt egész címke-ellenőrzés, sorhossz-egyezés, duplikált feature-oszlopok és véletlen címkeoszlop-szivárgás (`Label`, `target`, `class`) elutasítása.
   - `Flow ID`, IP és `Timestamp` metaadat-oszlopok kizárása; `NaN`/`Inf` elutasítása.
   - `RobustScaler` kizárólag a `train_normal` halmazon `fit`-elődik.
2. **Két kizárólagos SSL PyTorch modell (`ADR-003`):**
   - `MaskedDAE`: korrupció $\tilde{x} = (1 - m) \odot x + \epsilon$ ($m_j \sim \text{Bernoulli}(p)$), determinisztikus tiszta inferencia-MSE + top-5 oszlopreziduum (`FR-19`).
   - `NeuTraLAD`: $K$ tanulható transzformáció + Determinisztikus Kontrasztív Veszteség (DCL, hőmérséklet $\tau > 0$) mint közvetlen determinisztikus pontszám.
   - AST-teszt igazolja, hogy a modulban nincs `IsolationForest`, `OneClassSVM`, `LocalOutlierFactor`, `PCA` vagy `KMeans`.
3. **Validációs küszöb és egzakt metrikaelnevezés (`ADR-004`):**
   - Döntési küszöb $\gamma = Q_{1-\alpha}(S(\text{val\_normal}))$ (külön jelölve a NeuTraL AD $\tau$ hőmérsékletétől), inkluzív felső határszabály (`score >= gamma`).
   - Külön riportált **Average Precision** (`average_precision`, lépcsős összeg) és **trapezoid PR-AUC** (`pr_auc_trapezoidal`), valamint külön **validációs cél FPR** (`target_val_fpr`), **tényleges teszt FPR** (`observed_test_fpr`), **validációs küszöbnél mért TPR** (`tpr_at_val_threshold`) és **ROC-görbéről olvasott TPR@FPR** (`roc_tpr_at_target_fpr`).

## Futtatás

```bash
pip install -r poc/requirements.txt
python3 -m poc.ssl_smoke
pytest poc/tests -v
ruff check poc
```
