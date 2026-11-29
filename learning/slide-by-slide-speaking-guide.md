# Diáról diára beszédterv (`slide-by-slide-speaking-guide.md`)

Ez a beszédterv mindkét PowerMD-prezentációhoz megadja a javasolt időbeosztást, a szóbeli nyitó- és átvezető mondatokat, valamint azt, hova mutass a kivetítőn — anélkül, hogy felolvasnád a diákat.

---

## I. Presentation 2 — Kezdeti technikai javaslat (2026-12-02, 13 dia, ~9 perc)

| Dia | Cím | Célidő | Mit mondj saját szavaiddal (vázlat) | Vizuális fókusz / Átvezetés |
| --- | --- | --- | --- | --- |
| **1** | Cím | 0:20 | Köszöntés, téma (`2026-ST-02`), jóváhagyott CIC-IDS2017 és kizárólagos SSL-irány megnevezése. | Nézz a közönségre; *„Kezdjük azzal, mi változott P1 óta.”* |
| **2** | Mérföldkövek P1 óta | 0:30 | Emeld ki a 3 kártyát: téma+CIC jóváhagyva; Isolation Forest kivezetve (tiszta SSL, nincs előre győztes); `02-specification` + 5 ADR + GitHub Projects frissítve. | Mutass a középső cián kártyára; *„Miért pont a kizárólagos SSL?”* |
| **3** | Miért kizárólagos SSL? | 0:40 | Táblázatos flow-nál nincs képi/szöveges szomszédság (Wang 2024: prediktív, kontrasztív, hibrid). Nem keverünk fa-alapú modellt neurális reprezentációtanulással. | Bal→jobb panelek; *„Nézzük a szakirodalmi térképet.”* |
| **4** | Szakirodalmi háttér | 0:45 | Mutasd be a 4 sort: rekonstrukciós (Vincent, VIME → Masked DAE), tanulható transzformációs (NeuTraL AD, ICML 2021), SCARF/SubTab mint SSL-tartalék, PCAP/Graph mint jövőbeli irány. | Emeld ki a `NeuTraL AD` sort; *„Lépjünk be először a Masked DAE-ba.”* |
| **5** | Modell A · Masked DAE | 0:50 | Véletlen maszk + zaj → tiszta vektor rekonstrukciója. Tesztidőben maszk nélkül MSE pontszám + oszloponkénti reziduum → **top-5 jellemző** az elemzőnek (`FR-19`). | Mutass a veszteségképletre; *„Most nézzük a teljesen más elvű B modellt.”* |
| **6** | Modell B · NeuTraL AD | 0:50 | $K$ tanult transzformáció + közös enkóder + DCL. Előny táblázatos flow-n: nem kell kézzel augmentációt tippelni, és a DCL $S(x)$ közvetlenül determinisztikus pontszám negatív minibatch nélkül. | Mutass az $S(x)$ képletre; *„Tegyük egymás mellé a két modellt.”* |
| **7** | Modell összehasonlítás | 0:40 | Hangsúlyozd az indukciós torzítás eltérését (input-korreláció vs látens invariancia) és a sárga figyelmeztetést: **nincs előre kihirdetett győztes**. | Emeld ki az alsó calloutot; *„Mindkettő alapja a tiszta adat — nézzük a CIC-IDS2017-et.”* |
| **8** | CIC-IDS2017 és hibái | 0:45 | Sharafaldin (2018): 5 nap, ~2,83M flow, hétfő `BENIGN`. Engelen (2021) / Liu (2022): >25% TCP appendix, `FIN`/`RST`/címkezaj → javított kiadás preferált, `Flow ID`/IP/`Timestamp` tiltva. | Mutass a jobb oldali figyelmeztető kártyára; *„Hogyan lesz ebből szivárgásmentes split?”* |
| **9** | Split és küszöb | 0:45 | Kövesd a Mermaid nyilakat: hétfő/blokkok → `train_normal` (`assert 0 támadás`) + `val_normal`; kedd–péntek → `test` + LOAFO. Scaler `fit` csak `train_normal`-on. Küszöb: $\tau = Q_{1-\alpha}(S(\text{val\_normal}))$, alapértelmezett 1% FPR. | Mutass a `fit scaler/imputer` élekre; *„Milyen metrikákkal mérünk ezen?”* |
| **10** | Metrikák és LOAFO | 0:45 | Accuracy csapda (<1% támadásnál dummy = 99%). Elsődleges: **PR-AUC**, mellette **AUROC**, **TPR @ 0,5%/1%/5% FPR**, **LOAFO** holdout, több seed, erőforrásmérés. | Bal: miért nem accuracy; Jobb: LOAFO; *„Hogyan áll össze ebből a rendszer?”* |
| **11** | Rendszerarchitektúra | 0:50 | Kövesd végig balról jobbra a Mermaid folyamatot: UI → YAML/Seed → CIC Adapter → Preprocess → két párhuzamos PyTorch SSL-ág → közös `val_normal` küszöb → kiértékelés → UI. Nincs blokkoló kimenet! | Kövesd kézzel a nyilakat; *„Milyen stackkel valósítjuk ezt meg?”* |
| **12** | Stack és Streamlit MVP | 0:50 | Python 3.11+ + PyTorch + `pandas`/Parquet + `scikit-learn` (csak skálázó/metrika) + `pytest`/`ruff`. Streamlit 4 lépése (`Dataset → Preprocess → Run/Compare → Alerts`); CLI+export tartalék. | Bal: stack; Jobb: 4 lépés; *„Zárjuk a kockázatokkal és a 2. féléves ütemtervvel.”* |
| **13** | Kockázatok és ütemterv | 0:55 | Compute/memória → subset/batch, végső esetben is csak SSL (SCARF/SubTab + ADR); hétfő vs kedd–péntek drift mérése M2-ben; M1–M6 ütemterv GitHub Projects-ben. Köszönd meg és nyisd meg a kérdéseket! | Határozott, nyugodt lezárás. |

---

## II. Presentation 1 (Revised SSL) — Rövid beszédterv (8 dia, ~5 perc)

| Dia | Cím | Célidő | Kulcsüzenet | Átvezetés |
| --- | --- | --- | --- | --- |
| **1** | Cím | 0:20 | 2026-10-21-i P1 átdolgozott, SSL-tiszta verziója (az eredeti megőrizve). | *„Nézzük a kiinduló problémát.”* |
| **2** | Probléma és cél | 0:35 | Normál forgalomból tanuló önfelügyelt rendszer; anomália ≠ biztos támadás. | *„Kik a célfelhasználók?”* |
| **3** | Célfelhasználók | 0:30 | Elemző (lista), Kutató (2 SSL összehasonlítás), Témavezető (rigor); egyfelhasználós MVP. | *„Ebből adódik a hatókör.”* |
| **4** | Jóváhagyott hatókör | 0:35 | Benne: CIC + 2 SSL + validált küszöb + UI. Kívül: támadás, forgalomgenerálás, blokkolás. | *„Milyen sikerkritériumokkal mérjük?”* |
| **5** | Sikerkritériumok | 0:40 | 5 objektív kritérium; tervezett ≠ mért; PR-AUC és LOAFO, nem accuracy. | *„Melyik két SSL-modellt választottuk?”* |
| **6** | Két SSL-irány | 0:40 | Masked DAE (prediktív) vs NeuTraL AD (kontrasztív DCL); nincs IF/OCSVM/PCA. | *„Hogyan fut végig az adat?”* |
| **7** | Fő felhasználói út | 0:40 | CIC-IDS2017 → tisztítás → normal-only SSL → `val_normal` küszöb → lista/összehasonlítás. | *„Hol tartunk most?”* |
| **8** | Állapot és roadmap | 0:40 | P1 kész, ADR-ek kész, GitHub Projects, P2 (12.02.) és 2. féléves PyTorch+Streamlit prototípus. | Köszönés + kérdések. |
