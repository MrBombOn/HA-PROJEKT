# Presentation 2 — Önálló telefonos előadói jegyzetek (`2026-12-02`)

**Forrás:** [`00-project/04-presentation-2.md`](../00-project/04-presentation-2.md)  
**Használat:** Telefonos tartalékjegyzet a 2026-12-02 reggeli védéshez, ha a PowerMD telefonos távirányító (`Start remote → QR → Approve`) helyett önálló szöveges jegyzetet használsz. Minden diánál pontosan megegyezik a beágyazott `<!-- @note -->` blokkal.

---

## 1. dia — Cím (`Cím`)
- **FŐ MONDAT:** Presentation 2: két tiszta önfelügyelt (SSL) architektúra összehasonlítása jóváhagyott CIC-IDS2017 adaton.
- **MONDD EL:** Köszönj, mutatkozz be röviden, és mondd el: a P1 óta a módszertant kizárólagos SSL-re tisztítottuk, a CIC-IDS2017 pedig jóváhagyásra került.
- **FOGALMAK:** *SSL (Self-Supervised Learning)* = címke nélküli adatból önmaga képez felügyelt jellegű előfeladatot (pretext task).
- **FIGYELJ:** Ne olvass fel a diáról; nézz a hallgatóságra!
- **ÁTVEZETÉS:** „Kezdjük azzal, mi változott pontosan az 1. prezentáció óta.”
- **VÁRHATÓ KÉRDÉS:** *Ez már kész, CIC-IDS2017-en lemért rendszer?* — Nem, ez az 1. féléves kezdeti technikai javaslat és reprodukálható terv; a teljes CIC-IDS2017 kísérlet és Streamlit MVP a 2. félév szállítmánya.

## 2. dia — Változások P1 óta (`Változások P1 óta`)
- **FŐ MONDAT:** A legfontosabb változás P1 óta: az Isolation Forestet kivezettük, és két tiszta SSL-módszerre álltunk át.
- **MONDD EL:** Miért jó ez? Mert így nem keverünk össze egy fa-alapú klasszikus modellt egy neurális hálóval; mindkét jelölt valódi önfelügyelt reprezentációt tanul azonos PyTorch pipeline-on. A GitHub Projects feladatszerkezet kész, de élő tábla még nincs — a Trello kiváltását egyeztetni kell.
- **FOGALMAK:** *ADR* = Architecture Decision Record; *Isolation Forest* = klasszikus fa-alapú outlier detektor (nálunk kizárva).
- **FIGYELJ:** Az eredeti `03-presentation-1.md` megmaradt történeti fájlként. Ne állítsd, hogy a GitHub Projects tábla már él.
- **ÁTVEZETÉS:** „Nézzük meg a tudományos indoklást: miért pont a kizárólagos önfelügyelt tanulást választjuk táblázatos hálózati flow-kra?”
- **VÁRHATÓ KÉRDÉS:** *Miért nem tartottátok meg az Isolation Forestet kontrollként?* — A témavezetői és projektirány-döntés alapján kizárólagos SSL-összehasonlítást végzünk; a két eltérő SSL-paradigma önmagában tiszta, fair kísérleti kontrasztot ad (`ADR-003`).

## 3. dia — Miért kizárólagos önfelügyelt tanulás? (`Miért SSL`)
- **FŐ MONDAT:** Flow-táblánál nincs képi/szöveges szomszédság, ezért jól megtervezett táblázatos SSL pretext task kell.
- **MONDD EL:** Wang et al. (2024) felmérése (arXiv preprint, peer-reviewed főművekkel alátámasztva) alapján a prediktív és kontrasztív irányokat választottuk szét, hogy valóban eltérő indukciós torzítást hasonlítsunk össze.
- **FOGALMAK:** *Indukciós torzítás* = milyen szerkezeti feltételezéssel tanul a modell (rekonstrukció vs transzformációs invariancia).
- **FIGYELJ:** Ne állítsd, hogy a mély SSL automatikusan minden feladaton veri a klasszikus módszereket — nálunk a módszertani fókusz a tiszta SSL-összehasonlítás.
- **ÁTVEZETÉS:** „Tekintsük át a konkrét, ellenőrzött 2020–2025-ös szakirodalmi térképet, amiből a két modellt kiválasztottuk.”
- **VÁRHATÓ KÉRDÉS:** *A Wang et al. (2024) cikk lektorált publikáció?* — Nem, arXiv preprint (`arXiv:2402.01204`); a taxonómiánkat peer-reviewed főművek (ICML, NeurIPS, ICLR, IEEE TKDE) egészítik ki, ahogy a `docs/references.md` is elkülöníti.

## 4. dia — Ellenőrzött szakirodalmi háttér (`Szakirodalmi térkép`)
- **FŐ MONDAT:** 2020–2025-ös lektorált SSL-családokból választottuk a két legalkalmasabb, CPU-n is megbízható táblázatos anomáliadetektort.
- **MONDD EL:** Megvizsgáltuk a legújabb 2024–2025-ös módszereket is (MCM ICLR 2024, NPT-AD ICML 2024, MS-IDS 2025, GraphIDS NeurIPS 2025). Az NPT-AD túl nagy számítási igényű, a GraphIDS gráf-topológiát feltételez; a Masked DAE + NeuTraL AD pár tiszta, jól reprodukálható, az MCM pedig dokumentált 2. félévi ablációs bővítés marad.
- **FOGALMAK:** *MCM* = Masked Cell Modeling (ICLR 2024); *NPT-AD* = Non-Parametric Transformer AD (ICML 2024).
- **FIGYELJ:** Minden idézett szerző, helyszín és évszám ellenőrzött a `docs/references.md`-ben.
- **ÁTVEZETÉS:** „Lépjünk be először az A modell, a Masked Denoising Autoencoder működésébe.”
- **VÁRHATÓ KÉRDÉS:** *Miért nem a 2024-es MCM-et vagy NPT-AD-t választottátok a Masked DAE helyett?* — A Masked DAE közvetlenül adja a determinisztikus top-5 reziduumot (`FR-19`) egyszerű architektúrával, az NPT-AD inferencia-költsége túl magas CIC-IDS2017-re, az MCM pedig tanult maszkolási ablációs kiegészítésként nyitva marad a 2. félévre.

## 5. dia — Modell A · Masked Denoising Autoencoder (`Modell A Masked DAE`)
- **FŐ MONDAT:** A Masked DAE maszkolt és zajos bemenetből tanulja meg a normál jellemzők közti összefüggéseket, tesztidőben pedig determinisztikus, maszk nélküli MSE-t ad.
- **MONDD EL:** Fontos a képletben a $(1-m)\odot x$: ahol $m_j=1$, ott maszkolunk (lenullázunk a normalizált térben), így a háló a többi oszlopból következteti ki a hiányzó értéket. Tesztidőben nincs véletlen maszk és zaj, ezért a pontszám 100%-ban determinisztikus.
- **FOGALMAK:** *$\odot$* = elemenkénti (Hadamard) szorzat. *Reziduum $r_j(x)$* = egyetlen oszlop négyzetes rekonstrukciós hibája.
- **FIGYELJ:** A maszkolási arányt ($p$) és a zajszórást ($\sigma$) kizárólag `val_normal`-on ellenőrizzük.
- **ÁTVEZETÉS:** „Ezzel szemben a B modellünk egy teljesen más — kontrasztív transzformációs — SSL-elvvel dolgozik.”
- **VÁRHATÓ KÉRDÉS:** *Tesztidőben is maszkoljátok a bemenetet a Masked DAE-nál?* — Nem; a maszkolás és zaj tanítási pretext feladat. Tesztidőben a tiszta normalizált bemeneten mérjük a determinisztikus $S_{\text{DAE}}(x)$ hibát, hogy a pontszám ne függjön véletlen seedtől.

## 6. dia — Modell B · NeuTraL AD (`Modell B NeuTraL AD`)
- **FŐ MONDAT:** A NeuTraL AD tanult transzformációkkal és determinisztikus kontrasztív veszteséggel közvetlenül ad pontszámot, külön scoring-fej nélkül.
- **MONDD EL:** Ha kérdik, miben más a SCARF-tól vagy SimCLR-től: nem igényel negatív mintákat másik sorokból a tesztidőben, hanem ugyanannak a sornak a $K$ tanult transzformált nézetét veti össze az eredetivel és egymással! Figyelj a jelölésre: itt $\tau$ a hőmérséklet, a döntési küszöbünk pedig $\gamma$.
- **FOGALMAK:** *DCL* = Deterministic Contrastive Loss. *$\tau$* = hőmérséklet-paraméter a koszinusz-hasonlóság élességéhez.
- **FIGYELJ:** Szabályosan mondd ki: a magasabb $S_{\text{NeuTraL}}(x)$ azt jelenti, hogy a minta sérti a normál forgalmon tanult invarianciát.
- **ÁTVEZETÉS:** „Tegyük egymás mellé a két SSL-modellt egy áttekintő tervezési mátrixban.”
- **VÁRHATÓ KÉRDÉS:** *Mi akadályozza meg, hogy a $T_k$ transzformációk mind az identitásra essenek össze?* — A DCL nevezőjében szereplő $\sum_{l \neq k} h(x_k, x_l)$ tag bünteti, ha a különböző transzformált nézetek túl közel kerülnek egymáshoz a látens térben.

## 7. dia — Összehasonlító mátrix (`Modell összehasonlítás`)
- **FŐ MONDAT:** Két valóban eltérő elméleti alapú SSL-módszert hasonlítunk össze, előítélet nélkül.
- **MONDD EL:** Pontosan azért érdekes a kísérlet, mert más típusú támadásoknál (pl. volumetrikus DoS vs ritka Web/BruteForce) várhatóan eltérően viselkedik az input-rekonstrukció és a kontrasztív transzformáció.
- **FOGALMAK:** *Point anomaly* = egyedi kiugró pont; *Volumetric shift* = mennyiségi eltolódás (pl. csomagszám).
- **FIGYELJ:** Ne jelentsd ki, hogy a NeuTraL AD „biztosan jobb”.
- **ÁTVEZETÉS:** „Mindkét modell csak annyira megbízható, amennyire tiszta az adathalmaz — nézzük a CIC-IDS2017 ismert hibáit.”
- **VÁRHATÓ KÉRDÉS:** *Hogyan biztosítjátok a fair összehasonlítást?* — Mindkét modell azonos `train_normal` / `val_normal` / `test` felosztáson, azonos skálázóval, azonos több-seedes protokollal és azonos `val_normal` $\gamma$ küszöbszabállyal fut (`BR-09`).

## 8. dia — CIC-IDS2017 és ismert hibái (`CIC-IDS2017 és hibák`)
- **FŐ MONDAT:** A CIC-IDS2017 jóváhagyott, az Engelen et al. (2021/2022) javított kiadás szakmailag ajánlott; a feltárt hibákat tudatosan kezeljük.
- **MONDD EL:** Ez az egyik legerősebb szakmai pont a védésen: ismerjük a CICFlowMeter TCP FIN appendix hibáját (>25% töredék az eredeti adathalmazban), ezért dokumentáljuk a verziót, egyeztetjük a témavezetővel az Engelen-kiadás használatát, és szivárgó IP/Timestamp mezőket sosem adunk a modellnek!
- **FOGALMAK:** *TCP appendix* = idő előtti FIN-zárás miatt keletkező tartalmatlan 2-csomagos töredék flow.
- **FIGYELJ:** A >25% szám az Engelen et al. (2021) cikkből idézett irodalmi tény, nem saját mérés. Ne állítsd, hogy az Engelen-kiadás külön előjóváhagyást kapott.
- **ÁTVEZETÉS:** „Lássuk, hogyan épül fel a szivárgásmentes felosztás és a validációs $\gamma$ küszöbkalibrálás.”
- **VÁRHATÓ KÉRDÉS:** *Miért használjátok mégis a CIC-IDS2017-et, ha hibás?* — Egyrészt témavezető által jóváhagyott primer benchmark (`ADR-002`), másrészt a javított Engelen-kiadás javaslata és a kötelező minőségjelentés épp a hibák kiküszöbölését biztosítja, miközben az irodalommal összevethető marad.

## 9. dia — Szivárgásmentes split és $\gamma$ küszöb (`Split és küszöb`)
- **FŐ MONDAT:** Szigorú idő-/nap-tudatos split, skálázó fit csak `train_normal`-on, $\gamma$ küszöb csak `val_normal`-ról.
- **MONDD EL:** Kiemelendő kockázat: a hétfői és a kedd–pénteki `BENIGN` forgalom között is lehet eloszláseltolódás (*distribution shift*), ezért a megfigyelt teszt FPR eltérhet a validációs $\alpha$ céltól — ezt a 2. félév M2 fázisában mérjük! Figyelj a jelölésre: $\gamma$ a küszöb, $\tau$ a NeuTraL AD hőmérséklete.
- **FOGALMAK:** *Threshold leakage* = amikor a teszt eloszlásához igazítjuk a riasztási határt. *$\gamma$* = validációs döntési küszöb.
- **FIGYELJ:** Véletlen sor-split csak végső tartalék figyelmeztetéssel.
- **ÁTVEZETÉS:** „Ha már rögzítettük a $\gamma$ küszöböt, milyen metrikákkal mérjük a két modell teljesítményét?”
- **VÁRHATÓ KÉRDÉS:** *Miért nem a `train_normal`-on számoljátok a $\gamma$ küszöböt?* — A tanítóhalmazon a modell túlilleszkedése miatt alacsonyabbak lehetnek a pontszámok, így a küszöb túl alacsony lenne és sok téves riasztást okozna; ezért kell független `val_normal`.

## 10. dia — Kiértékelési protokoll és LOAFO (`Metrikák és LOAFO`)
- **FŐ MONDAT:** Average Precision (AP), külön trapezoid PR-AUC, megfigyelt teszt FPR, TPR@FPR és LOAFO — az accuracy tiltólistás.
- **MONDD EL:** Két fontos szakmai finomság: (1) az Average Precision és a trapezoid PR-AUC nem azonos képletű (Davis & Goadrich, ICML 2006), ezért külön riportáljuk; (2) a validációs $\alpha$ cél-FPR és a teszten ténylegesen mért FPR drift miatt eltérhet, ezért mindkettőt kiírjuk.
- **FOGALMAK:** *AP* = `average_precision_score` (lépcsős, nem interpolált PR összefoglaló). *LOAFO* = Leave-One-Attack-Family-Out.
- **FIGYELJ:** Nincsenek még mért CIC-eredmények! A szintetikus POC számait sosem keverjük össze a CIC-benchmarkkal.
- **ÁTVEZETÉS:** „Nézzük meg, hogyan áll össze mindez egy végponttól végpontig futtatható rendszerarchitektúrává.”
- **VÁRHATÓ KÉRDÉS:** *Miért különböztetitek meg a validációs küszöbnél mért TPR-t a ROC-alapú TPR@FPR-től?* — A validációs $\gamma$ küszöb a valós üzemeltetési döntést méri (ahol a teszt FPR elcsúszhat), míg a ROC-görbéről olvasott TPR@FPR az ideális, eloszláseltolódástól független rangsorolási képességet mutatja.

## 11. dia — Rendszerarchitektúra (`Architektúra`)
- **FŐ MONDAT:** Mindkét SSL-modell azonos előfeldolgozáson, seeden és validációs $\gamma$ kalibráláson osztozik.
- **MONDD EL:** Kövesd végig a diagramot balról jobbra: bemenet → adatadapter → szivárgásmentes preprocess → két párhuzamos PyTorch SSL-ág → közös `val_normal` $\gamma$ küszöb → kiértékelő → Streamlit UI.
- **FOGALMAK:** *Adapter* = adathalmaz-specifikus beolvasó modul, amely egységes belső formátumra hoz.
- **FIGYELJ:** Nincs tűzfalszabály-kimenet a diagram végén.
- **ÁTVEZETÉS:** „Milyen konkrét szoftver-stackkel és 4-lépéses UI-val valósítjuk meg ezt a csővezetéket?”
- **VÁRHATÓ KÉRDÉS:** *Mi történik, ha az egyik modell futása közben memóriahiba lép fel?* — A két ág elszigetelt artefaktba ment (`NFR-02`), így a sikeresen lefutott modell és a korábbi checkpointok sértetlenek maradnak.

## 12. dia — Technológiai stack és elemzői MVP (`Stack és UI`)
- **FŐ MONDAT:** Egységes PyTorch mag + Parquet adatréteg + 4-képernyős passzív Streamlit MVP.
- **MONDD EL:** Ha kérdezik, miért nem FastAPI + React: egyfelhasználós kutatási MVP-hez a Streamlit minimális UI-költséggel ad bemutatható felületet; a CLI+CSV export tartalék marad, ha a UI az ML-mérések rovására menne.
- **FOGALMAK:** *Parquet* = oszlopos bináris formátum, sokkal gyorsabb a CSV-nél nagy flow-tábláknál.
- **FIGYELJ:** `scikit-learn` csak segédeszköz, nem detektor!
- **ÁTVEZETÉS:** „Zárásként nézzük a fő kockázatokat, az SSL-tartaléktervet és a 2. féléves ütemtervet.”
- **VÁRHATÓ KÉRDÉS:** *Van-e már futtatható kódotok?* — Igen, egy minimális szintetikus füstteszt POC (`poc/ssl_smoke.py`) 13/13 zöld `pytest` szerződésteszttel és 0 `ruff` hibával, amely a szivárgásellenes szabályokat, a validációs $\gamma$ küszöböt és a két PyTorch modellt ellenőrzi — hangsúlyozva, hogy ez nem CIC-benchmark.

## 13. dia — Kockázatok és 2. féléves ütemterv (`Kockázatok és ütemterv`)
- **FŐ MONDAT:** Konkrét M1–M6 terv, dokumentált SSL-only tartalékstratégiával a 2. félévre.
- **MONDD EL:** Zárd magabiztosan: a funkcionális specifikáció, az 5 ADR, a két SSL-architektúra és a szivárgásmentes kiértékelési protokoll készen áll a 2. féléves implementációra. A `WP-01..WP-16` munkacsomagok előkészítve állnak; az élő projektkövető tábla létrehozása és a Discussant 2 manuális követése a következő adminisztratív lépés. Köszönd meg a figyelmet!
- **FOGALMAK:** *GitHub Projects* = javasolt feladatkövető tábla (`M1`–`M6` munkacsomagokkal; Trello kiváltása egyeztetésre vár).
- **FIGYELJ:** Ne ígérj előre mért CIC-számokat a védésen, és ne mondd, hogy a GitHub Projects tábla már létezik.
- **ÁTVEZETÉS:** „Köszönöm a figyelmet! Örömmel válaszolok a kérdésekre — akár az SSL-modellek matematikájáról, akár a CIC-IDS2017 protokollról.”
- **VÁRHATÓ KÉRDÉS:** *Mi történik, ha az M3-ban túl lassúnak bizonyul a NeuTraL AD?* — Először hiperparaméter-/subset-optimalizálás (kisebb $K$ vagy rejtett dimenzió), végső esetben pedig dokumentált SSL-tartalék (MCM, SCARF vagy SubTab) külön ADR-rel és témavezetői jóváhagyással; klasszikus modellre sosem lépünk vissza.
