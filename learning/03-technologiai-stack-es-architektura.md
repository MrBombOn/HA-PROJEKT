# 03 — Technológiai stack, architektúra és projektmenedzsment

## 1. Miért ez a szoftver-stack? (`ADR-005`)

| Eszköz / réteg | Választás | Miért ezt választottuk? | Főbb alternatívák és miért nem |
| --- | --- | --- | --- |
| **Nyelv** | Python 3.11+ | A PyTorch, az adatfeldolgozás és a Streamlit természetes nyelve | C++/Rust: felesleges fejlesztési idő kutatási prototípushoz |
| **Mélytanulási keretrendszer** | **PyTorch** | Mind a Masked DAE, mind a NeuTraL AD azonos tenzor-, DataLoader- és seed-rendszerben fut; kutatói standard | TensorFlow/Keras: kevésbé elterjedt modern SSL-implementációknál; scikit-learn: nincs benne mély SSL |
| **Segédkönyvtár** | `scikit-learn` *(korlátozott)* | Csak skálázókra (`RobustScaler`, `StandardScaler`) és metrikákra (`average_precision_score`, `roc_auc_score`) | Detektorként (`IsolationForest`, `OneClassSVM`) **tiltva** az `ADR-003` miatt |
| **Adatkezelés** | `pandas` + `pyarrow` (**Parquet**) | A tisztított CIC-subsetek Parquet-ben 5–10× gyorsabban töltődnek be és megőrzik a típusokat | Polars: gyorsabb, de a 2. féléves MVP méretén a `pandas`+Parquet bőven elég és kompatibilis a Streamlit/sklearn ökoszisztémával |
| **UI (2. félév)** | **Streamlit** | Gyorsan elkészíthető egyfelhasználós, 4-képernyős MVP (`Dataset → Preprocess → Run/Compare → Alerts`) | FastAPI + React: felesleges frontend/API komplexitás; CLI+export: csak tartalék |
| **Konfiguráció és QA** | YAML + `pytest` + `ruff` | Reprodukálható futtatások (seed, hiperparaméterek), automatikus szivárgástesztek (`13/13` zöld POC-ban), tiszta kód | Kézi notebook-futtatás: nehezen reprodukálható |
| **Feladatkövetés** | **GitHub Projects** *(javasolt; még nincs élő tábla)* | Közvetlen kapcsolat a kóddal és PR-okkal (`WP-01..WP-16` kész sablon a `05-project-2-roadmap.md`-ben) | Trello: korábbi kurzusanyagban szerepelt; a váltás oktatói megerősítésre vár |

---

## 2. A pipeline adatáramlása (4 réteg)

1. **Adapter réteg:** Beolvassa a CIC-IDS2017 fájlt (ajánlott Engelen-javított vagy nyers CSV), eltávolítja a szóközöket az oszlopnevekből, és kiszámítja a minőségjelentést (`NaN`, `Inf`, duplikátumok, osztályarány).
2. **Szivárgásmentes Preprocess réteg:** Eldobja a szivárgó azonosítókat (`Flow ID`, IP, `Timestamp`) és a címkeoszlopot, végrehajtja az idő-/nap-tudatos splitet (`train_normal`, `val_normal`, `test`, `LOAFO holdout`), ellenőrzi a `0` támadást `train_normal`-ban és `val_normal`-ban, és csak `train_normal`-on illeszti a skálázót.
3. **Közös PyTorch SSL réteg:**
   - **Ág A (`MaskedDAE`):** Tanításkor $\tilde{x}=(1-m)\odot x+\epsilon$ → rekonstrukció; tesztidőben tiszta MSE pontszám + top-5 oszlopreziduum.
   - **Ág B (`NeuTraLAD`):** $K$ tanulható neurális transzformáció + enkóder → DCL veszteség (hőmérséklet $\tau$) = közvetlen pontszám.
4. **Kalibráló + Kiértékelő + UI réteg:** `val_normal` alapú $\gamma$ küszöb → `test` Average Precision (AP), külön trapezoid PR-AUC, AUROC, validációs vs megfigyelt FPR/TPR + LOAFO → Streamlit táblázatok és export (nulla hálózati beavatkozás).

---

## 3. Reprodukálhatóság: mit mentünk minden futás mellé?

- `config.yaml`: pontos hiperparaméterek ($p$, $\sigma$, $K$, $\tau$, latent dim, batch size, lr, seed), alkalmazott küszöbszabály ($\alpha = 0{,}01$, kiszámított $\gamma$).
- `metrics.json`: `average_precision`, `pr_auc_trapezoidal`, `auroc`, `target_val_fpr`, `observed_test_fpr`, `tpr_at_val_threshold`, `roc_tpr_at_target_fpr`, tanítási és inferencia-idő, csúcsmemória.
- `model.pt` + `scaler.joblib`: mentett súlyok és skálázó (`.gitignore` alatt maradnak, nem mennek GitHubra!).

---

## 4. Mit mondj, ha a „miért Streamlit” vagy „miért nem valós idejű PCAP” kérdés jön?

- **Streamlit:** *„Egyfelhasználós, offline elemzői MVP-ről van szó, így a Streamlit minimális fejlesztési idővel ad interaktív, reprodukálható felületet; a fókusz az SSL-modelleken és a szivárgásmentes protokollon marad.”*
- **Miért flow CSV és nem valós idejű nyers PCAP-stream?** *„A projekt témája a táblázatos flow-szintű önfelügyelt reprezentációk összehasonlítása jóváhagyott CIC-IDS2017 benchmarkon. Nyers csomagsorozatok vagy valós idejű sniffelés más feladat és a 2 féléves hatókörön túlmutatna.”*
