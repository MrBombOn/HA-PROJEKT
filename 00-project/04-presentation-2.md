---
title: "Presentation 2 — Kezdeti technikai javaslat (2026-ST-02)"
text-scale: 74%
h1-scale: 94%
h2-scale: 88%
h3-scale: 86%
table-scale: 64%
quote-scale: 82%
math-scale: 82%
---

<!-- @slide Cím -->
<!-- @slide-theme slate cyan zinc -->
<!-- @set-align center -->
<!-- @set-width 90% -->

<!-- @space -->

<!-- @scale 120% -->
# Kezdeti technikai javaslat — Kizárólagos SSL-architektúra

<!-- @gap 2 -->

**2026-ST-02** · *Hálózati anomáliák felismerése önfelügyelt gépi tanulással*  
Horváth Ádám (DJLZI4) · Témavezető: Tamás STORCZ (brief szerint)  
2026-12-02 · Presentation 2

<!-- @gap 1 -->

Masked Denoising Autoencoder · NeuTraL AD · CIC-IDS2017 · PyTorch + Streamlit MVP

<!-- @space -->

<!-- @note -->
> **FŐ MONDAT:** Presentation 2: két tiszta önfelügyelt (SSL) architektúra összehasonlítása jóváhagyott CIC-IDS2017 adaton.
> **MONDD EL:** Köszönj, mutatkozz be röviden, és mondd el: a P1 óta a módszertant kizárólagos SSL-re tisztítottuk, a CIC-IDS2017 pedig jóváhagyásra került.
> **FOGALMAK:** *SSL (Self-Supervised Learning)* = címke nélküli adatból önmaga képez felügyelt jellegű előfeladatot (pretext task).
> **FIGYELJ:** Ne olvass fel a diáról; nézz a hallgatóságra!
> **ÁTVEZETÉS:** „Kezdjük azzal, mi változott pontosan az 1. prezentáció óta.”
> **VÁRHATÓ KÉRDÉS:** *Ez már kész, CIC-IDS2017-en lemért rendszer?* — Nem, ez az 1. féléves kezdeti technikai javaslat és reprodukálható terv; a teljes CIC-IDS2017 kísérlet és Streamlit MVP a 2. félév szállítmánya.

---

<!-- @slide Változások P1 óta -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AAA/BCD/BCD/BCD collapse -->
<!-- @set-align left -->

## Mérföldkövek és módszertani fordulat a P1 óta

***

<!-- @bg emerald-950/30 -->
<!-- @set-align left -->

### Jóváhagyott alapok

- Téma (**2026-ST-02**) jóváhagyva
- **CIC-IDS2017** jóváhagyva (`ADR-002`)
- P1 bemutatva (`10-21`), megőrizve

***

<!-- @bg cyan-950/30 -->
<!-- @set-align left -->

### Kizárólagos SSL

- **Nincs** IF / OCSVM / LOF / PCA
- Két eltérő **SSL-modell** (`ADR-003`)
- Nincs előre kihirdetett győztes

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

### Dokumentált rigor

- `02-specification.md` és `ADR-001..005`
- `03-presentation-1-revised.md` kész
- **GitHub Projects** javasolt *(tábla még nincs)*

<!-- @note -->
> **FŐ MONDAT:** A legfontosabb változás P1 óta: az Isolation Forestet kivezettük, és két tiszta SSL-módszerre álltunk át.
> **MONDD EL:** Miért jó ez? Mert így nem keverünk össze egy fa-alapú klasszikus modellt egy neurális hálóval; mindkét jelölt valódi önfelügyelt reprezentációt tanul azonos PyTorch pipeline-on. A GitHub Projects feladatszerkezet kész, de élő tábla még nincs — a Trello kiváltását egyeztetni kell.
> **FOGALMAK:** *ADR* = Architecture Decision Record; *Isolation Forest* = klasszikus fa-alapú outlier detektor (nálunk kizárva).
> **FIGYELJ:** Az eredeti `03-presentation-1.md` megmaradt történeti fájlként. Ne állítsd, hogy a GitHub Projects tábla már él.
> **ÁTVEZETÉS:** „Nézzük meg a tudományos indoklást: miért pont a kizárólagos önfelügyelt tanulást választjuk táblázatos hálózati flow-kra?”
> **VÁRHATÓ KÉRDÉS:** *Miért nem tartottátok meg az Isolation Forestet kontrollként?* — A témavezetői és projektirány-döntés alapján kizárólagos SSL-összehasonlítást végzünk; a két eltérő SSL-paradigma önmagában tiszta, fair kísérleti kontrasztot ad (`ADR-003`).

---

<!-- @slide Miért SSL -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BC/BC/BC collapse -->
<!-- @set-align left -->

## Miért kizárólagos önfelügyelt tanulás?

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

### A táblázatos SSL kihívása

- A flow-rekordok **heterogén oszlopok** (nincs képi/szöveges sorrend)
- *Wang et al. (2024, preprint)*: 3 ág — **prediktív**, **kontrasztív**, **hibrid**
- A pretext feladat a **normál forgalom** belső szerkezetét tanulja meg

***

<!-- @bg cyan-950/30 -->
<!-- @set-align left -->

### Klasszikus modellek kizárása

- Nincs tanult nemlineáris reprezentáció (IF) vagy dimenzióérzékeny (OCSVM)
- Fókusz: **két eltérő SSL-irány** fair összevetése
- Közös PyTorch pipeline és szigorú `BENIGN`-only edzés

<!-- @note -->
> **FŐ MONDAT:** Flow-táblánál nincs képi/szöveges szomszédság, ezért jól megtervezett táblázatos SSL pretext task kell.
> **MONDD EL:** Wang et al. (2024) felmérése (arXiv preprint, peer-reviewed főművekkel alátámasztva) alapján a prediktív és kontrasztív irányokat választottuk szét, hogy valóban eltérő indukciós torzítást hasonlítsunk össze.
> **FOGALMAK:** *Indukciós torzítás* = milyen szerkezeti feltételezéssel tanul a modell (rekonstrukció vs transzformációs invariancia).
> **FIGYELJ:** Ne állítsd, hogy a mély SSL automatikusan minden feladaton veri a klasszikus módszereket — nálunk a módszertani fókusz a tiszta SSL-összehasonlítás.
> **ÁTVEZETÉS:** „Tekintsük át a konkrét, ellenőrzött 2020–2025-ös szakirodalmi térképet, amiből a két modellt kiválasztottuk.”
> **VÁRHATÓ KÉRDÉS:** *A Wang et al. (2024) cikk lektorált publikáció?* — Nem, arXiv preprint (`arXiv:2402.01204`); a taxonómiánkat peer-reviewed főművek (ICML, NeurIPS, ICLR, IEEE TKDE) egészítik ki, ahogy a `docs/references.md` is elkülöníti.

---

<!-- @slide Szakirodalmi térkép -->
<!-- @slide-theme slate cyan zinc -->
<!-- @set-align left -->
<!-- @set-width 98% -->

## Ellenőrzött szakirodalmi háttér (2020–2025)

| SSL család | Lektorált munkák | Alapötlet | Szerep |
| --- | --- | --- | --- |
| **Prediktív / maszkolt** | Vincent et al. (2008); **VIME** (2020); **MCM** (ICLR 2024); **MS-IDS** (2025) | Maszkolt / zajos bemenet visszaállítása | **Modell A (Masked DAE)**; MCM opció |
| **Transzformációs kontrasztív** | **NeuTraL AD** (ICML 2021); **DRL** (ICLR 2025) | Tanult transzformációk + DCL | **Modell B (NeuTraL AD)** |
| **Példány-kontrasztív / hibrid** | **SCARF** (ICLR 2022); **SubTab** (NeurIPS 2021); **CLAN** (2025) | Marginális csere vagy részhalmazok | Dokumentált **SSL-tartalék** |
| **Transformer / Gráf SSL** | **NPT-AD** (ICML 2024); **GraphIDS** (NeurIPS 2025) | Cross-sample figyelem / flow-gráf | Hatókörön kívül (skálázás / gráf) |

<!-- @callout tip -->
> **Módszertani szabály:** Tartalékcsere esetén is kizárólag SSL-modell jöhet szóba (`ADR-003`).

<!-- @note -->
> **FŐ MONDAT:** 2020–2025-ös lektorált SSL-családokból választottuk a két legalkalmasabb, CPU-n is megbízható táblázatos anomáliadetektort.
> **MONDD EL:** Megvizsgáltuk a legújabb 2024–2025-ös módszereket is (MCM ICLR 2024, NPT-AD ICML 2024, MS-IDS 2025, GraphIDS NeurIPS 2025). Az NPT-AD túl nagy számítási igényű, a GraphIDS gráf-topológiát feltételez; a Masked DAE + NeuTraL AD pár tiszta, jól reprodukálható, az MCM pedig dokumentált 2. félévi ablációs bővítés marad.
> **FOGALMAK:** *MCM* = Masked Cell Modeling (ICLR 2024); *NPT-AD* = Non-Parametric Transformer AD (ICML 2024).
> **FIGYELJ:** Minden idézett szerző, helyszín és évszám ellenőrzött a `docs/references.md`-ben.
> **ÁTVEZETÉS:** „Lépjünk be először az A modell, a Masked Denoising Autoencoder működésébe.”
> **VÁRHATÓ KÉRDÉS:** *Miért nem a 2024-es MCM-et vagy NPT-AD-t választottátok a Masked DAE helyett?* — A Masked DAE közvetlenül adja a determinisztikus top-5 reziduumot (`FR-19`) egyszerű architektúrával, az NPT-AD inferencia-költsége túl magas CIC-IDS2017-re, az MCM pedig tanult maszkolási ablációs kiegészítésként nyitva marad a 2. félévre.

---

<!-- @slide Modell A Masked DAE -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BC/BC/BC collapse -->
<!-- @set-align left -->

## Modell A · Masked Denoising Autoencoder

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

### Pretext feladat (`train_normal`)

1. Maszk $m_j \sim \text{Bernoulli}(p)$, zaj $\epsilon \sim \mathcal{N}(0, \sigma^2 I)$
2. Korrumpálás: $\tilde{x} = (1 - m) \odot x + \epsilon$
3. Rekonstrukció: $\hat{x} = D(E(\tilde{x}))$

$$
\mathcal{L}_{\text{DAE}}(x) = \frac{1}{d} \sum_{j=1}^{d} (x_j - \hat{x}_j)^2
$$

***

<!-- @bg cyan-950/30 -->
<!-- @set-align left -->

### Pontozás és elemzői erősség

- **Teszt (tiszta $x$, maszk nélkül):** $S_{\text{DAE}}(x) = \frac{1}{d}\sum_{j=1}^{d}(x_j - \hat{x}_j)^2$
- **Magyarázhatóság (`FR-19`):** reziduum $r_j(x) = (x_j - \hat{x}_j)^2$ → **top-5 feature**
- **Kockázat:** túl bő bottleneck az anomáliát is rekonstruálhatja

<!-- @note -->
> **FŐ MONDAT:** A Masked DAE maszkolt és zajos bemenetből tanulja meg a normál jellemzők közti összefüggéseket, tesztidőben pedig determinisztikus, maszk nélküli MSE-t ad.
> **MONDD EL:** Fontos a képletben a $(1-m)\odot x$: ahol $m_j=1$, ott maszkolunk (lenullázunk a normalizált térben), így a háló a többi oszlopból következteti ki a hiányzó értéket. Tesztidőben nincs véletlen maszk és zaj, ezért a pontszám 100%-ban determinisztikus.
> **FOGALMAK:** *$\odot$* = elemenkénti (Hadamard) szorzat. *Reziduum $r_j(x)$* = egyetlen oszlop négyzetes rekonstrukciós hibája.
> **FIGYELJ:** A maszkolási arányt ($p$) és a zajszórást ($\sigma$) kizárólag `val_normal`-on ellenőrizzük.
> **ÁTVEZETÉS:** „Ezzel szemben a B modellünk egy teljesen más — kontrasztív transzformációs — SSL-elvvel dolgozik.”
> **VÁRHATÓ KÉRDÉS:** *Tesztidőben is maszkoljátok a bemenetet a Masked DAE-nál?* — Nem; a maszkolás és zaj tanítási pretext feladat. Tesztidőben a tiszta normalizált bemeneten mérjük a determinisztikus $S_{\text{DAE}}(x)$ hibát, hogy a pontszám ne függjön véletlen seedtől.

---

<!-- @slide Modell B NeuTraL AD -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AAAAA/BBBCC/BBBCC/BBBCC collapse -->
<!-- @set-align left -->

## Modell B · NeuTraL AD (Qiu et al., ICML 2021)

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

### Tanult transzformációk + DCL

- $K \ge 2$ tanult transzformáció: $x_k = T_k(x)$, enkóder $f_\phi$
- Hasonlóság ($\tau > 0$): $h(a, b) = \exp(\mathrm{sim}(f_\phi(a), f_\phi(b)) / \tau)$

<!-- @scale 88% -->
$$
S_{\text{NeuTraL}}(x) = -\sum_{k=1}^{K} \log \frac{h(x_k, x)}{h(x_k, x) + \sum_{l \neq k} h(x_k, x_l)}
$$

***

<!-- @bg cyan-950/30 -->
<!-- @set-align left -->

### Miért erős SSL-pár?

- **Nincs kézi augmentáció:** tanult flow-transzformációk
- **Közvetlen pontszám:** maga $S_{\text{NeuTraL}}(x)$ a score
- **Determinisztikus scoring:** nincs negatív minibatch igény

<!-- @note -->
> **FŐ MONDAT:** A NeuTraL AD tanult transzformációkkal és determinisztikus kontrasztív veszteséggel közvetlenül ad pontszámot, külön scoring-fej nélkül.
> **MONDD EL:** Ha kérdik, miben más a SCARF-tól vagy SimCLR-től: nem igényel negatív mintákat másik sorokból a tesztidőben, hanem ugyanannak a sornak a $K$ tanult transzformált nézetét veti össze az eredetivel és egymással! Figyelj a jelölésre: itt $\tau$ a hőmérséklet, a döntési küszöbünk pedig $\gamma$.
> **FOGALMAK:** *DCL* = Deterministic Contrastive Loss. *$\tau$* = hőmérséklet-paraméter a koszinusz-hasonlóság élességéhez.
> **FIGYELJ:** Szabályosan mondd ki: a magasabb $S_{\text{NeuTraL}}(x)$ azt jelenti, hogy a minta sérti a normál forgalmon tanult invarianciát.
> **ÁTVEZETÉS:** „Tegyük egymás mellé a két SSL-modellt egy áttekintő tervezési mátrixban.”
> **VÁRHATÓ KÉRDÉS:** *Mi akadályozza meg, hogy a $T_k$ transzformációk mind az identitásra essenek össze?* — A DCL nevezőjében szereplő $\sum_{l \neq k} h(x_k, x_l)$ tag bünteti, ha a különböző transzformált nézetek túl közel kerülnek egymáshoz a látens térben.

---

<!-- @slide Modell összehasonlítás -->
<!-- @slide-theme slate cyan zinc -->
<!-- @set-align left -->
<!-- @set-width 98% -->

## A két SSL-módszer összehasonlítása (tervezési mátrix)

| Szempont | Modell A · Masked DAE | Modell B · NeuTraL AD |
| --- | --- | --- |
| **SSL paradigma** | Prediktív / maszkolt rekonstrukció | Tanult transzformációs kontrasztív |
| **Indukciós torzítás** | Input-térbeli feature-korreláció | Látens szemantikai invariancia |
| **Anomáliapontszám** | $S_{\text{DAE}}(x)$ (tiszta MSE) | $S_{\text{NeuTraL}}(x)$ (DCL-érték) |
| **Magyarázat (`FR-19`)** | Közvetlen (top-5 reziduum $r_j$) | Globális; külön érzékenység-analízis |
| **Hiperparaméterek** | Maszk $p$, zaj $\sigma$, bottleneck | Transzformációk $K$, hőmérséklet $\tau$ |
| **Elméleti kockázat** | Skálaérzékenység, bő bottleneck | Transzformáció-összeomlás |

<!-- @callout warning -->
> **Nincs előre kihirdetett győztes:** A rangsort a 2. féléves CIC-IDS2017 kísérletek döntik el.

<!-- @note -->
> **FŐ MONDAT:** Két valóban eltérő elméleti alapú SSL-módszert hasonlítunk össze, előítélet nélkül.
> **MONDD EL:** Pontosan azért érdekes a kísérlet, mert más típusú támadásoknál (pl. volumetrikus DoS vs ritka Web/BruteForce) várhatóan eltérően viselkedik az input-rekonstrukció és a kontrasztív transzformáció.
> **FOGALMAK:** *Point anomaly* = egyedi kiugró pont; *Volumetric shift* = mennyiségi eltolódás (pl. csomagszám).
> **FIGYELJ:** Ne jelentsd ki, hogy a NeuTraL AD „biztosan jobb”.
> **ÁTVEZETÉS:** „Mindkét modell csak annyira megbízható, amennyire tiszta az adathalmaz — nézzük a CIC-IDS2017 ismert hibáit.”
> **VÁRHATÓ KÉRDÉS:** *Hogyan biztosítjátok a fair összehasonlítást?* — Mindkét modell azonos `train_normal` / `val_normal` / `test` felosztáson, azonos skálázóval, azonos több-seedes protokollal és azonos `val_normal` $\gamma$ küszöbszabállyal fut (`BR-09`).

---

<!-- @slide CIC-IDS2017 és hibák -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BC/BC/BC collapse -->
<!-- @set-align left -->

## Adatreprezentáció · CIC-IDS2017 és ismert hibái

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

### Jóváhagyott benchmark (`ADR-002`)

- **Sharafaldin et al. (2018):** 5 nap (~2,83M flow), 80+ oszlop
- Hétfő (`Monday`): tisztán `BENIGN`
- Kedd–péntek: `BENIGN` + 14 támadási osztály (DoS, PortScan, Brute Force, Web, Botnet)

***

<!-- @bg amber-950/30 -->
<!-- @set-align left -->

### Irodalmi hibák és válaszunk

- **Engelen (2021) / Liu (2022):** >25% TCP appendix töredék, `FIN`/`RST` és időablak-zaj
- **Állapot:** CIC-IDS2017 jóváhagyott; **Engelen-kiadás ajánlott** *(nem külön előjóváhagyott)*
- `Flow ID`, IP, `Timestamp`, címke tiltva; `Inf` → `NaN`

<!-- @note -->
> **FŐ MONDAT:** A CIC-IDS2017 jóváhagyott, az Engelen et al. (2021/2022) javított kiadás szakmailag ajánlott; a feltárt hibákat tudatosan kezeljük.
> **MONDD EL:** Ez az egyik legerősebb szakmai pont a védésen: ismerjük a CICFlowMeter TCP FIN appendix hibáját (>25% töredék az eredeti adathalmazban), ezért dokumentáljuk a verziót, egyeztetjük a témavezetővel az Engelen-kiadás használatát, és szivárgó IP/Timestamp mezőket sosem adunk a modellnek!
> **FOGALMAK:** *TCP appendix* = idő előtti FIN-zárás miatt keletkező tartalmatlan 2-csomagos töredék flow.
> **FIGYELJ:** A >25% szám az Engelen et al. (2021) cikkből idézett irodalmi tény, nem saját mérés. Ne állítsd, hogy az Engelen-kiadás külön előjóváhagyást kapott.
> **ÁTVEZETÉS:** „Lássuk, hogyan épül fel a szivárgásmentes felosztás és a validációs $\gamma$ küszöbkalibrálás.”
> **VÁRHATÓ KÉRDÉS:** *Miért használjátok mégis a CIC-IDS2017-et, ha hibás?* — Egyrészt témavezető által jóváhagyott primer benchmark (`ADR-002`), másrészt a javított Engelen-kiadás javaslata és a kötelező minőségjelentés épp a hibák kiküszöbölését biztosítja, miközben az irodalommal összevethető marad.

---

<!-- @slide Split és küszöb -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AAAAA/BBBCC/BBBCC/BBBCC collapse -->
<!-- @set-align left -->

## Szivárgásmentes split és validációs $\gamma$ küszöb (`ADR-004`)

***

<!-- @contain -->
<!-- @set-align center -->

```mermaid
flowchart LR
  M[Hétfő BENIGN] --> TR[train_normal: 0 támadás]
  M --> VN[val_normal: BENIGN]
  TR -->|fit scaler| VN
  TR -->|fit scaler| TE[test: Kedd–Péntek]
  TF[Kedd–Péntek] --> TE
  TF --> LO[LOAFO holdout]
```

***

<!-- @bg slate-900/20 -->
<!-- @set-align left -->

- **Hard guard (`FR-07`):** `assert n_attack == 0` (`train_normal` és `val_normal`)
- **Scaler (`FR-08`):** `fit` csak `train_normal`-on (`RobustScaler` / `log1p + StandardScaler`)
- **Küszöb (`ADR-004`):** $\gamma = Q_{1-\alpha}(S(\text{val\_normal}))$, riasztás: $S(x) \ge \gamma$ ($\alpha = 1\%$) — **zéró `test`-hangolás**

<!-- @note -->
> **FŐ MONDAT:** Szigorú idő-/nap-tudatos split, skálázó fit csak `train_normal`-on, $\gamma$ küszöb csak `val_normal`-ról.
> **MONDD EL:** Kiemelendő kockázat: a hétfői és a kedd–pénteki `BENIGN` forgalom között is lehet eloszláseltolódás (*distribution shift*), ezért a megfigyelt teszt FPR eltérhet a validációs $\alpha$ céltól — ezt a 2. félév M2 fázisában mérjük! Figyelj a jelölésre: $\gamma$ a küszöb, $\tau$ a NeuTraL AD hőmérséklete.
> **FOGALMAK:** *Threshold leakage* = amikor a teszt eloszlásához igazítjuk a riasztási határt. *$\gamma$* = validációs döntési küszöb.
> **FIGYELJ:** Véletlen sor-split csak végső tartalék figyelmeztetéssel.
> **ÁTVEZETÉS:** „Ha már rögzítettük a $\gamma$ küszöböt, milyen metrikákkal mérjük a két modell teljesítményét?”
> **VÁRHATÓ KÉRDÉS:** *Miért nem a `train_normal`-on számoljátok a $\gamma$ küszöböt?* — A tanítóhalmazon a modell túlilleszkedése miatt alacsonyabbak lehetnek a pontszámok, így a küszöb túl alacsony lenne és sok téves riasztást okozna; ezért kell független `val_normal`.

---

<!-- @slide Metrikák és LOAFO -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BC/BC/BC collapse -->
<!-- @set-align left -->

## Kiértékelési protokoll · Kiegyensúlyozatlan adaton

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

### Miért nem Accuracy? (`ADR-004`)

- Ritka támadás (<1%): dummy modell is 99% accuracy
- **Rangsor:** **Average Precision (AP)** *(fő)*, külön **trapezoid PR-AUC**, **AUROC**
- **Küszöb:** cél-FPR ($\alpha$) vs **teszt FPR**; $\text{TPR}(\gamma)$ vs **ROC TPR@FPR**

***

<!-- @bg cyan-950/30 -->
<!-- @set-align left -->

### Általánosítás és őszinteség

- **LOAFO (`FR-15`):** 1 támadáscsalád teljesen kimarad a hangolásból
- **Több seed** (`42, 43, 44`): átlag ± szórás, idő, RAM
- **3 külön kategória:** szakirodalom · szintetikus POC · tervezett CIC

<!-- @note -->
> **FŐ MONDAT:** Average Precision (AP), külön trapezoid PR-AUC, megfigyelt teszt FPR, TPR@FPR és LOAFO — az accuracy tiltólistás.
> **MONDD EL:** Két fontos szakmai finomság: (1) az Average Precision és a trapezoid PR-AUC nem azonos képletű (Davis & Goadrich, ICML 2006), ezért külön riportáljuk; (2) a validációs $\alpha$ cél-FPR és a teszten ténylegesen mért FPR drift miatt eltérhet, ezért mindkettőt kiírjuk.
> **FOGALMAK:** *AP* = `average_precision_score` (lépcsős, nem interpolált PR összefoglaló). *LOAFO* = Leave-One-Attack-Family-Out.
> **FIGYELJ:** Nincsenek még mért CIC-eredmények! A szintetikus POC számait sosem keverjük össze a CIC-benchmarkkal.
> **ÁTVEZETÉS:** „Nézzük meg, hogyan áll össze mindez egy végponttól végpontig futtatható rendszerarchitektúrává.”
> **VÁRHATÓ KÉRDÉS:** *Miért különböztetitek meg a validációs küszöbnél mért TPR-t a ROC-alapú TPR@FPR-től?* — A validációs $\gamma$ küszöb a valós üzemeltetési döntést méri (ahol a teszt FPR elcsúszhat), míg a ROC-görbéről olvasott TPR@FPR az ideális, eloszláseltolódástól független rangsorolási képességet mutatja.

---

<!-- @slide Architektúra -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BB/BB/BB collapse -->
<!-- @set-align left -->

## Rendszerarchitektúra (2. féléves PyTorch + Streamlit pipeline)

***

<!-- @contain -->
<!-- @set-align center -->

```mermaid
flowchart LR
  U[Elemző / Kutató] --> UI[Streamlit MVP UI]
  UI --> CFG[YAML Config + Seed]
  CFG --> ADP[CIC-IDS2017 Adapter]
  ADP --> PRE[Szivárgásmentes Preprocess]
  PRE --> TR[train_normal / val_normal / test]
  TR --> DAE[Masked DAE PyTorch]
  TR --> NEU[NeuTraL AD PyTorch]
  DAE --> CAL[val_normal gamma Küszöb]
  NEU --> CAL
  CAL --> EVAL[AP / Trap PR-AUC / AUROC / LOAFO]
  EVAL --> UI
```

<!-- @note -->
> **FŐ MONDAT:** Mindkét SSL-modell azonos előfeldolgozáson, seeden és validációs $\gamma$ kalibráláson osztozik.
> **MONDD EL:** Kövesd végig a diagramot balról jobbra: bemenet → adatadapter → szivárgásmentes preprocess → két párhuzamos PyTorch SSL-ág → közös `val_normal` $\gamma$ küszöb → kiértékelő → Streamlit UI.
> **FOGALMAK:** *Adapter* = adathalmaz-specifikus beolvasó modul, amely egységes belső formátumra hoz.
> **FIGYELJ:** Nincs tűzfalszabály-kimenet a diagram végén.
> **ÁTVEZETÉS:** „Milyen konkrét szoftver-stackkel és 4-lépéses UI-val valósítjuk meg ezt a csővezetéket?”
> **VÁRHATÓ KÉRDÉS:** *Mi történik, ha az egyik modell futása közben memóriahiba lép fel?* — A két ág elszigetelt artefaktba ment (`NFR-02`), így a sikeresen lefutott modell és a korábbi checkpointok sértetlenek maradnak.

---

<!-- @slide Stack és UI -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BC/BC/BC collapse -->
<!-- @set-align left -->

## Technológiai stack és elemzői MVP (`ADR-005`)

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

### Szoftver-stack

- **Python 3.11+** + **PyTorch** (mindkét SSL-modell)
- `pandas` + `pyarrow` (**Parquet** tárolás)
- `scikit-learn`: **csak** skálázó + metrikák (`IF`/`PCA` tiltva)
- `pytest` + `ruff` + YAML config (seed)

***

<!-- @bg cyan-950/30 -->
<!-- @set-align left -->

### Streamlit MVP UI (4 lépés)

1. **Dataset:** CIC verzió + minőségjelentés
2. **Preprocess:** split, 0 támadás ellenőrzés
3. **Run / Compare:** Masked DAE vs NeuTraL AD
4. **Alerts:** szűrhető lista + top-5 reziduum

<!-- @note -->
> **FŐ MONDAT:** Egységes PyTorch mag + Parquet adatréteg + 4-képernyős passzív Streamlit MVP.
> **MONDD EL:** Ha kérdezik, miért nem FastAPI + React: egyfelhasználós kutatási MVP-hez a Streamlit minimális UI-költséggel ad bemutatható felületet; a CLI+CSV export tartalék marad, ha a UI az ML-mérések rovására menne.
> **FOGALMAK:** *Parquet* = oszlopos bináris formátum, sokkal gyorsabb a CSV-nél nagy flow-tábláknál.
> **FIGYELJ:** `scikit-learn` csak segédeszköz, nem detektor!
> **ÁTVEZETÉS:** „Zárásként nézzük a fő kockázatokat, az SSL-tartaléktervet és a 2. féléves ütemtervet.”
> **VÁRHATÓ KÉRDÉS:** *Van-e már futtatható kódotok?* — Igen, egy minimális szintetikus füstteszt POC (`poc/ssl_smoke.py`) 13/13 zöld `pytest` szerződésteszttel és 0 `ruff` hibával, amely a szivárgásellenes szabályokat, a validációs $\gamma$ küszöböt és a két PyTorch modellt ellenőrzi — hangsúlyozva, hogy ez nem CIC-benchmark.

---

<!-- @slide Kockázatok és ütemterv -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BC/BC/BC collapse -->
<!-- @set-align left -->

## Kockázatok, SSL-tartalék és 2. féléves ütemterv

***

<!-- @bg amber-950/30 -->
<!-- @set-align left -->

### Fő kockázatok és kezelésük

- **Compute / RAM:** subset + mini-batch; tartalék is **csak SSL** (MCM / SCARF / SubTab + ADR)
- **Napok közti drift (`Mon` vs `Tue–Fri`):** M2 eloszlásmérés
- **Címkezaj:** Engelen-kiadás ajánlása + verzió-napló

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

### 2. féléves mérföldkövek (M1–M6)

- **M1–M2:** CIC-adapter, minőségjelentés, split
- **M3–M4:** Masked DAE + NeuTraL AD, $\gamma$ küszöb, LOAFO
- **M5–M6:** Streamlit MVP, CI, jelentés *(GitHub Projects javasolt; tábla még nincs)*

<!-- @note -->
> **FŐ MONDAT:** Konkrét M1–M6 terv, dokumentált SSL-only tartalékstratégiával a 2. félévre.
> **MONDD EL:** Zárd magabiztosan: a funkcionális specifikáció, az 5 ADR, a két SSL-architektúra és a szivárgásmentes kiértékelési protokoll készen áll a 2. féléves implementációra. A `WP-01..WP-16` munkacsomagok előkészítve állnak; az élő projektkövető tábla létrehozása és a Discussant 2 manuális követése a következő adminisztratív lépés. Köszönd meg a figyelmet!
> **FOGALMAK:** *GitHub Projects* = javasolt feladatkövető tábla (`M1`–`M6` munkacsomagokkal; Trello kiváltása egyeztetésre vár).
> **FIGYELJ:** Ne ígérj előre mért CIC-számokat a védésen, és ne mondd, hogy a GitHub Projects tábla már létezik.
> **ÁTVEZETÉS:** „Köszönöm a figyelmet! Örömmel válaszolok a kérdésekre — akár az SSL-modellek matematikájáról, akár a CIC-IDS2017 protokollról.”
> **VÁRHATÓ KÉRDÉS:** *Mi történik, ha az M3-ban túl lassúnak bizonyul a NeuTraL AD?* — Először hiperparaméter-/subset-optimalizálás (kisebb $K$ vagy rejtett dimenzió), végső esetben pedig dokumentált SSL-tartalék (MCM, SCARF vagy SubTab) külön ADR-rel és témavezetői jóváhagyással; klasszikus modellre sosem lépünk vissza.
