# 03 — Technológiai stack, architektúra és projektmenedzsment

## 1. Miért ez a szoftver-stack? (`ADR-005`)

| Eszköz / réteg | Választás | Miért ezt választottuk? | Főbb alternatívák és miért nem |
| --- | --- | --- | --- |
| **Nyelv** | Python 3.11+ | A PyTorch, az adatfeldolgozás és a Streamlit természetes nyelve | C++/Rust: felesleges fejlesztési idő kutatási prototípushoz |
| **Mélytanulási keretrendszer** | **PyTorch** | Mind a Masked DAE, mind a NeuTraL AD azonos tenzor-, DataLoader- és seed-rendszerben fut; kutatói standard | TensorFlow/Keras: kevésbé elterjedt modern SSL-implementációknál; scikit-learn: nincs benne mély SSL |
| **Segédkönyvtár** | `scikit-learn` *(korlátozott)* | Csak skálázókra (`RobustScaler`, `StandardScaler`) és metrikákra (`average_precision_score`, `roc_auc_score`) | Detektorként (`IsolationForest`, `OneClassSVM`) **tiltva** az `ADR-003` miatt |
| **Adatkezelés** | `pandas` + `pyarrow` (**Parquet**) | A tisztított CIC-subsetek Parquet-ben 5–10× gyorsabban töltődnek be és megőrzik a típusokat | Polars: gyorsabb, de a 2. féléves MVP méretén a `pandas`+Parquet bőven elég és kompatibilis a Streamlit/sklearn ökoszisztémával |
| **UI (2. félév)** | **Streamlit** | Gyorsan elkészíthető egyfelhasználós, 4-képernyős MVP (`Dataset → Preprocess → Run/Compare → Alerts`) | FastAPI + React: felesleges frontend/API komplexitás; CLI+export: csak tartalék |
| **Konfiguráció és QA** | YAML + `pytest` + `ruff` | Reprodukálható futtatások (seed, hiperparaméterek), automatikus szivárgástesztek, tiszta kód | Kézi notebook-futtatás: nehezen reprodukálható |
| **Feladatkövetés** | **GitHub Projects** + Issues | Közvetlen kapcsolat a kóddal és PR-okkal | Trello: korábbi általános tervben szerepelt, de nálunk GitHub Projects váltotta fel |

---

## 2. A pipeline adatáramlása (4 réteg)

1. **Adapter réteg:** Beolvassa a CIC-IDS2017 fájlt (Engelen-javított vagy nyers CSV), eltávolítja a szóközöket az oszlopnevekből, és kiszámítja a minőségjelentést (`NaN`, `Inf`, duplikátumok, osztályarány).
2. **Szivárgásmentes Preprocess réteg:** Eldobja a szivárgó azonosítókat (`Flow ID`, IP, `Timestamp`), végrehajtja az idő-/nap-tudatos splitet (`train_normal`, `val_normal`, `test`, `LOAFO holdout`), ellenőrzi a `0` támadást a `train_normal`-ban, és csak rajta illeszti a skálázót.
3. **Közös PyTorch SSL réteg:**
   - **Ág A (`MaskedDAE`):** Véletlen maszkolás → rekonstrukció → MSE pontszám + top-5 oszlopreziduum.
   - **Ág B (`NeuTraLAD`):** $K$ tanulható neurális transzformáció + enkóder → DCL veszteség = közvetlen pontszám.
4. **Kalibráló + Kiértékelő + UI réteg:** `val_normal` alapú FPR küszöb → `test` PR-AUC / AUROC / TPR@FPR + LOAFO → Streamlit táblázatok és export (nulla hálózati beavatkozás).

---

## 3. Reprodukálhatóság: mit mentünk minden futás mellé?

- `config.yaml`: pontos hiperparaméterek ($p$, $K$, $\tau_{\text{DCL}}$, latent dim, batch size, lr, seed), alkalmazott küszöbszabály ($\alpha = 0{,}01$).
- `metrics.json`: PR-AUC, AUROC, TPR@FPR, tényleges teszt FPR, tanítási és inferencia-idő, csúcsmemória.
- `model.pt` + `scaler.joblib`: mentett súlyok és skálázó (`.gitignore` alatt maradnak, nem mennek GitHubra!).

---

## 4. Mit mondj, ha a „miért Streamlit” vagy „miért nem valós idejű PCAP” kérdés jön?

- **Streamlit:** *„Egyfelhasználós, offline elemzői MVP-ről van szó, így a Streamlit minimális fejlesztési idővel ad interaktív, reprodukálható felületet; a fókusz az SSL-modelleken és a szivárgásmentes protokollon marad.”*
- **Miért flow CSV és nem valós idejű nyers PCAP-stream?** *„A projekt témája a táblázatos flow-szintű önfelügyelt reprezentációk összehasonlítása jóváhagyott CIC-IDS2017 benchmarkon. Nyers csomagsorozatok vagy valós idejű sniffelés más feladat és a 2 féléves hatókörön túlmutatna.”*
