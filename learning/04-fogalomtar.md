# Fogalomtár — Presentation 2

Formátum: **rövidítés — angol teljes név — magyar jelentés**, majd rövid magyarázat és projektpélda.  
**Nincs kiejtési segítség** ebben az anyagban.

| Rövidítés / név | Magyar jelentés | Rövid magyarázat | Projektpélda |
| --- | --- | --- | --- |
| AI — Artificial Intelligence — mesterséges intelligencia | tágabb terület | A projekt ML/SSL része | |
| ML — Machine Learning — gépi tanulás | példákból tanuló rendszer | Anomáliapontszám tanulása | |
| DL — Deep Learning — mélytanulás | többrétegű neurális hálók | Masked DAE, NeuTraL AD | |
| SSL — Self-Supervised Learning — önfelügyelt tanulás | a tanulójel az adatból jön | Tanítási cél nem támadáscímke | |
| AE — Autoencoder — automatikus kódoló | tömörít, majd visszaállít | Masked DAE alapja | |
| Masked DAE — Masked Denoising Autoencoder — maszkolt zajálló autoencoder | hiányos/zajolt adat helyreállítása | Modell A | |
| NeuTraL AD — Neural Transformation Learning for Anomaly Detection | tanult átalakítások összehasonlítása | Modell B | |
| DCL — Deterministic Contrastive Loss — determinisztikus kontrasztív veszteség | kontrasztív hibamérték | NeuTraL AD pontszám alapja | |
| MSE — Mean Squared Error — átlagos négyzetes hiba | átlagos négyzetes eltérés | DAE rekonstrukciós hiba | |
| IDS — Intrusion Detection System — behatolásjelző rendszer | gyanús eseményeket jelez | Passzív elemző jelleg | |
| Flow — network flow — hálózati kapcsolat-összefoglaló | egy kapcsolat statisztikai sora | CIC-IDS2017 sorok | |
| Feature — bemeneti jellemző | numerikus oszlop | Flow Duration, Total Bytes | |
| FPR — False Positive Rate — téves pozitív arány | normál → gyanús tévesztés | Cél-FPR vs mért FPR | |
| TPR — True Positive Rate — valódi pozitív arány | megtalált támadások aránya | Recall | |
| AUROC — Area Under ROC Curve — ROC-görbe alatti terület | rangsorolási mutató | 2. féléves mérés | |
| AP — Average Precision — átlagos precision | rangsor minősége | Elsődleges metrika | |
| PR-AUC — Precision–Recall AUC — PR-görbe alatti terület | másik rangsor-metrika | ≠ AP (trapéz közelítés) | |
| UI — User Interface — felhasználói felület | amit a felhasználó lát | Tervezett Streamlit vázlat | |
| MVP — Minimum Viable Product — első használható változat | első működő app | 2. félév | |
| POC — Proof of Concept — működési elvet igazoló prototípus | kis ellenőrző próba | `poc/` szintetikus füstteszt | |
| RobustScaler — medián/IQR skálázó | skálázás kiugró értékekre is | fit csak `train_normal`-on | |
| CIC-IDS2017 | nyilvános IDS benchmark | A prezentációban saját választott primer dataset | |
| Isolation Forest | klasszikus fa-alapú detektor | Kizárva, nem SSL | |
| PyTorch | mélytanuló keretrendszer | Mindkét SSL modell | |
| pandas / NumPy | tábla- és tömbműveletek | Előfeldolgozás | |
| Parquet | oszlopalapú tárolóformátum | Nagy flow-táblák | |
| Streamlit | gyors Python UI keret | Tervezett felület | |
| pytest | automatikus tesztek | POC szerződések | |
| GitHub | verziókezelés | Publikált repó | |

## γ és τ

- **γ:** validációs döntési küszöb
- **τ:** NeuTraL AD hőmérséklet-paraméter (nem küszöb)
