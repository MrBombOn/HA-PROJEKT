# Projekt 2 megvalósítási ütemterv és GitHub Projects feladatszerkezet — 2026-ST-02

**Cél:** A [`00-project/02-specification.md`](02-specification.md) és az `ADR-001`–`ADR-005` alapján a 2. félévben működő, reprodukálható, kizárólag önfelügyelt (SSL) hálózati flow-anomáliadetektáló prototípus és összehasonlító kutatás elkészítése.

> **Projektmenedzsment őszinteségi nyilatkozat:**
> - **Jelenleg még NEM létezik élő GitHub Projects (vagy Trello) tábla** a repóhoz; az alábbi táblázat egy azonnal importálható / manuálisan létrehozható feladatszerkezetet biztosít.
> - A korábbi kurzuskövetelmények **Trello** táblát említettek, míg a projekt belső javaslata a **GitHub Projects** (`ADR-005`). **Nem állítjuk bizonyíték nélkül**, hogy a GitHub Projects hivatalosan elfogadott Trello-helyettesítés — ennek megerősítése és a tábla tényleges létrehozása a tulajdonos manuális feladata.

---

## 1. Mérföldkövek (M1–M6) összefoglalása

| Mérföldkő | Fő cél | Függőség | Aktuális állapot (1. félév vége) |
| --- | --- | --- | --- |
| **M1** | Reprodukálható projektváz (`src/ha_ids/`) és CIC-IDS2017 adatbeszerzés + minőségjelentés | 1. félév jóváhagyása | **Tervezve (0%)** |
| **M2** | Szivárgásmentes előfeldolgozás, idő-/nap-alapú split, drift-vizsgálat és LOAFO partíció | M1 | **Részleges szerződés POC-ban** (`poc/ssl_smoke.py`), CIC-en **0%** |
| **M3** | Masked DAE és NeuTraL AD teljes PyTorch implementáció és hangolás (`train_normal` / `val_normal`) | M2 | **Minimális szintetikus POC kész**, CIC-en **0%** |
| **M4** | Validációs $\gamma$ küszöbkalibrálás, több-seedes CIC-IDS2017 kísérletek és LOAFO összehasonlítás | M3 | **Tervezve (0%)** |
| **M5** | 4-nézetes passzív Streamlit MVP elemzői felület + CSV/JSON export | M4 | **Tervezve (0%)** |
| **M6** | GitHub Actions CI (`pytest` + `ruff`), végső kísérleti jelentés és Projekt 2 védés | M5 | **Tervezve (0%)** |

---

## 2. Teljes GitHub Projects munkacsomag-lista (`WP-01`–`WP-16`)

| ID | Mérföldkő | Munkacsomag | Prioritás | Függőség | Elfogadási kritérium (DoD) | Aktuális állapot |
| --- | --- | --- | --- | --- | --- | --- |
| **WP-01** | M1 | Python csomagváz (`src/ha_ids/`, `pyproject.toml`, YAML config séma) | P0 (Kötelező) | — | Tiszta `venv`-ben telepíthető (`NFR-03`), `ruff` és `pytest` fut | Nem indult |
| **WP-02** | M1 | CIC-IDS2017 beszerzés helyi `data/raw/` alá + kiadás egyeztetés (ajánlott Engelen vs eredeti CSV) | P0 (Kötelező) | WP-01 | Fájlhash, kiadás és licenc naplózva; nyers adat `.gitignore` alatt (`BR-06`, `ADR-002`) | Nem indult |
| **WP-03** | M1 | CIC-IDS2017 adapter és automatizált minőségjelentés (`UC-01`, `FR-01..03`) | P0 (Kötelező) | WP-02 | Jelentés tartalmazza: sor/oszlopszám, whitespace-tisztítás, `NaN`/`Inf`, duplikátumok, osztályarány; hibás fájl megáll | Nem indult |
| **WP-04** | M2 | Szivárgásmentes preprocess (`Flow ID`/IP/`Timestamp`/címke kizárás, `Inf`→`NaN`, `train_normal` medián + clipping + `RobustScaler`) | P0 (Kötelező) | WP-03 | `FR-04..09` + `BR-02` unit tesztekkel igazolt; Parquet export `data/processed/` alá | POC-szerződés kész, CIC adapter hiányzik |
| **WP-05** | M2 | Idő-/nap-alapú `train_normal` / `val_normal` / `test` split + `Monday` vs `Tue–Fri` `BENIGN` drift-mérés | P0 (Kötelező) | WP-04 | `assert n_attack == 0` mind `train_normal`, mind `val_normal` halmazon; drift riport elmentve | Nem indult |
| **WP-06** | M2 | LOAFO (*Leave-One-Attack-Family-Out*) holdout partíció elkülönítése (`FR-15`) | P1 (Ajánlott) | WP-05 | Legalább 1 támadáscsalád kizárva minden fejlesztői hangolásból, külön holdout fájlban | Nem indult |
| **WP-07** | M3 | **Modell A (`MaskedDAE`)** teljes PyTorch modul + `val_normal` early stopping + top-5 reziduum (`FR-19`) | P0 (Kötelező) | WP-05 | Konfigurálható $p$, $\sigma$, bottleneck; determinisztikus tiszta inferencia-MSE; artefakt mentés (`NFR-02`) | Szintetikus POC kész |
| **WP-08** | M3 | **Modell B (`NeuTraLAD`)** teljes PyTorch modul ($K$ transzformáció + DCL, hőmérséklet $\tau$) | P0 (Kötelező) | WP-05 | Determinisztikus per-sample DCL pontszám $S(x)$; összeomlás-ellenőrző diagnosztika; artefakt mentés | Szintetikus POC kész |
| **WP-09** | M3 | AST tiltás-teszt (`BR-03`) + CPU/GPU memória- és időprofilozás CIC subseten (`NFR-01`) | P0 (Kötelező) | WP-07, WP-08 | Teszt igazolja: 0 tiltott klasszikus detektor (IF/OCSVM/LOF/PCA/KMeans); profilozási napló kész | AST teszt kész POC-ban |
| **WP-10** | M4 | `val_normal` $\gamma$ küszöbkalibrálás ($\alpha \in \{0{,}5\%, 1\%, 2\%, 5\%\}$) és metrikamotor (`ADR-004`) | P0 (Kötelező) | WP-07, WP-08 | Külön `average_precision`, `pr_auc_trapezoidal`, `auroc`, `target_val_fpr`, `observed_test_fpr`, `tpr_at_val_threshold`, `roc_tpr_at_target_fpr` | Metrikamotor POC-ban kész |
| **WP-11** | M4 | Több-seedes (`42, 43, 44`) CIC-IDS2017 összehasonlítás + támadáscsaládonkénti és LOAFO riport | P0 (Kötelező) | WP-06, WP-09, WP-10 | Átlag ± szórás tábla, wall-clock idő és csúcs-RAM/VRAM, nulla `test`-hangolás; opcionális MCM (ICLR 2024) ablációs bővítés csak ha az alappár kész | Nem indult |
| **WP-12** | M5 | Streamlit MVP UI — `Dataset` és `Preprocess` nézetek (`ADR-005`) | P0 (Kötelező) | WP-03, WP-05 | Profilválasztás, minőségjelentés, 0-támadás ellenőrzés látható a felületen | Nem indult |
| **WP-13** | M5 | Streamlit MVP UI — `Run/Compare` és `Alerts` nézetek + export (`FR-16`, `FR-18`, `FR-19`, `NFR-06`) | P0 (Kötelező) | WP-11, WP-12 | Összehasonlító tábla, szűrhető riasztáslista szöveges státusszal, Masked DAE top-5 reziduum, CSV/JSON export, 0 blokkoló művelet | Nem indult |
| **WP-14** | M6 | GitHub Actions CI (`pytest` + `ruff` + szintetikus end-to-end integrációs teszt) | P1 (Ajánlott) | WP-09, WP-13 | Zöld CI workflow minden PR-en; nem igényel nyers CIC fájlt a CI-ban | Nem indult |
| **WP-15** | M6 | Végső kísérleti kiértékelő jelentés és reprodukálhatósági csomag | P0 (Kötelező) | WP-11, WP-14 | Minden mért tábla a lefuttatott config + seed + commit SHA hivatkozásával (`BR-10`) | Nem indult |
| **WP-16** | M6 | Projekt 2 végső prezentáció és védési felkészülés | P0 (Kötelező) | WP-15 | PowerMD prezentáció + élő/felvett Streamlit MVP demó | Nem indult |

---

## 3. Importálható CSV feladatsablon (GitHub Projects / Trello import)

```csv
ID,Milestone,Title,Priority,Dependencies,Labels,Status
WP-01,M1,"Python package scaffold and YAML config schema",P0,"","setup,qa-ci",Backlog
WP-02,M1,"Acquire CIC-IDS2017 locally and verify edition/hash",P0,"WP-01","dataset",Backlog
WP-03,M1,"CIC-IDS2017 adapter and quality report (FR-01..03)",P0,"WP-02","dataset",Backlog
WP-04,M2,"Leakage-free preprocessing and Parquet export (FR-04..09)",P0,"WP-03","dataset,eval-protocol",Backlog
WP-05,M2,"Time/day-aware normal-only split and BENIGN drift analysis",P0,"WP-04","dataset,eval-protocol",Backlog
WP-06,M2,"LOAFO held-out attack family partition (FR-15)",P1,"WP-05","eval-protocol",Backlog
WP-07,M3,"Masked DAE full PyTorch module and top-5 residuals (FR-19)",P0,"WP-05","ssl-model",Backlog
WP-08,M3,"NeuTraL AD full PyTorch module with DCL (Qiu et al. 2021)",P0,"WP-05","ssl-model",Backlog
WP-09,M3,"Forbidden classical detector AST guard and resource profiling",P0,"WP-07;WP-08","ssl-model,qa-ci",Backlog
WP-10,M4,"val_normal gamma calibration and AP vs trap PR-AUC evaluator",P0,"WP-07;WP-08","eval-protocol",Backlog
WP-11,M4,"Multi-seed CIC-IDS2017 benchmark and LOAFO report",P0,"WP-06;WP-09;WP-10","ssl-model,eval-protocol",Backlog
WP-12,M5,"Streamlit MVP views: Dataset and Preprocess",P0,"WP-03;WP-05","ui-streamlit",Backlog
WP-13,M5,"Streamlit MVP views: Run/Compare, Alerts, and export",P0,"WP-11;WP-12","ui-streamlit",Backlog
WP-14,M6,"GitHub Actions CI (pytest, ruff, synthetic integration)",P1,"WP-09;WP-13","qa-ci",Backlog
WP-15,M6,"Final experimental report and reproducibility bundle",P0,"WP-11;WP-14","docs",Backlog
WP-16,M6,"Project 2 final presentation and MVP demo",P0,"WP-15","docs",Backlog
```

---

## 4. Rövid manuális táblalétrehozási útmutató (tulajdonosi feladat)

1. **Oktatói egyeztetés:** Kérdezd meg a tárgy oktatóját / témavezetőt, hogy a **GitHub Projects** elfogadott-e a korábbi kurzuskövetelményben szereplő **Trello** helyett. (Ha Trello kötelező, a fenti CSV-lista azonos oszlopokkal Trello-ba is átemelhető.)
2. **GitHub Projects létrehozása (ha jóváhagyott):**
   - A `MrBombOn/HA-PROJEKT` repóban nyisd meg a **Projects** fület → **New project** → válaszd a **Board** sablont (`2026-ST-02 — Projekt 2`).
   - Állíts be 5 oszlopot: `Backlog`, `Ready (M1–M6)`, `In Progress`, `Verification / QA`, `Done`.
   - Hozz létre 6 GitHub Milestone-t (`M1`..`M6`) és 6 címkét (`dataset`, `ssl-model`, `eval-protocol`, `ui-streamlit`, `qa-ci`, `docs`).
   - Nyisd meg issue-ként a `WP-01`..`WP-16` tételeket, rendeld őket a táblához, és a publikus tábla URL-jét rögzítsd a `README.md`-ben és az `ADR-005`-ben.
