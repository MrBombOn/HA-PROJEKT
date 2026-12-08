# Fogalomtár — Presentation 2

Minden fontos rövidítésnél: **angol teljes név**, **rövidítés**, **magyar jelentés**, **kezdő magyarázat**, **projektpélda**, **kiejtés** (ha hasznos).

Csak bevett fordításokat használunk. Ha nincs stabil magyar szakszó, az angol marad, és magyarázzuk.

| Angol / rövidítés | Magyar | Kezdő jelentés | Projektpélda | Kiejtés |
| --- | --- | --- | --- | --- |
| Artificial Intelligence (**AI**) | mesterséges intelligencia | Számítógépes rendszerek, amelyek adatból tanulnak vagy döntést támogatnak. | A projekt ML/SSL részei az AI tágabb területébe tartoznak. | éj-áj |
| Machine Learning (**ML**) | gépi tanulás | A modell példákból tanul szabályokat. | Anomáliapontszám tanulása forgalmi adatokból. | em-el |
| Deep Learning (**DL**) | mélytanulás | Többrétegű neurális hálókkal tanul. | Masked DAE és NeuTraL AD neurális hálók. | dí-el |
| Self-Supervised Learning (**SSL**) | önfelügyelt tanulás | A tanulófeladatot az adat maga adja. | Hiányos oszlop helyreállítása vagy változatok összehasonlítása. | esz-esz-el |
| Autoencoder (**AE**) | automatikus kódoló | Tömörít, majd visszaállít. | A Masked DAE alapja. | autóenkóder |
| Denoising Autoencoder (**DAE**) | zajálló autoencoder | Szándékosan rontott adatot állít helyre. | Tanításkor maszk/zaj, ellenőrzéskor tiszta bemenet. | dí-é-í / autóenkóder |
| Masked Denoising Autoencoder (**Masked DAE**) | maszkolt zajálló autoencoder | Egyes jellemzőket kitakar, majd helyreállít. | Modell A a projektben. | maszkt DAE |
| NeuTraL AD | Neural Transformation Learning for Anomaly Detection | Tanult módosítások összehasonlításából ad pontszámot. | Modell B a projektben. | njú-tröl éj-dí |
| Deterministic Contrastive Loss (**DCL**) | determinisztikus kontrasztív veszteség | Összehasonlító hibamérték negatív batch nélkül. | NeuTraL AD pontszámának alapja (részlet a matek guide-ban). | dí-szí-el |
| Intrusion Detection System (**IDS**) | behatolásjelző rendszer | Gyanús hálózati eseményeket jelez. | A projekt passzív IDS jellegű elemző. | áj-dí-esz |
| Network flow | hálózati flow / kapcsolat-összefoglaló | Egy kapcsolat statisztikai sora. | Időtartam, bájt, csomag CIC-IDS2017-ben. | fló |
| Anomaly score | anomáliapontszám | A gyanú mértékét jelző szám. | Magasabb pontszám = gyanúsabb esemény. | szkór |
| Threshold | küszöbérték | A vonal, amely felett riasztunk. | Validációs normál adatból állítjuk. | tresold |
| False Positive Rate (**FPR**) | téves riasztási arány | Normál esetek gyanúsként jelölésének aránya. | Cél-FPR vs mért FPR szétválasztva. | ef-pí-ár |
| True Positive Rate (**TPR**) | találati arány | Megtalált valódi támadások aránya. | A küszöb feletti támadások aránya. | tí-pí-ár |
| Area Under ROC Curve (**AUROC**) | ROC-görbe alatti terület | Rangsorolási minőség egyik mutatója. | 2. féléves összehasonlításban szerepel. | órok / áj-jú-rok |
| Average Precision (**AP**) | átlagos precízió | Rangsor minőségét mérő elsődleges mutató. | Ritka támadásoknál fontosabb, mint az accuracy. | éj-pí |
| Precision–Recall AUC (**PR-AUC**) | PR-görbe alatti terület | Másik rangsor-metrika; a trapéz közelítés ≠ AP. | A matek guide külön példán mutatja. | pí-ár ók |
| Mean Squared Error (**MSE**) | átlagos négyzetes hiba | Átlagos négyzetes eltérés. | Masked DAE rekonstrukciós hibájához kapcsolódik. | em-esz-í |
| User Interface (**UI**) | felhasználói felület | Amit a felhasználó lát és kezel. | Tervezett Streamlit nézetek. | jú-áj |
| Minimum Viable Product (**MVP**) | minimálisan működő termék | Első használható változat. | 2. féléves Streamlit MVP. | em-ví-pí |
| Proof of Concept (**POC**) | koncepcióigazolás | Kis ellenőrző próba, nem teljes kísérlet. | `poc/` szintetikus füstteszt. | pí-ó-szí |
| Central Processing Unit (**CPU**) | processzor | Általános számító egység. | Hallgatói gépes futtathatóság. | szí-pí-jú |
| Graphics Processing Unit (**GPU**) | grafikus processzor | Gyors párhuzamos számítás. | Opcionális gyorsítás tanításhoz. | dzsí-pí-jú |
| Random Access Memory (**RAM**) | memória | Gyorsan elérhető munkamemória. | Nagy táblák betöltésének korlátja. | rem |
| Video RAM (**VRAM**) | videomemória | GPU saját memóriája. | Nagy modelleknél lehet szűk keresztmetszet. | ví-rem |
| CIC-IDS2017 | — | Nyilvános hálózati forgalmi adathalmaz. | Jóváhagyott primer benchmark. | szík-áj-dí-esz 2017 |
| Isolation Forest | — | Klasszikus fa-alapú anomáliadetektor. | Kivezetve, mert nem SSL. | ájszoléjsön foreszt |
| PyTorch | — | Mélytanuló keretrendszer. | Mindkét SSL modell ehhez igazodik. | pájtórcs |
| pandas | — | Táblázatos adatkezelő könyvtár. | CSV/Parquet előkészítés. | pendesz |
| Parquet | — | Hatékony táblázatos fájlformátum. | Feldolgozott adatok tárolása. | parkvé |
| Streamlit | — | Gyors Python webes felületkészítő. | Tervezett 4 nézetes MVP. | sztrímlit |
| pytest | — | Automatikus tesztkeretrendszer. | `poc/tests` szerződés-tesztek. | pájteszt |
| GitHub | — | Kódverzió-kezelő és publikációs felület. | A projekt nyilvános repója. | git-háb |

## Gyors emlékeztető

- **γ (gamma):** döntési küszöb a validációs normál pontszámokból.
- **τ (tau):** NeuTraL AD hőmérséklet-paraméter; **nem** a riasztási küszöb.
- **train / val / test:** tanítás / küszöbállítás / független ellenőrzés.
