# Diáról diára védési beszédterv (`slide-by-slide-speaking-guide.md`)

Minden egyes diához megadja az öt kritikus szempontot: **Mit mondj**, **Mit érts**, **Mit ne állíts**, **Várható vizsgáztatói kérdések** és **Helyes válaszok**.

> **Mélyebb, nulláról tanító kézikönyv (mind a 16 diához A–J fejezetekkel):** [`learning/presentation-2-training.md`](presentation-2-training.md)  
> **Telefonos `@note` tartalék:** [`learning/presentation-2-notes.md`](presentation-2-notes.md) · [`learning/presentation-1-notes.md`](presentation-1-notes.md)

---

## I. Presentation 2 — Kezdeti technikai javaslat (`00-project/04-presentation-2.md`, pontosan 16 dia, cél: ~9–10 perc)

### 01. dia — Címdia (`0:20`)
- **Mit mondj:** Köszöntsd a hallgatóságot, nevezd meg magad (`Horváth Ádám`, `DJLZI4`), a projektet (`2026-ST-02`), a témavezetőt (`Tamás STORCZ`, brief szerint) és a célt: 2. féléves megvalósítás kezdeti technikai javaslata (`2026-12-02`).
- **Mit érts:** Az 1. félév tervezési fázis; a teljes CIC-IDS2017 benchmark és a felhasználói felület a 2. félév feladata.
- **Mit ne állíts:** Ne mondd, hogy már kész vagy CIC-IDS2017-en lemért a rendszer.
- **Várható vizsgáztatói kérdés:** *Ez már egy lefutott, mért rendszer?*
- **Helyes válasz:** Nem, ez az 1. féléves kezdeti technikai javaslat; a teljes CIC-IDS2017 kísérlet (`M1`–`M4`) és a Streamlit MVP (`M5`) a 2. félév feladata.

### 02. dia — Változások az 1. prezentáció óta (`0:35`)
- **Mit mondj:** Válaszd szét a bal és a jobb oldalt: bal oldalon a megerősített alapok (téma, passzív hatókör, **CIC-IDS2017** jóváhagyva, Isolation Forest kivezetve, `03-presentation-1.md` történetileg megőrizve); jobb oldalon a saját technikai javaslataink (**Masked DAE + NeuTraL AD**, **Engelen-kiadás** ajánlása, frissített `02-specification.md` + `ADR-001`–`005`, **GitHub Projects** javaslata).
- **Mit érts:** A CIC-IDS2017 jóváhagyott, az Engelen-kiadás és a GitHub Projects javasolt (még egyeztetés alatt).
- **Mit ne állíts:** Ne mondd, hogy az Engelen-kiadás külön jóváhagyott, vagy hogy élő GitHub Projects tábla már létezik.
- **Várható vizsgáztatói kérdés:** *Miért nem tartottátok meg az Isolation Forestet kontrollként?*
- **Helyes válasz:** A végleges projektirány kizárólagos SSL-összehasonlítást tűz ki (`ADR-003`), így két eltérő SSL-paradigmát vetünk össze azonos PyTorch alapon.

### 03. dia — Aktualizált specifikáció (`0:30`)
- **Mit mondj:** Négy szóban: flow-tábla be → szivárgásmentes tisztítás és 2 SSL modell → soronkénti anomáliapontszám és szűrhető riasztási lista ki (Masked DAE top-5 eltérő jellemzővel). Piros kártya: szigorúan passzív hatókör, nincs támadás, forgalomgenerálás, blokkolás vagy klasszikus detektor (`ADR-001`, `FR-18`).
- **Mit érts:** Miben frissült a `02-specification.md` a P1 óta (`BR-12` CIC hibakezelés, `FR-12` $\gamma$ küszöb, `FR-15` LOAFO, klasszikus detektorok eltávolítása).
- **Mit ne állíts:** Ne ígérj valós idejű PCAP-szippantást vagy tűzfal-blokkolást (IPS).
- **Várható vizsgáztatói kérdés:** *Miben tér el az új specifikáció a P1-ben bemutatottól?*
- **Helyes válasz:** Teljesen kikerültek belőle a klasszikus baseline-ok, bekerült a CIC-IDS2017 hibakezelés (`BR-12`), a validációs $\gamma$ küszöb (`FR-12`) és a LOAFO protokoll (`FR-15`).

### 04. dia — Felhasználói folyamatok és követelmények (`0:35`)
- **Mit mondj:** Kövesd a 4 dobozt (`Adatbetöltés → Előfeldolgozás → Modellfuttatás → Anomáliák listája`), és emeld ki a kulcs garanciákat: `FR-07` (`0` támadás a `train_normal`-ban), `FR-08` (scaler `fit` csak `train_normal`-on), `FR-12`/`FR-19` ($\gamma$ küszöb + top-5), valamint `NFR-01` (seed + YAML), `NFR-02` (elkülönített artefaktok), `NFR-04` (hallgatói gépen futtatható).
- **Mit érts:** Mit jelent a futásidejű *hard guard* és miért fontos a `NFR-04` erőforrás-korlát a ~2,83M soros CIC-IDS2017 miatt.
- **Mit ne állíts:** Ne olvasd fel mind a 20 funkcionális követelményt a diáról!
- **Várható vizsgáztatói kérdés:** *Miért olyan kritikus a `NFR-04` erőforrás-korlát?*
- **Helyes válasz:** Mert a CIC-IDS2017 több millió sort tartalmaz; olyan SSL modelleket választottunk, amelyek 2. félévben átlagos hallgatói gépen is megbízhatóan lefuttathatók.

### 05. dia — Önfelügyelt tanulás és modellválasztás (`0:40`)
- **Mit mondj:** Használd a kitakart szavas mondat hasonlatát — hálózati flow-n normál forgalomból tanul a modell rejtett szabályszerűségeket támadáscímke nélkül. Két eltérő SSL-elvet vetünk össze (**Masked DAE** rekonstrukció vs **NeuTraL AD** kontrasztív transzformáció), 9 szakmai szempont alapján (`docs/research-review.md`).
- **Mit érts:** Mi a *pretext feladat* és az *indukciós torzítás*; miért maradt ki az IF / OCSVM / LOF / PCA (mert nem SSL).
- **Mit ne állíts:** Ne mondd, hogy az Isolation Forest „rossz” — módszertanilag nem SSL, ezért marad ki.
- **Várható vizsgáztatói kérdés:** *Miért nem csak egyetlen SSL modellt implementáltok?*
- **Helyes válasz:** A projektbrief legalább két megközelítés módszertani összehasonlítását várja el; két eltérő SSL-család ad valódi tudományos kontrasztot.

### 06. dia — Modell A · Masked Denoising Autoencoder (`0:45`)
- **Mit mondj:** Kövesd a 6-lépéses ábrát: tanításkor maszk + zaj ($\tilde{x} = (1-m)\odot x + \varepsilon$) roncsolja a normál bemenetet, a háló az eredeti `x`-et állítja vissza MSE veszteséggel. Tesztidőben már **tiszta, maszk nélküli** bemeneten kapunk determinisztikus $S_{\text{DAE}}(x)$ pontszámot és **top-5 oszlop-reziduumot**.
- **Mit érts:** A maszkolás megakadályozza a triviális identitás-másolást; a reziduum $(x_j - \hat{x}_j)^2$ közvetlen elemzői támpont.
- **Mit ne állíts:** Soha ne mondd, hogy tesztidőben is maszkolunk!
- **Várható vizsgáztatói kérdés:** *Miért kell a maszkolás, miért nem elég egy sima autoencoder?*
- **Helyes válasz:** Egy sima autoencoder túl bő szűk keresztmetszettel egyszerűen bemásolhatja a bemenetet; a maszkolás rákényszeríti a jellemzők közti összefüggések megtanulására.

### 07. dia — Modell B · NeuTraL AD (`0:45`)
- **Mit mondj:** Táblázatos flow-adatnál nem lehet „képet elforgatni”, ezért a NeuTraL AD (Qiu et al., ICML 2021) maga tanul meg $K$ transzformációt ($T_1 \dots T_K$). A kontrasztív DCL közel tartja az egyes nézeteket az eredetihez, de távol egymástól — és negatív batch nélkül, közvetlenül adja a determinisztikus $S_{\text{NeuTraL}}(x)$ pontszámot. Hangsúlyozd: $\tau > 0$ hőmérséklet, **nem** $\gamma$ küszöb!
- **Mit érts:** A DCL nevezőjének $l \neq k$ tagja akadályozza meg a transzformációk összeomlását.
- **Mit ne állíts:** Soha ne keverd össze $\tau$-t (hőmérséklet) és $\gamma$-t (riasztási küszöb)!
- **Várható vizsgáztatói kérdés:** *Mi akadályozza meg, hogy a $K$ transzformáció ugyanazt adja vissza?*
- **Helyes válasz:** A nevezőben lévő $l \neq k$ taszító tag bünteti, ha a különböző transzformált nézetek egymásra esnek a látens térben.

### 08. dia — A két SSL-modell összehasonlítása (`0:35`)
- **Mit mondj:** Vesd össze a két modellt 5 szempontból: elv, pontszám, erősség, korlát, számítási igény. A Masked DAE ereje a gyorsaság és a natív top-5 oszlopmagyarázat; a NeuTraL AD-é a kézi augmentáció nélküli tanult nézet-invariancia. **Nincs előre kihirdetett győztes.**
- **Mit érts:** Miért vizsgáltuk az alternatívákat (`docs/research-review.md`): NPT-AD túl drága CPU-n, MCM (ICLR 2024) opcionális 2. féléves SSL bővítés.
- **Mit ne állíts:** Soha ne mondd, hogy a NeuTraL AD „modernebb, ezért jobb lesz”.
- **Várható vizsgáztatói kérdés:** *Miért nem egy 2024-es Transformer modellt (pl. NPT-AD) választottatok?*
- **Helyes válasz:** Az NPT-AD cross-sample figyelemköltsége túl magas CIC-IDS2017 CPU-futtatáshoz; a 2024-es MCM-et opcionális 2. féléves bővítésként tartjuk nyilván (`docs/research-review.md`).

### 09. dia — CIC-IDS2017 és adatfeldolgozás (`0:40`)
- **Mit mondj:** A jóváhagyott CIC-IDS2017 5 munkanap (~2,83M flow, 80+ numerikus oszlop), hétfő tisztán `BENIGN`, kedd–péntek +14 támadáscsalád. Ismerjük Engelen (2021) és Liu (2022) megállapítását (>25% TCP `FIN` appendix és címkezaj), ezért javasoljuk az Engelen-kiadást (külön jóváhagyás még nincs). Kidobjuk a `Flow ID`, IP, `Timestamp` és címke oszlopokat; `Inf → NaN`; `RobustScaler` csak `train_normal`-on.
- **Mit érts:** Miért jó a `RobustScaler` vastag farkú flow-adatokra, és miért irodalmi tény (nem saját mérés) a >25%.
- **Mit ne állíts:** Ne mosd össze a jóváhagyott CIC-IDS2017-et a javasolt Engelen-kiadással, és ne mondj kitalált saját CIC-számot!
- **Várható vizsgáztatói kérdés:** *Miért tiltjátok ki az IP-címet és az időbélyeget?*
- **Helyes válasz:** Mert a modell nem hálózati viselkedést tanulna, hanem bemagolná, melyik támadó gép melyik órában indult (adatszivárgás).

### 10. dia — Anomáliapontszám és validációs $\gamma$ küszöb (`0:35`)
- **Mit mondj:** Kövesd az 5-lépéses felső láncot (`Flow x → Pontszám S → val_normal → Küszöb γ → Riasztás`). Nagyobb $S(x)$ = erősebb eltérés; riasztás pontosan akkor, ha $S(x) \ge \gamma$; validációs cél-FPR $\alpha \in \{0{,}5\%, 1\%, 5\%\}$. Tilos `test`-en hangolni (*threshold leakage*), és a `train_normal` is túlilleszkedhet → ezért kell a független `val_normal`.
- **Mit érts:** Miért térhet el a tényleges teszt FPR a validációs $\alpha$-tól (napok közti `BENIGN` drift).
- **Mit ne állíts:** Ne találj ki konkrét küszöbszámot CIC-re, és ne keverd össze $\gamma$-t és $\tau$-t!
- **Várható vizsgáztatói kérdés:** *Mi van, ha a teszten a tényleges FPR magasabb lesz, mint a validációs 1%?*
- **Helyes válasz:** A napok közti eloszláseltolódás (drift) miatt eltérhet; ezért a cél-FPR-t és a ténylegesen mért teszt FPR-t mindig külön riportáljuk.

### 11. dia — Kiértékelési és tesztelési stratégia (`0:40`)
- **Mit mondj:** Szigorú háromosztatú split (`train_normal` / `val_normal` / `test`) + **LOAFO** (egy támadáscsalád teljesen kizárva az előkészítésből). Kiegyensúlyozatlan metrikák: **Average Precision (AP)** (külön a trapezoid PR-AUC-tól, Davis & Goadrich 2006), **AUROC**, **Precision / Recall**, **TPR($\gamma$)** vs **ROC TPR@FPR**, külön cél vs mért FPR; **Accuracy tiltva** fő metrikaként; több seed (`42, 43, 44`).
- **Mit érts:** A szintetikus POC füstteszt számai nem CIC-IDS2017 benchmark-eredmények.
- **Mit ne állíts:** Ne keverd össze az AP-t a trapezoid PR-AUC-val, és ne mutasd be a szintetikus POC számait CIC-eredményként!
- **Várható vizsgáztatói kérdés:** *Mi a különbség a `TPR(γ)` és a ROC-alapú `TPR@FPR` között?*
- **Helyes válasz:** A `TPR(γ)` a validációból hozott éles küszöb teljesítményét méri (drift mellett is), a ROC-alapú érték pedig az ideális rangsorolást mutatja rögzített teszt-FPR mellett.

### 12. dia — Rendszerarchitektúra (`0:30`)
- **Mit mondj:** Kövesd az 5-modulos láncot (`Dataset → Preprocessing → SSL Models → Evaluation → User Interface`). Mindkét SSL modell pontosan ugyanazt a Parquet adatot, seedet és kiértékelőt kapja — garantáltan fair összehasonlítás, elkülönített artefaktokkal (`NFR-02`) és passzív elemzői nézettel.
- **Mit érts:** Hogyan biztosítja a moduláris felépítés a szivárgásmentességet és a hibaelkülönítést.
- **Mit ne állíts:** Ne ígérj valós idejű tűzfal-vezérlést vagy mikroszolgáltatás-architektúrát.
- **Várható vizsgáztatói kérdés:** *Mi történik, ha az egyik modell futása memóriahibával leáll?*
- **Helyes válasz:** A két modell elkülönített artefaktokba ment (`NFR-02`), így a másik modell eredményei teljesen sértetlenek maradnak.

### 13. dia — Technológiai stack (`0:30`)
- **Mit mondj:** Minden sorhoz 1 mondat: Python 3.11+, PyTorch (mindkét SSL modell), pandas + Parquet (gyors oszlopos tárolás), `scikit-learn` (szigorúan **csak** skálázók és metrikák, detektor tiltva!), Streamlit (4-lépéses passzív MVP + CLI/export tartalék), `pytest` + `ruff`, GitHub (`GitHub Projects` javasolt, Trello-csere nyitott).
- **Mit érts:** Mit igazol már most a minimális szintetikus POC (`poc/ssl_smoke.py`, 13/13 zöld `pytest`, 0 `ruff`).
- **Mit ne állíts:** Ne felejtsd ki a `scikit-learn` korlátozását (nincs IF/OCSVM)!
- **Várható vizsgáztatói kérdés:** *Van-e már futó kódotok ezzel a stackkel?*
- **Helyes válasz:** Igen, egy minimális szintetikus füstteszt (`poc/ssl_smoke.py`) 13/13 zöld `pytest` teszttel és 0 `ruff` hibával, ami a szivárgásellenes szabályokat ellenőrzi — hangsúlyozva, hogy ez nem CIC-benchmark.

### 14. dia — Tervezett felhasználói felület (`0:35`)
- **Mit mondj:** Mondd ki azonnal: ez egy **tervezett Streamlit MVP drótváz**, még nem implementált rendszer, a benne látható `4.82` és `3.91` csak szemléltető helykitöltő! Az elemző 4 fülön megy végig (`1. Dataset → 2. Preprocess → 3. Compare → 4. Alerts → CSV / JSON`), látja a $\gamma$ fölötti gyanús flow-kat és a top eltérő jellemzőket.
- **Mit érts:** Hogyan kapcsolódik a UI a passzív hatókörhöz (`ADR-001`) és mi a tartalék (`ADR-005` CLI + export).
- **Mit ne állíts:** Soha ne mondd, hogy a wireframe számai valós CIC-mérések, vagy hogy az UI már kész!
- **Várható vizsgáztatói kérdés:** *Mi van, ha a Streamlit fejlesztése elvenné az időt a kísérletektől?*
- **Helyes válasz:** Az `ADR-005` szerint a CLI + CSV/JSON export dokumentált tartalék, de a 4-füles Streamlit MVP kis kódméretű és priorizált.

### 15. dia — Második féléves megvalósítási terv (`0:30`)
- **Mit mondj:** Hat logikus mérföldkő (`M1 Adat → M2 Preprocess → M3 Modellek → M4 Mérés → M5 UI MVP → M6 Teszt`), a `05-project-2-roadmap.md`-ben `WP-01`–`WP-16` munkacsomagokra bontva elfogadási feltételekkel. Tudatosan nem találunk ki előre 2. féléves naptári dátumokat.
- **Mit érts:** Melyik lépések függenek egymástól, és hogy a PM-tábla CSV-sablonja kész, de az élő tábla létrehozása még manuális teendő.
- **Mit ne állíts:** Ne mondj kitalált 2. féléves dátumokat, és ne állítsd, hogy az élő PM-tábla már létre van hozva!
- **Várható vizsgáztatói kérdés:** *Hogyan követitek a 2. féléves feladatokat?*
- **Helyes válasz:** Elkészült a teljes `WP-01`–`WP-16` feladatstruktúra és CSV-sablon; a GitHub Projects használata javasolt, de a kurzus által említett Trello kiváltását még egyeztetjük.

### 16. dia — Kockázatok, hivatkozások és összefoglalás (`0:40`)
- **Mit mondj:** Három fő kockázat + kezelés: (1) napok közti drift → M2 mérés + külön cél/teszt FPR; (2) CICFlowMeter hibák → Engelen-kiadás javaslata + minőségriport; (3) CPU/RAM limit → mini-batch/subset, és a tartalék is **csak SSL** (`MCM`/`SCARF`/`SubTab`). Zárd tisztán: az 1. féléves SSL-architektúra, protokoll és 22 forrásos irodalmi alap készen áll a 2. féléves `M1` indulásra. Köszönd meg a figyelmet!
- **Mit érts:** Az 5 kiemelt hivatkozás szerepe (Qiu 2021, Vincent 2008, Engelen 2021, Sharafaldin 2018, Davis & Goadrich 2006).
- **Mit ne állíts:** Ne ígérj győztest és ne említs nem létező mért eredményt!
- **Várható vizsgáztatói kérdés:** *Mi az egész 1. féléves tervezés legfontosabb garanciája?*
- **Helyes válasz:** A kizárólagos SSL-tisztaság (`ADR-003`), a szivárgásmentes `val_normal` $\gamma$ küszöb (`ADR-004`) és az őszinte, reprodukálható összehasonlítás előre kihirdetett győztes nélkül.

---

## II. Presentation 1 (Revised SSL) — 5-szempontos áttekintés (`00-project/03-presentation-1-revised.md`, 8 dia, ~5 perc)

| Dia | Mit mondj | Mit érts | Mit ne állíts | Várható kérdés → Helyes válasz |
| --- | --- | --- | --- | --- |
| **1. Cím** | P1 átdolgozott, SSL-tiszta változata (`2026-ST-02`) | Eredeti `03-presentation-1.md` érintetlenül megőrizve | Ne mondd, hogy felülírtad a régi P1-et | *Miért van két P1?* → Történeti megőrzés + SSL-frissítés. |
| **2. Probléma és cél** | Normál forgalomból tanuló eltérésjelzés pontszámmal | Címke csak `test`-hez kell | Ne ígérj 100% zero-day védelmet | *Honnan tudjuk, hogy jó?* → Szeparált `test` + LOAFO. |
| **3. Célfelhasználók** | Elemző, Kutató/hallgató, Témavezető | Helyi, egyfelhasználós Streamlit MVP | Ne ígérj RBAC-ot vagy céges portált | *Kell login?* → Nem, helyi kutatói MVP. |
| **4. Hatókör és döntések** | Benne: CIC + 2 SSL + $\gamma$ + UI; kívül: támadás/blokkolás/IF | Passzív határ (`ADR-001`–`003`) | Soha ne ígérj tűzfalblokkolást | *Miért tilos a blokkolás?* → Passzív brief határ (`ADR-001`). |
| **5. Felhasználói folyamat** | 4 lépés: betöltés → előfeldolgozás → SSL futtatás → lista | `Flow ID`/IP/`Timestamp` tiltva, normal-only split | Ne mondd, hogy az UI már elkészült | *Mi lesz az `Inf`/`NaN`-okkal?* → 2. lépésben riportálva és tisztítva. |
| **6. Követelmények** | Hard guard (`FR-07`), `val_normal` $\gamma$, AP/AUROC/LOAFO | Nincsenek még mért CIC-eredmények | Ne mondj kitalált százalékot | *Miért nem jó az accuracy?* → Ritka támadásoknál félrevezető. |
| **7. Két SSL irány** | Masked DAE (rekonstrukció) vs NeuTraL AD (kontrasztív) | Két eltérő SSL-elv, nincs IF és nincs győztes | Ne tarts mélytanulási előadást P1-en | *Miért nincs IF baseline?* → Tiszta SSL-kontraszt (`ADR-003`). |
| **8. Következő lépések** | P1-alapok + ADR-ek kész → P2 (`12.02.`) → 2. félév MVP | Élő PM-tábla még nincs (Trello vs GitHub Projects nyitott) | Ne találj ki nem létező tábla-URL-t | *Miért maradt meg az eredeti P1?* → Történeti átláthatóság. |
