# Projekt 2 megvalósítási ütemterv — 2026-ST-02

**Cél:** A `00-project/02-specification.md` és az `ADR-001`–`ADR-005` alapján a 2. félévben működő, reprodukálható, kizárólag önfelügyelt (SSL) hálózati flow-anomáliadetektáló prototípus és összehasonlító kutatás elkészítése.

---

## Mérföldkövek (M1–M6)

### M1 — Reprodukálható projektváz és CIC-IDS2017 adatbeszerzés
- Projektcsomag (`src/ha_ids/`), `pyproject.toml`, `ruff`, `pytest`, YAML config séma.
- Hivatalos CIC-IDS2017 beszerzése helyi `data/raw/` alá (elsődlegesen az Engelen et al. 2021/2022 javított flow CSV-k; összehasonlításként az eredeti `MachineLearningCSV` dokumentálása).
- **UC-01 / FR-01..FR-03** teljesítése: automatizált minőségjelentés (`NaN`, `Inf`, duplikátumok, whitespace oszlopok, címkeeloszlás, fájlverzió/hash).

### M2 — Szivárgásmentes előfeldolgozás és split protokoll
- **UC-02 / FR-04..FR-09** teljesítése:
  - Szivárgó metaadatok (`Flow ID`, IP-címek, `Timestamp`) elkülönítése.
  - Idő-/nap-alapú `train_normal` / `val_normal` / `test` generálás, futásidejű `assert n_attack_in_train == 0` védelemmel.
  - `Monday BENIGN` vs `Tue–Fri BENIGN` eloszláseltolódás (*distribution shift*) mérése és dokumentálása.
  - LOAFO (*Leave-One-Attack-Family-Out*) holdout partíció elkülönítése (FR-15).
  - `fit` kizárólag `train_normal`-on, Parquet export `data/processed/` alá (gitignored).

### M3 — Két önfelügyelt modell implementálása (PyTorch)
- **Modell A — Masked Denoising Autoencoder (`MaskedDAE`):**
  - Konfigurálható maszkolási arány ($p$), korrupciós mód (zero vs normál marginális csere), bottleneck méret, AdamW + cosine/early stopping `val_normal`-on.
  - Kimenet: soronkénti MSE anomáliapontszám + oszloponkénti reziduum (top-5 feature FR-19-hez).
- **Modell B — NeuTraL AD (`NeuTraLAD`):**
  - $K$ tanulható neurális transzformáció ($T_1 \dots T_K$) és MLP enkóder ($f_\phi$) közös tanítása Determinisztikus Kontrasztív Veszteséggel (DCL, hőmérséklet $\tau$).
  - Kimenet: közvetlen determinisztikus DCL anomáliapontszám $S(x)$.
- **Tiltás-ellenőrzés (ADR-003):** CI-teszt ellenőrzi, hogy a `src/` csomagban nincs Isolation Forest, OCSVM, LOF vagy PCA detektor.

### M4 — Validációs küszöbkalibrálás és teljes CIC-összehasonlítás
- **ADR-004** szerinti `val_normal` küszöbválasztás ($\text{FPR}_{\text{val}} \in \{0{,}5\%, 1\%, 2\%, 5\%\}$, alapértelmezett: $1\%$).
- Egységes összehasonlító futtatás mindkét SSL-modellre több seeddel (`seed=42, 43, 44`):
  - **PR-AUC** (elsődleges), **AUROC**, **TPR @ fixed FPR**, tényleges teszt FPR, támadáscsaládonkénti bontás.
  - **LOAFO holdout riport:** nem látott támadáscsaládon mért általánosítás.
  - Erőforrás-profilozás: wall-clock tanítási és inferencia-idő, csúcs-RAM/VRAM.
- Ha valamelyik SSL-modell instabil vagy túl drága lenne: dokumentált SSL-alternatíva (SCARF vagy SubTab) vizsgálata külön ADR-módosítással és témavezetői jóváhagyással.

### M5 — Streamlit MVP elemzői felület
- 4 lineáris oldal/nézet (`Dataset → Preprocess → Run/Compare → Alerts`).
- Interaktív küszöb- és minimálispontszám-szűrő, top-5 Masked DAE feature-eltérés kijelzése, szöveges + vizuális döntési jelölés (NFR-06), export CSV/JSON-be.
- Szigorú hatókör-ellenőrzés (UC-06 / FR-18: nincs blokkolási művelet).

### M6 — Finomhangolás, CI, dokumentáció és védés
- `pytest` (unit + szivárgás + end-to-end szintetikus integrációs teszt) + `ruff` GitHub Actions CI-ban.
- Végső kísérleti kiértékelő jelentés (mért számokkal, reprodukálható YAML-konfigokkal és eredménytáblákkal).
- Projekt 2 védési prezentáció és szakmai dokumentáció lezárása.

---

## GitHub Projects szervezési javaslat

Javasolt táblaoszlopok a GitHub Projects felületen:
- `Backlog` · `Ready (M1–M6)` · `In Progress` · `Verification / QA` · `Done`

Minden mérföldkőhöz önálló issue + címkék (`dataset`, `ssl-model`, `eval-protocol`, `ui-streamlit`, `qa-ci`, `docs`) javasoltak.
