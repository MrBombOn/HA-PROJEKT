# Diáról diára védési beszédterv (`slide-by-slide-speaking-guide.md`)

Minden egyes diához megadja az öt kritikus szempontot: **Mit mondj**, **Mit érts**, **Mit ne állíts**, **Várható vizsgáztatói kérdések** és **Helyes válaszok**.

---

## I. Presentation 2 — Kezdeti technikai javaslat (`00-project/04-presentation-2.md`, 13 dia, cél: ~9 perc)

### 1. dia — Cím (`0:20`)
- **Mit mondj:** Köszöntsd a hallgatóságot, nevezd meg a projektet (`2026-ST-02`), a jóváhagyott CIC-IDS2017 benchmarkot és a kizárólagos SSL-architektúrát (Masked DAE + NeuTraL AD, PyTorch + Streamlit MVP).
- **Mit érts:** Az 1. félév a tervezésről és a kezdeti technikai javaslatról szól; a teljes CIC-IDS2017 kiértékelés a 2. félév feladata.
- **Mit ne állíts:** Ne mondd, hogy ez kész, CIC-IDS2017-en lemért végleges alkalmazás.
- **Várható vizsgáztatói kérdés:** *Mi az 1. és a 2. félév közötti pontos határvonal?*
- **Helyes válasz:** Az 1. félévben a funkcionális specifikáció, az 5 ADR, a két SSL-architektúra, a szivárgásmentes kiértékelési protokoll és egy szintetikus szerződés-ellenőrző POC készült el; a 2. félévben valósul meg a CIC-IDS2017 kísérletsor és a Streamlit MVP.

### 2. dia — Mérföldkövek és módszertani fordulat a P1 óta (`0:35`)
- **Mit mondj:** Három fő előrelépés történt a 2026-10-21-i P1 óta: (1) téma és CIC-IDS2017 jóváhagyva, (2) az Isolation Forestet kivezettük a tiszta SSL-összehasonlítás érdekében, (3) a specifikáció, 5 ADR és a P1-revised összehangolva.
- **Mit érts:** Miért történeti fájl a `03-presentation-1.md`, és miért javasolt (még nem élő táblás) a GitHub Projects.
- **Mit ne állíts:** Ne állítsd, hogy a GitHub Projects tábla már él, vagy hogy a Trello kiváltása hivatalosan jóváhagyott.
- **Várható vizsgáztatói kérdés:** *Miért vezettétek ki az Isolation Forestet kontrollként is?*
- **Helyes válasz:** A módszertani tisztaság érdekében két eltérő önfelügyelt neurális paradigmát (rekonstrukciós vs. kontrasztív transzformációs) vetünk össze azonos PyTorch pipeline-on, klasszikus fák keverése nélkül (`ADR-003`).

### 3. dia — Miért kizárólagos önfelügyelt tanulás? (`0:40`)
- **Mit mondj:** A hálózati flow-rekordok heterogén táblázatos oszlopok, nincs képi vagy szöveges sorrendjük; ezért a pretext feladatnak a normál forgalom oszlopközi összefüggéseit kell megtanulnia.
- **Mit érts:** Mi az indukciós torzítás (*inductive bias*), és mi a különbség a prediktív, kontrasztív és hibrid táblázatos SSL között (Wang et al., 2024 preprint + lektorált főművek).
- **Mit ne állíts:** Ne állítsd, hogy a mély SSL minden táblázatos adaton automatikusan megveri a klasszikus módszereket, és ne hivatkozz a Wang et al. (2024) preprintre lektorált folyóiratcikkként.
- **Várható vizsgáztatói kérdés:** *Miért nehezebb a táblázatos SSL, mint a képi SSL?*
- **Helyes válasz:** Képeknél természetes augmentációk léteznek (forgatás, vágás); táblázatos flow-knál egyetlen oszlop önkényes módosítása érvénytelen hálózati viselkedést hozhat létre, ezért maszkolt rekonstrukciót vagy tanult transzformációt alkalmazunk.

### 4. dia — Ellenőrzött szakirodalmi háttér 2020–2025 (`0:45`)
- **Mit mondj:** Négy lektorált SSL-családot hasonlítottunk össze: prediktív (Vincent, VIME, MCM ICLR 2024, MS-IDS 2025), transzformációs kontrasztív (NeuTraL AD ICML 2021, DRL ICLR 2025), példány-kontrasztív/hibrid (SCARF, SubTab, CLAN) és transformer/gráf SSL (NPT-AD ICML 2024, GraphIDS NeurIPS 2025).
- **Mit érts:** Miért maradt a Masked DAE + NeuTraL AD a fő pár, miért opció az MCM a 2. félévre, és miért esett ki az NPT-AD (inferencia-költség) és a GraphIDS (gráf-bemenet).
- **Mit ne állíts:** Ne állítsd, hogy az MCM-et vagy az NPT-AD-t már leimplementáltuk vagy lefuttattuk.
- **Várható vizsgáztatói kérdés:** *Miért nem a 2024-es MCM-et vagy NPT-AD-t választottátok a Masked DAE helyett?*
- **Helyes válasz:** A Masked DAE egyszerű, reprodukálható és közvetlenül ad determinisztikus top-5 feature reziduumot (`FR-19`); az NPT-AD nagy referenciakészlet-költsége nem skálázódik jól CPU-n CIC-IDS2017-re; az MCM dokumentált 2. féléves opcionális bővítés marad.

### 5. dia — Modell A · Masked Denoising Autoencoder (`0:50`)
- **Mit mondj:** Tanításkor bináris maszk ($m_j \sim \text{Bernoulli}(p)$) és Gauss-zaj ($\epsilon$) roncsolja a bemenetet ($\tilde{x}=(1-m)\odot x+\epsilon$), és a háló a tiszta normál flow-t építi vissza. Tesztidőben maszk nélkül, determinisztikusan mérjük az MSE-t és a top-5 oszlopreziduumot ($r_j$).
- **Mit érts:** A maszkolás megakadályozza a triviális identitás-másolást; a bottleneck mérete kritikus kompromisszum.
- **Mit ne állíts:** Ne mondd, hogy tesztidőben is maszkolunk, és ne keverd össze $m_j=1$ jelentését ($1$ = maszkolt).
- **Várható vizsgáztatói kérdés:** *Miért ad jobb magyarázhatóságot a Masked DAE az elemzőnek?*
- **Helyes válasz:** Mert az összpontszám $S_{\text{DAE}}(x)$ pontosan az oszloponkénti $r_j(x)=(x_j-\hat{x}_j)^2$ hibák átlaga, így a legnagyobb reziduumú 5 jellemző közvetlenül megmutatja, mely flow-metrikák tértek el a tanult normál szerkezettől (`FR-19`).

### 6. dia — Modell B · NeuTraL AD (`0:50`)
- **Mit mondj:** A NeuTraL AD $K \ge 2$ tanulható neurális transzformációt ($x_k = T_k(x)$) és közös $f_\phi$ enkódert tanít egyszerre DCL veszteséggel ($\tau > 0$ hőmérséklet). A nagy előny: nem kell kézzel flow-augmentációt kitalálni, és maga $S_{\text{NeuTraL}}(x)$ a determinisztikus anomáliapontszám.
- **Mit érts:** A számláló ($h(x_k, x)$) közel húzza a transzformált nézetet az eredetihez (szemantika-megőrzés), a nevező $\sum_{l \neq k} h(x_k, x_l)$ tagja pedig taszítja egymástól a különböző nézeteket (összeomlás-megelőzés).
- **Mit ne állíts:** Ne keverd össze a $\tau$ hőmérsékletet a $\gamma$ döntési küszöbbel, és ne állítsd, hogy a NeuTraL AD alapból ad feature-szintű reziduumot.
- **Várható vizsgáztatói kérdés:** *Mi akadályozza meg, hogy minden $T_k$ az identitásfüggvény legyen?*
- **Helyes válasz:** Ha $T_k(x) \approx T_l(x)$, akkor $h(x_k, x_l)$ nagy lesz a DCL nevezőjében, ami megnöveli a veszteséget — így a DCL eltaszítja egymástól a $K$ transzformációt.

### 7. dia — A két SSL-módszer összehasonlítása (`0:40`)
- **Mit mondj:** Két eltérő indukciós torzítás áll szemben egymással: bemeneti feature-korreláció vs. látens szemantikai invariancia. Hangsúlyozd: **nincs előre kihirdetett győztes**.
- **Mit érts:** Miért viselkedhet másként a két modell volumetrikus DoS-on és ritka Web/BruteForce támadásokon.
- **Mit ne állíts:** Soha ne mondd, hogy „a NeuTraL AD erősebb lesz” vagy „a Masked DAE csak egyszerűbb baseline”.
- **Várható vizsgáztatói kérdés:** *Mitől lesz tisztességes (fair) ez az összehasonlítás?*
- **Helyes válasz:** Mindkét modell azonos `train_normal` / `val_normal` / `test` felosztáson, azonos skálázóval, azonos seedeken és azonos `val_normal` $\gamma$ küszöbszabállyal fut (`BR-09`).

### 8. dia — Adatreprezentáció · CIC-IDS2017 és ismert hibái (`0:45`)
- **Mit mondj:** A CIC-IDS2017 (Sharafaldin et al., 2018) jóváhagyott primer adathalmazunk (~2,83M flow, 5 nap). Tudatosan kezeljük az Engelen et al. (2021) és Liu et al. (2022) által feltárt hibákat (>25% TCP appendix, `FIN`/`RST` zaj): az Engelen-féle javított kiadást ajánljuk, és kizárjuk az azonosító/IP/idő oszlopokat.
- **Mit érts:** Mi a TCP appendix hiba, és mi a különbség a jóváhagyott CIC-IDS2017 és az ajánlott Engelen-kiadás között.
- **Mit ne állíts:** Ne mondd, hogy az Engelen-kiadást a témavezető már külön előjóváhagyta, és ne mondd, hogy a >25% a saját mérésünk.
- **Várható vizsgáztatói kérdés:** *Miért maradtok a CIC-IDS2017-nél, ha ennyi hibát találtak benne?*
- **Helyes válasz:** Mert témavezető által jóváhagyott (`ADR-002`) és széles körben összehasonlítható benchmark; a javított Engelen-kiadás ajánlása és a kötelező minőségjelentés (`FR-02`) pontosan ezeket a hibákat kezeli átláthatóan.

### 9. dia — Szivárgásmentes split és validációs $\gamma$ küszöb (`0:45`)
- **Mit mondj:** Kövesd a Mermaid ábrát: idő-/nap-tudatos felosztás (`train_normal` + `val_normal` szigorúan `0` támadással), skálázó `fit` csak `train_normal`-on, döntési küszöb $\gamma = Q_{1-\alpha}(S(\text{val\_normal}))$ (alapértelmezés $\alpha = 1\%$), riasztás ha $S(x) \ge \gamma$.
- **Mit érts:** Miért kell külön `val_normal` a `train_normal` helyett, és miért okozhat hétfő vs kedd–péntek `BENIGN` drift eltérést a validációs $\alpha$ és a megfigyelt teszt FPR között.
- **Mit ne állíts:** Ne nevezzük $\tau$-nak a küszöböt, és ne állítsuk, hogy a teszt FPR garantáltan pontosan 1% lesz.
- **Várható vizsgáztatói kérdés:** *Miért nem elég a `train_normal` 99. percentilisét venni küszöbnek?*
- **Helyes válasz:** A modell enyhén túlilleszkedhet `train_normal`-ra, ezért ott alacsonyabbak a pontszámok — ez túl alacsony $\gamma$-t és sok téves riasztást okozna új normál forgalmon.

### 10. dia — Kiértékelési protokoll · Kiegyensúlyozatlan adaton (`0:45`)
- **Mit mondj:** Az accuracy tiltólistás a ritka támadások miatt. Elsődleges rangsorolási metrikánk az **Average Precision (AP)**, mellette külön riportáljuk a **trapezoid PR-AUC**-t és az **AUROC**-t, küszöbön pedig elkülönítjük a validációs cél-FPR-t a megfigyelt teszt FPR-től, illetve a $\text{TPR}(\gamma)$-t a ROC-alapú TPR@FPR-től. A **LOAFO** pedig egy teljes támadáscsaládot zár ki a fejlesztői hangolásból.
- **Mit érts:** A Davis & Goadrich (ICML 2006) szerinti különbség AP és trapezoid PR-AUC között, valamint a 3 eredménykategória szétválasztása (irodalom / szintetikus POC / tervezett CIC).
- **Mit ne állíts:** Ne keverj össze szintetikus POC számokat a CIC-IDS2017 teljesítménnyel.
- **Várható vizsgáztatói kérdés:** *Ha a tanítás nem lát támadást, minek a LOAFO?*
- **Helyes válasz:** Hogy kizárja a *researcher overfitting*-et: a kutató sem láthatja a visszatartott támadáscsaládot hiperparaméter- és architektúra-döntések közben.

### 11. dia — Rendszerarchitektúra (`0:45`)
- **Mit mondj:** Kövesd végig a diagramot: Streamlit UI → YAML/Seed → CIC Adapter → Preprocess → két párhuzamos PyTorch SSL-ág → közös `val_normal` $\gamma$ küszöb → kiértékelő → UI. Hangsúlyozd: nincs hálózati blokkolás (`ADR-001`).
- **Mit érts:** Hogyan izolálódnak a futási artefaktok (`NFR-02`) és hogyan biztosítja a közös preprocess a fair összevetést.
- **Mit ne állíts:** Ne állítsd, hogy valós idejű hálózati IPS-t vagy élő packet capture motort építünk.
- **Várható vizsgáztatói kérdés:** *Mi történik, ha az egyik modell futása hibával megáll?*
- **Helyes válasz:** A moduláris mentés miatt a korábbi és a másik modell artefaktjai érintetlenek maradnak (`NFR-02`), a hiba naplózott.

### 12. dia — Technológiai stack és elemzői MVP (`0:45`)
- **Mit mondj:** Python 3.11+, PyTorch mindkét modellhez, `pandas`+Parquet a gyors oszlopos kezeléshez, `scikit-learn` kizárólag skálázáshoz és metrikákhoz, `pytest`+`ruff` QA, valamint 4-nézetes passzív Streamlit MVP (CLI+export tartalékkal).
- **Mit érts:** Miért Parquet CSV helyett, miért Streamlit React helyett, és mit igazol a jelenlegi `poc/` (13/13 zöld `pytest` teszt szintetikus adaton).
- **Mit ne állíts:** Ne mondd, hogy a Streamlit UI már kész van, vagy hogy a `poc/` CIC-IDS2017 benchmark.
- **Várható vizsgáztatói kérdés:** *Van már valamilyen futtatható bizonyíték a repóban?*
- **Helyes válasz:** Igen, a `poc/ssl_smoke.py` egy minimális, szándékosan szintetikus PyTorch szerződés-ellenőrző füstteszt 13/13 zöld `pytest` teszttel és 0 `ruff` hibával, amely a szivárgásvédelmet, a $\gamma$ küszöböt és a két modell pontozását igazolja.

### 13. dia — Kockázatok, SSL-tartalék és 2. féléves ütemterv (`0:55`)
- **Mit mondj:** Három kockázatot kezelünk előre: (1) compute/RAM → subset + mini-batch, tartalék is kizárólag SSL (MCM/SCARF/SubTab + ADR), (2) napok közti `BENIGN` drift → M2 mérés, (3) címkezaj → Engelen-kiadás ajánlása. Az M1–M6 ütemterv kész (`WP-01..16`), GitHub Projects feladatszerkezettel előkészítve. Köszönd meg a figyelmet!
- **Mit érts:** Az M1–M6 sorrendjét, a függőségeket, és hogy az élő tábla létrehozása + Discussant 2 manuális feladat.
- **Mit ne állíts:** Ne ígérj előre elért CIC-metrikákat, és ne állítsd, hogy a GitHub Projects tábla már aktívan él.
- **Várható vizsgáztatói kérdés:** *Mi a B-terv, ha a NeuTraL AD túl lassú CPU-n a teljes CIC-en?*
- **Helyes válasz:** Először dokumentált subset és hiperparaméter-optimalizálás ($K$, látens dimenzió), végső esetben pedig SSL-tartalék (pl. MCM, SCARF vagy SubTab) új ADR-rel és témavezetői egyeztetéssel — klasszikus modellre sosem lépünk vissza.

---

## II. Presentation 1 (Revised SSL) — Rövid 5-szempontos áttekintés (`00-project/03-presentation-1-revised.md`, 8 dia, ~5 perc)

| Dia | Mit mondj | Mit érts | Mit ne állíts | Várható kérdés → Helyes válasz |
| --- | --- | --- | --- | --- |
| **1. Cím** | P1 átdolgozott SSL-változata (`2026-ST-02`) | Eredeti `03-presentation-1.md` érintetlenül megőrizve | Ne mondd, hogy felülírtad a régi P1-et | *Miért van két P1?* → Történeti megőrzés + SSL-frissítés. |
| **2. Probléma** | Normál forgalomból tanuló eltérésjelzés | Címke csak `test`-hez kell | Ne ígérj 100% zero-day védelmet | *Honnan tudjuk, hogy jó?* → Szeparált `test` + LOAFO. |
| **3. Szereplők** | Elemző, Kutató, Témavezető | Helyi, egyfelhasználós MVP | Ne ígérj RBAC-ot / céges integrációt | *Kell login?* → Nem, helyi kutatói MVP. |
| **4. Hatókör** | Benne: CIC + 2 SSL + $\gamma$ + UI; kívül: támadás/blokkolás | Passzív határ (`ADR-001`) | Soha ne ígérj tűzfalblokkolást | *Miért nincs blokkolás?* → Brief határa (`UC-06`). |
| **5. Siker** | 5 objektív 2. féléves kritérium | AP, AUROC, TPR@FPR, LOAFO | Ne mondj kitalált százalékot | *Miért nem accuracy?* → Ritka támadások torzítása. |
| **6. 2 SSL** | Masked DAE vs NeuTraL AD funkcionális szinten | Két eltérő SSL-elv, nincs IF | Ne tarts matek-előadást P1-en | *Miért nincs IF?* → Tiszta SSL-kontraszt (`ADR-003`). |
| **7. Adatút** | CIC → tisztítás → normal-only → $\gamma$ → lista | CIC jóváhagyott, Engelen ajánlott | Ne mondd, hogy Engelen külön előjóváhagyott | *Hogyan lesz küszöb?* → `val_normal` $\gamma = Q_{1-\alpha}$. |
| **8. Roadmap** | P1 kész, ADR-ek kész, P2 (12.02.), 2. félév | GitHub Projects javasolt, még nincs élő tábla | Ne találj ki nem létező board URL-t | *Trello vagy GitHub Projects?* → GitHub Projects javasolt, oktatói egyeztetés hátravan. |
