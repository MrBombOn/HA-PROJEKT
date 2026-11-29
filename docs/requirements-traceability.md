# Követelmény-nyomonkövetési mátrix — Requirements Traceability (`2026-ST-02`, AC-15)

Ez a mátrix végponttól végpontig összeköti a **témavezetői / irányadó döntéseket**, az **üzleti szabályokat (BR)**, a **funkcionális és nem funkcionális követelményeket (FR / NFR / UC)**, az **architektúrát és ADR-eket**, az **automatizált teszteket / ellenőrzéseket**, valamint a **prezentációs diákat (`P1-revised`, `P2`)**.

---

## 1. Döntések → Követelmények → Architektúra → Tesztek → Diák

| Döntés / ADR | Üzleti szabály (BR) | Követelmények (UC / FR / NFR) | Architektúra / Komponens | Teszt / Ellenőrzési bizonyíték | Prezentációs diák (`P1-rev` / `P2`) |
| --- | --- | --- | --- | --- | --- |
| **DEC-01 / ADR-001** (Jóváhagyott téma, passzív hatókör) | `BR-05`, `BR-11` | `UC-06`, `FR-18`, `NFR-04` | Passzív elemzői UI és pontozó pipeline; nincs tűzfal/exploit/forgalomgeneráló API | Kód- és specifikáció-audit (`reports/final-audit.md`); `.gitignore` kontroll | `P1-rev`: 1, 3, 4 · `P2`: 1, 2, 11, 12 |
| **DEC-02 / ADR-002** (CIC-IDS2017 jóváhagyva + Engelen hibakezelés) | `BR-02`, `BR-06`, `BR-07`, `BR-12` | `UC-01`, `FR-01`, `FR-02`, `FR-03`, `FR-04`, `FR-05`, `FR-06`, `FR-09`, `FR-20`, `NFR-04` | CIC-IDS2017 adapter, whitespace/Inf/NaN/duplikátum riport, szivárgó metaadatok (`Flow ID`, IP, `Timestamp`) tiltása | `poc/tests/test_ssl_smoke.py::test_metadata_columns_excluded_and_nan_rejected`; teljes CIC adapter → 2. félév M1 | `P1-rev`: 5, 7 · `P2`: 2, 8, 9, 13 |
| **DEC-03 / ADR-003** (Kizárólagos SSL pár: Masked DAE + NeuTraL AD, nincs IF/OCSVM/PCA, nincs előre győztes) | `BR-01`, `BR-03`, `BR-09` | `UC-03`, `FR-11`, `FR-13`, `FR-19` | `MaskedDAE` (PyTorch, MSE + top-5 reziduum) és `NeuTraLAD` (PyTorch, $K$ tanult transzformáció + DCL $S(x)$); SSL-only tartalékok (SCARF/SubTab) | `poc/tests/test_ssl_smoke.py::test_masked_dae_scores_and_top_k_explainability`, `test_neutral_ad_dcl_deterministic_scoring`, `test_no_forbidden_classical_baselines_in_poc`, `test_run_synthetic_smoke_completes` | `P1-rev`: 1, 4, 6 · `P2`: 2, 3, 4, 5, 6, 7, 13 |
| **DEC-04 / ADR-004** (Normal-only split, `val_normal` FPR küszöb, PR-AUC/AUROC/TPR@FPR + LOAFO) | `BR-01`, `BR-04`, `BR-08`, `BR-10` | `UC-02`, `UC-04`, `UC-05`, `FR-07`, `FR-08`, `FR-10`, `FR-12`, `FR-14`, `FR-15`, `FR-16`, `NFR-05` | `prepare_splits()` hard guard (`0` támadás a trainben), `RobustScaler` `fit` csak `train_normal`-on, `calibrate_threshold()` csak `val_normal`-on, LOAFO holdout protokoll | `poc/tests/test_ssl_smoke.py::test_train_normal_rejects_attack_labels`, `test_scaler_fit_only_on_train_normal`, `test_threshold_calibrated_only_on_val_normal`; teljes CIC+LOAFO → 2. félév M2–M4 | `P1-rev`: 2, 5, 7 · `P2`: 9, 10, 11 |
| **DEC-05 / ADR-005** (PyTorch + Parquet + Streamlit MVP + pytest/ruff + GitHub Projects) | `BR-06`, `BR-09` | `FR-16`, `FR-17`, `NFR-01`, `NFR-02`, `NFR-03`, `NFR-06`, `NFR-07` | PyTorch mag, `pandas`+`pyarrow` Parquet, `scikit-learn` csak skálázó/metrika, Streamlit 4-nézetes UI (`Dataset→Preprocess→Run/Compare→Alerts`), `pytest` + `ruff`, GitHub Projects | `poc/requirements.txt`, `ruff check poc` (0 hiba), `pytest poc/tests -v` (8/8 zöld); Streamlit UI & GitHub Actions CI → 2. félév M5–M6 | `P1-rev`: 3, 8 · `P2`: 11, 12, 13 |
| **DEC-06** (Történeti P1 megőrzése, PowerMD & mobilos jegyzetek) | — | Prezentációs és hallgatói felkészülési elfogadási kritériumok (`AC-19`–`AC-22`) | PowerMD `.md` prezentációk (`@note` 6-mezős struktúra) + önálló mobilos tartalékok + 45 kérdéses `learning/` csomag | `reports/presentation-validation.md` (PowerMD + `@note` ellenőrző szkript), `git diff` üres a megőrzött P1-en | `P1-rev`: 1–8 · `P2`: 1–13 |
| **DEC-07** (Tudományos őszinteség: tervezett ≠ mért) | `BR-10` | `FR-14`, `FR-20`, `NFR-05` | Szintetikus POC címkézve (`SYNTHETIC_SMOKE_ONLY_NOT_CICIDS2017`); minden CIC-metrika a 2. félévre ütemezve | `poc/tests/test_ssl_smoke.py::test_run_synthetic_smoke_completes` + `reports/final-audit.md` | `P1-rev`: 5 · `P2`: 7, 10, 13 |

---

## 2. Funkcionális követelmények (FR-01..FR-20) lefedettségi összefoglalója

| FR csoport | Jelenlegi állapot (1. félév vége / PR #1) | 2. féléves megvalósítási mérföldkő (`05-project-2-roadmap.md`) |
| --- | --- | --- |
| `FR-03`, `FR-07`, `FR-08`, `FR-11`, `FR-12`, `FR-13`, `FR-19` | Specifikálva + **szintetikus PyTorch szerződésteszttel igazolva** (`poc/ssl_smoke.py`, `poc/tests/test_ssl_smoke.py`) | Teljes CIC-IDS2017 léptékű implementáció (`M2`–`M4`) |
| `FR-01`, `FR-02`, `FR-04`, `FR-05`, `FR-06`, `FR-09`, `FR-10`, `FR-20` | Teljes körűen specifikálva (`02-specification.md`, `ADR-002`) | CIC-IDS2017 adapter és minőségjelentés (`M1`–`M2`) |
| `FR-14`, `FR-15`, `FR-17` | Kiértékelési protokoll + LOAFO + több-seedes terv rögzítve (`ADR-004`); szintetikus PR-AUC/AUROC/TPR/FPR működik | Teljes CIC-IDS2017 + LOAFO benchmark (`M3`–`M4`) |
| `FR-16`, `FR-18`, `NFR-06` | 4-nézetes passzív Streamlit MVP tervezve (`ADR-005`) | Streamlit UI és végső riport (`M5`–`M6`) |
