---
title: "Presentation 2 — Kezdeti technikai javaslat (2026-ST-02)"
text-scale: 78%
h1-scale: 88%
h2-scale: 82%
h3-scale: 82%
table-scale: 70%
code-scale: 74%
quote-scale: 80%
math-scale: 84%
---

<!-- @slide 01 Címdia -->
<!-- @slide-theme slate cyan zinc -->
<!-- @set-align center -->
<!-- @set-width 88% -->

<!-- @space -->

# Hálózati anomáliák felismerése önfelügyelt gépi tanulással

<!-- @gap 2 -->

**Kezdeti technikai javaslat — Presentation 2**

<!-- @gap 1 -->

Horváth Ádám (`DJLZI4`) · Projekt: **2026-ST-02**  
Témavezető: Tamás STORCZ *(brief szerint)* · **2026-12-02**

<!-- @space -->

<!-- @note -->
> **FŐ MONDAT:** 2026-ST-02 kezdeti technikai javaslat: két kizárólagos önfelügyelt modell összehasonlítása CIC-IDS2017 adaton.
> **MONDD EL:** Köszönj röviden, mondd el a projekt címét és hogy ma a 2. féléves megvalósítás technikai tervét mutatod be. Nézz a hallgatóságra, ne olvass fel!
> **FOGALMAK:** *Önfelügyelt tanulás (SSL)* = címke nélküli adatból önmaga generál tanulófeladatot.
> **FIGYELJ:** Ne állítsd, hogy már kész vagy lemért a 2. féléves alkalmazás.
> **ÁTVEZETÉS:** „Kezdjük azzal, mi változott pontosan az 1. prezentáció óta.”
> **VÁRHATÓ KÉRDÉS:** *Ez már egy lefutott, mért rendszer?* — Nem, ez az 1. féléves kezdeti technikai javaslat; a teljes CIC-IDS2017 kísérlet és a felhasználói felület a 2. félév feladata.

---

<!-- @slide 02 Változások P1 óta -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BC/BC/BC collapse -->
<!-- @set-align left -->

## Változások az 1. prezentáció óta

***

<!-- @bg emerald-950/30 -->
<!-- @set-align left -->

### Megerősített irány és döntések

- Téma (**2026-ST-02**) és passzív hatókör jóváhagyva
- **CIC-IDS2017** jóváhagyva primer benchmarkként (`ADR-002`)
- **Isolation Forest kivezetve** → kizárólagos **SSL** irány (`ADR-003`)
- Eredeti `03-presentation-1.md` történetileg megőrizve

***

<!-- @bg cyan-950/30 -->
<!-- @set-align left -->

### Saját technikai javaslataink

- Modellpár: **Masked DAE** + **NeuTraL AD** (nincs előre győztes)
- Engelen et al. (2021/2022) javított CIC-kiadás javaslata
- Frissített `02-specification.md` és `ADR-001`–`005`
- **GitHub Projects** javasolt *(Trello-csere egyeztetésre vár)*

<!-- @note -->
> **FŐ MONDAT:** P1 óta kivezettük az Isolation Forestet, rögzítettük a CIC-IDS2017-et és tiszta SSL-specifikációra álltunk át.
> **MONDD EL:** Tudatosan válaszd szét a két oldalt: bal oldalon a rögzített/jóváhagyott alapok vannak, jobb oldalon a saját technikai javaslataink (pl. a két konkrét SSL modell és az Engelen-kiadás ajánlása).
> **FOGALMAK:** *ADR* = Architecture Decision Record (indokolt döntési napló). *Isolation Forest* = klasszikus fa-alapú detektor, nem SSL.
> **FIGYELJ:** Ne keverd össze: a CIC-IDS2017 jóváhagyott, az Engelen-kiadás javasolt; élő GitHub Projects tábla még nincs.
> **ÁTVEZETÉS:** „Nézzük meg, mit mond pontosan a frissített specifikáció.”
> **VÁRHATÓ KÉRDÉS:** *Miért nem tartottátok meg az Isolation Forestet kontrollként?* — A végleges projektirány kizárólagos SSL-összehasonlítást tűz ki, így két eltérő SSL-paradigmát vetünk össze azonos PyTorch alapon (`ADR-003`).

---

<!-- @slide 03 Aktualizált specifikáció -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BC/BC/BC collapse -->
<!-- @set-align left -->

## Aktualizált specifikáció (`02-specification.md`)

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

### Mit csinál az alkalmazás?

- **Bemenet:** hálózati flow-tábla (CIC-IDS2017 CSV / Parquet)
- **Feldolgozás:** tisztítás, normal-only split, 2 SSL modell futtatása
- **Kimenet:** soronkénti anomáliapontszám, szűrhető riasztási lista
- **Magyarázat:** top-5 leginkább eltérő jellemző (Masked DAE)

***

<!-- @bg rose-950/25 -->
<!-- @set-align left -->

### Hatókör-korlátok (`ADR-001`, `FR-18`)

- **Passzív elemzés:** csak riasztás és összehasonlítás
- **Tilos:** támadásvégrehajtás, forgalomgenerálás
- **Tilos:** automatikus tűzfal-blokkolás (IPS)
- **Tilos:** klasszikus detektorok (IF, OCSVM, LOF, PCA)

<!-- @note -->
> **FŐ MONDAT:** Az alkalmazás hálózati flow-kból számol SSL anomáliapontszámot és riasztási listát, szigorúan passzív hatókörben.
> **MONDD EL:** Foglald össze négy szóban: flow be → tisztítás és SSL → pontszám és lista ki. Hangsúlyozd, hogy semmilyen hálózati beavatkozás vagy blokkolás nincs a rendszerben.
> **FOGALMAK:** *Flow-tábla* = egy-egy hálózati kapcsolat statisztikai jellemzői soronként. *Top-5 jellemző* = mely 5 oszlop tért el leginkább.
> **FIGYELJ:** Ne ígérj valós idejű PCAP-szippantást vagy éles vállalati SOC integrációt.
> **ÁTVEZETÉS:** „Lássuk, milyen lépéseken megy végig a felhasználó, és mely követelmények a legfontosabbak.”
> **VÁRHATÓ KÉRDÉS:** *Miben tér el az új specifikáció a P1-ben bemutatottól?* — Teljesen kikerültek belőle a klasszikus baseline-ok, bekerült a CIC-IDS2017 hibakezelés (`BR-12`), a validációs γ küszöb (`FR-12`) és a LOAFO protokoll (`FR-15`).

---

<!-- @slide 04 Felhasználói folyamatok és követelmények -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BB/BB/CD/CD/CD collapse -->
<!-- @set-align left -->

## Felhasználói folyamatok és fő követelmények

***

<!-- @contain -->
<!-- @set-align center -->

```mermaid
flowchart LR
  A[Adatbetöltés] --> B[Előfeldolgozás]
  B --> C[Modellfuttatás]
  C --> D[Anomáliák listája]
```

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

### Kulcs funkcionális (`FR`)

- `FR-07`: `train_normal` 0 támadás
- `FR-08`: scaler `fit` csak `train_normal`-on
- `FR-12` / `FR-19`: γ küszöb és top-5 eltérés

***

<!-- @bg cyan-950/30 -->
<!-- @set-align left -->

### Kulcs nem-funkcionális (`NFR`)

- `NFR-01`: rögzített seed, YAML konfig
- `NFR-02`: elkülönített modell-artefaktok
- `NFR-04`: futtatható hallgatói gépen

<!-- @note -->
> **FŐ MONDAT:** Négy lépéses elemzői munkafolyamat, szigorú szivárgásmentes (`FR-07`, `FR-08`) és reprodukálható (`NFR-01`) garanciákkal.
> **MONDD EL:** Mutass rá a 4 dobozra, majd emelj ki 2–2 kulcskövetelményt: ne sorold fel mind a 20 FR-t! A legfontosabb a zéró támadás a tanítóhalmazban és a reprodukálható seed.
> **FOGALMAK:** *Hard guard* = futásidejű ellenőrzés, amely hibával leáll, ha támadás kerül a tanítóhalmazba. *Reprodukálhatóság* = azonos seeddel azonos futás.
> **FIGYELJ:** Ne olvasd fel a teljes specifikációt; maradj a kiemelt garanciáknál.
> **ÁTVEZETÉS:** „Most lépjünk be a módszertan szívébe: mit jelent pontosan az önfelügyelt tanulás?”
> **VÁRHATÓ KÉRDÉS:** *Miért olyan kritikus a `NFR-04` erőforrás-korlát?* — Mert a CIC-IDS2017 több millió sort tartalmaz; olyan SSL modelleket választottunk, amelyek 2. félévben átlagos gépen is megbízhatóan lefuttathatók.

---

<!-- @slide 05 Önfelügyelt tanulás és modellválasztás -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BC/BC/BC collapse -->
<!-- @set-align left -->

## Önfelügyelt tanulás (SSL) és modellválasztás

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

### Mi az SSL? (egyszerű példa)

- Képzelj el egy mondatot, amiből **kitakarunk 2 szót** — a gép a szövegkörnyezetből találja ki
- Hálózati flow-n: **normál forgalomból** tanul rejtett szabályszerűségeket támadáscímke nélkül
- Ami nem illik a tanult szabályokba, **magas pontszámot** kap

***

<!-- @bg cyan-950/30 -->
<!-- @set-align left -->

### Miért ez a két SSL modell?

- **Két eltérő SSL-elv:** rekonstrukció (**Masked DAE**) vs kontrasztív transzformáció (**NeuTraL AD**)
- **Klasszikus detektorok kizárva:** IF / OCSVM / LOF / PCA nem tanul önfelügyelt reprezentációt
- 9 szakmai szempont alapján választva (`docs/research-review.md`)

<!-- @note -->
> **FŐ MONDAT:** Az SSL címke nélkül, önmagából képzett feladattal tanulja a normál forgalmat; két eltérő SSL-elvet hasonlítunk össze.
> **MONDD EL:** Használd a kitakart szavas hasonlatot — azonnal érthetővé teszi, miben más az SSL! Utána mondd el, hogy azért kell két eltérő SSL-elv, mert így valódi tudományos összevetést kapunk.
> **FOGALMAK:** *Pretext feladat* = a kitakarás vagy transzformáció, amiből a modell tanul. *Indukciós torzítás* = milyen mintázatra érzékeny a modell.
> **FIGYELJ:** Ne mondd, hogy az Isolation Forest „rossz” — módszertanilag nem SSL, ezért marad ki.
> **ÁTVEZETÉS:** „Nézzük meg először az A modellt: a Masked Denoising Autoencodert.”
> **VÁRHATÓ KÉRDÉS:** *Miért nem csak egyetlen SSL modellt implementáltok?* — A projektbrief legalább két megközelítés módszertani összehasonlítását várja el; két eltérő SSL-család ad valódi kontrasztot.

---

<!-- @slide 06 Masked Denoising Autoencoder -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BB/BB/CD/CD/CD collapse -->
<!-- @set-align left -->

## Modell A · Masked Denoising Autoencoder

***

<!-- @contain -->
<!-- @set-align center -->

```mermaid
flowchart LR
  X[Bemenet x] --> M[Maszk / zaj]
  M --> E[Enkóder]
  E --> Z[Látens tér]
  Z --> D[Dekóder]
  D --> XH[Rekonstrukció]
```

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

### Hogyan működik?

- **SSL:** maszk + zaj (`x̃ = (1−m) ⊙ x + ε`)
- **Tanulás:** csak `BENIGN` flow-n állítja vissza `x`-et
- **Anomália:** teszten *tiszta* input + **top-5 reziduum**

***

<!-- @bg cyan-950/30 -->
<!-- @set-align center -->

### Rekonstrukciós veszteség

$$
\mathcal{L}_{\text{DAE}}(x) = \frac{1}{d}\sum_{j=1}^{d}(x_j - \hat{x}_j)^2
$$

Teszten ugyanez a determinisztikus `S_DAE(x)` (maszk nélkül).

<!-- @note -->
> **FŐ MONDAT:** A Masked DAE kitakart normál flow-oszlopok visszaépítéséből tanul; tesztidőben tiszta bemeneten a rekonstrukciós hiba adja a pontszámot.
> **MONDD EL:** Kövesd a felső folyamatábrát! Tanításkor kitakarunk oszlopokat, hogy ne másoljon csak egyszerűen át értékeket. Tesztidőben már nincs maszk és zaj, ezért teljesen determinisztikus a pontszám, ráadásul oszloponként megmutatja, hol volt a legnagyobb eltérés.
> **FOGALMAK:** *Enkóder/Dekóder* = tömörítő és visszaállító háló. *Reziduum* = egy adott jellemző négyzetes hibája `(x_j − x̂_j)²`.
> **FIGYELJ:** Kiemelendő: tesztidőben NEM maszkolunk!
> **ÁTVEZETÉS:** „Ezzel szemben a B modell egy egészen más, kontrasztív elvvel dolgozik.”
> **VÁRHATÓ KÉRDÉS:** *Miért kell a maszkolás, miért nem elég egy sima autoencoder?* — Egy sima autoencoder túl bő szűk keresztmetszettel egyszerűen bemásolhatja a bemenetet; a maszkolás rákényszeríti a jellemzők közti összefüggések megtanulására.

---

<!-- @slide 07 NeuTraL AD -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BB/BB/CD/CD/CD collapse -->
<!-- @set-align left -->

## Modell B · NeuTraL AD (Qiu et al., ICML 2021)

***

<!-- @contain -->
<!-- @set-align center -->

```mermaid
flowchart LR
  X[Eredeti x] --> T[K transzformáció]
  T --> L[Látens tér]
  L --> C[Kontrasztív DCL]
  C --> S[Pontszám]
```

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

### Hogyan működik?

- `K` tanult nézet (`T_1…T_K`), nincs kézi augmentáció
- Nézet közel `x`-hez, távol a többi nézettől
- Determinisztikus `DCL` score, negatív batch nélkül

***

<!-- @bg cyan-950/30 -->
<!-- @set-align center -->

### Kontrasztív anomáliapontszám

<!-- @scale 84% -->
$$
S_{\text{NeuTraL}}(x) = -\sum\nolimits_{k=1}^{K}\log\frac{h(x_k, x)}{h(x_k, x) + \sum\nolimits_{l \neq k} h(x_k, x_l)}
$$

`h(a,b) = exp(sim(f(a), f(b)) / τ)` · **τ > 0** hőmérséklet, **nem** γ!

<!-- @note -->
> **FŐ MONDAT:** A NeuTraL AD kézi augmentáció helyett K tanult nézetet hoz létre, és a DCL veszteség közvetlenül adja a determinisztikus anomáliapontszámot.
> **MONDD EL:** Táblázatos flow-adatnál nem lehet „képet elforgatni”, ezért tanulja meg maga a háló a transzformációkat. Ha egy új minta támadás, megsérti ezt a tanult geometriát, így nagy lesz a DCL-értéke. Figyelj: τ a hőmérséklet, a döntési küszöbünk pedig γ!
> **FOGALMAK:** *DCL* = Deterministic Contrastive Loss. *τ > 0* = hőmérséklet-paraméter a koszinusz-hasonlóság élességéhez.
> **FIGYELJ:** Ne keverd össze τ-t (hőmérséklet) és γ-t (riasztási küszöb)! A teljes levezetés a tananyagban van.
> **ÁTVEZETÉS:** „Tegyük egymás mellé a két SSL-modellt egy tömör összehasonlító táblában.”
> **VÁRHATÓ KÉRDÉS:** *Mi akadályozza meg, hogy a K transzformáció ugyanazt adja vissza?* — A nevezőben lévő `l ≠ k` tag bünteti, ha a különböző transzformált nézetek egymásra esnek a látens térben.

---

<!-- @slide 08 A két modell összehasonlítása -->
<!-- @slide-theme slate cyan zinc -->
<!-- @set-align left -->
<!-- @set-width 96% -->

## A két SSL-modell összehasonlítása

| Szempont | Modell A · Masked DAE | Modell B · NeuTraL AD |
| --- | --- | --- |
| **Tanulási elv** | Maszkolt / zajos input rekonstrukció | `K` tanult transzformáció + kontrasztív DCL |
| **Anomáliapontszám** | Tiszta négyzetes rekonstrukciós hiba (`S_DAE`) | Közvetlen determinisztikus DCL (`S_NeuTraL`) |
| **Erősség** | Egyszerű, közvetlen **top-5 oszlop-magyarázat** | Nem igényel kézi flow-augmentációt vagy negatív batch-et |
| **Korlát** | Skálaérzékeny; túl bő bottleneck átereszthet | Globális score; transzformáció-összeomlás kockázata |
| **Számítási igény** | Alacsony (gyors MLP, CPU-barát) | Közepes (`K+1` ág, mini-batch-csel CPU-n is futtatható) |

<!-- @callout warning -->
> **Tudományos semlegesség:** Nincs előre kihirdetett győztes — a rangsort a 2. féléves CIC-IDS2017 mérések döntik el.

<!-- @note -->
> **FŐ MONDAT:** Két eltérő indukciós torzítású, CPU-n is futtatható SSL-modell — előre kihirdetett győztes nélkül.
> **MONDD EL:** Pont az a kísérlet lényege, hogy más támadástípuson (pl. volumetrikus DoS vs finom Web/BruteForce) más lehet az erősebb. A Masked DAE nagy előnye a natív top-5 oszlopmagyarázat, a NeuTraL AD-é a tanult nézet-invariancia.
> **FOGALMAK:** *Bottleneck* = szűk látens réteg. *Transzformáció-összeomlás* = ha a `T_k` nézetek nem válnak el egymástól.
> **FIGYELJ:** Soha ne mondd, hogy a NeuTraL AD „modernebb, ezért jobb lesz”.
> **ÁTVEZETÉS:** „Mindkét modell eredménye az adaton áll vagy bukik — nézzük a CIC-IDS2017-et és az előfeldolgozást.”
> **VÁRHATÓ KÉRDÉS:** *Miért nem egy 2024-es Transformer modellt (pl. NPT-AD) választottatok?* — Az NPT-AD cross-sample figyelemköltsége túl magas CIC-IDS2017 CPU-futtatáshoz; a 2024-es MCM-et opcionális 2. féléves bővítésként tartjuk nyilván (`docs/research-review.md`).

---

<!-- @slide 09 CIC-IDS2017 és adatfeldolgozás -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BC/BC/BC collapse -->
<!-- @set-align left -->

## CIC-IDS2017 és adatfeldolgozás (`ADR-002`)

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

### Adathalmaz és hálózati flow

- **Jóváhagyva:** 5 nap (~2,83M flow), 80+ numerikus oszlop
- Hétfő: tisztán `BENIGN`; Kedd–Péntek: +14 támadáscsalád
- **Flow:** egy kétirányú kapcsolat statisztikája *(pl. `Duration`, `Fwd Pkts`, `Bytes/s`, `TCP Flags`)*

***

<!-- @bg amber-950/30 -->
<!-- @set-align left -->

### Adatminőségi hibák és tisztítás

- **Engelen (2021) / Liu (2022):** >25% TCP `FIN` appendix töredék és címkezaj az eredeti CSV-ben
- **Javaslat:** javított Engelen-kiadás használata *(külön jóváhagyás még nincs)*
- Tiltva: `Flow ID`, IP, `Timestamp`, címke; `Inf → NaN`; `RobustScaler` csak `train_normal`-on

<!-- @note -->
> **FŐ MONDAT:** A CIC-IDS2017 jóváhagyott benchmark, amelynek ismert CICFlowMeter hibáit tudatos tisztítással és az Engelen-kiadás javaslatával kezeljük.
> **MONDD EL:** Ez erős szakmai pont: ismerjük az eredeti adathalmaz >25%-os TCP appendix hibáját (irodalmi adat, nem saját mérés), ezért javasoljuk az Engelen-kiadást, és minden futáshoz minőségjelentést készítünk. Azonosítókat (IP, Timestamp) sosem adunk a modellnek!
> **FOGALMAK:** *TCP appendix* = hibás bontás miatt létrejövő csonka 2-csomagos flow. *`RobustScaler`* = medián és IQR alapú skálázó.
> **FIGYELJ:** A CIC-IDS2017 jóváhagyott, az Engelen-kiadás javasolt — ne mosd össze a kettőt, és ne mondj saját CIC-számot!
> **ÁTVEZETÉS:** „Ha tiszta a bemenet, hogyan lesz a modell kimenetéből konkrét riasztási döntés?”
> **VÁRHATÓ KÉRDÉS:** *Miért tiltjátok ki az IP-címet és az időbélyeget?* — Mert a modell nem viselkedést tanulna, hanem bemagolná, melyik támadó gép melyik órában indult (adatszivárgás).

---

<!-- @slide 10 Anomáliapontszám és küszöbérték -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BB/BB/CD/CD/CD collapse -->
<!-- @set-align left -->

## Anomáliapontszám és validációs γ küszöb

***

<!-- @contain -->
<!-- @set-align center -->

```mermaid
flowchart LR
  X[Flow x] --> S[Pontszám S]
  S --> V[val_normal]
  V --> G[Küszöb γ]
  G --> R[Riasztás]
```

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

### Pontszám és döntés

- Nagyobb `S(x)` → erősebb eltérés a normáltól
- Riasztás pontosan akkor, ha **`S(x) ≥ γ`**
- Validációs cél-FPR: `α ∈ {0,5%, 1%, 5%}`

***

<!-- @bg amber-950/30 -->
<!-- @set-align left -->

### Miért tilos `test`-en hangolni?

- `test`-alapú küszöb = **threshold leakage**
- Torzítja a mérést, élesben ismeretlen a teszt
- `train_normal` túlilleszkedhet → kell **`val_normal`**

<!-- @note -->
> **FŐ MONDAT:** A folyamatos anomáliapontszámból kizárólag a `val_normal` kvantilise (γ) alapján képzünk riasztást, nulla `test`-hangolással.
> **MONDD EL:** Magyarázd el a felső skálát: a normál pontok balra, a gyanúsak jobbra esnek, a γ határvonalat pedig úgy húzzuk meg a `val_normal`-on, hogy ott pl. csak 1% legyen téves riasztás. A teszthalmazt nem szabad ehhez megnézni!
> **FOGALMAK:** *γ (gamma)* = validációs küszöb. *α (alfa)* = célzott validációs tévesriasztási arány (pl. 1%). *Threshold leakage* = küszöb-szivárgás.
> **FIGYELJ:** Ne találj ki konkrét küszöbszámot CIC-re, és ne keverd össze γ-t a NeuTraL AD τ hőmérsékletével!
> **ÁTVEZETÉS:** „Lássuk a teljes adatfelosztást és a kiértékelési metrikákat.”
> **VÁRHATÓ KÉRDÉS:** *Mi van, ha a teszten a tényleges FPR magasabb lesz, mint a validációs 1%?* — A napok közti eloszláseltolódás (drift) miatt eltérhet; ezért a cél-FPR-t és a ténylegesen mért teszt FPR-t mindig külön riportáljuk.

---

<!-- @slide 11 Kiértékelési és tesztelési stratégia -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BC/BC/BC collapse -->
<!-- @set-align left -->

## Kiértékelési és tesztelési stratégia (`ADR-004`)

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

### Szivárgásmentes felosztás

- **`train_normal`:** csak `BENIGN` (hétfő), 0 támadás + scaler `fit`
- **`val_normal`:** független `BENIGN`, kizárólag γ küszöbhöz
- **`test`:** kedd–péntek (`BENIGN` + támadások), csak végső mérés
- **LOAFO:** 1 támadáscsalád teljesen kizárva az előkészítésből

***

<!-- @bg cyan-950/30 -->
<!-- @set-align left -->

### Kiegyensúlyozatlan metrikák

- **Average Precision (AP):** fő PR-metrika *(külön a trapezoid PR-AUC-tól)*
- **AUROC:** globális rangsorolási képesség
- **Precision / Recall** és **TPR(γ)** vs **ROC TPR@FPR**
- **Cél-FPR (α)** vs **mért teszt FPR**; **Accuracy tiltva** fő metrikaként

<!-- @note -->
> **FŐ MONDAT:** Szigorú `train_normal` / `val_normal` / `test` + LOAFO felosztás; AP, AUROC, Precision/Recall és külön cél vs mért FPR.
> **MONDD EL:** Röviden emelj ki két tudományos finomságot: (1) az Average Precision és a trapezoid PR-AUC eltérő képletű (Davis & Goadrich, 2006), ezért nem keverjük; (2) a több-seedes mérés (42, 43, 44) átlag ± szórást ad.
> **FOGALMAK:** *Precision* = a riasztások hány százaléka valódi támadás. *Recall (TPR)* = a valódi támadások hány százalékát találtuk meg. *LOAFO* = Leave-One-Attack-Family-Out.
> **FIGYELJ:** A szintetikus POC füstteszt számait sosem mutatjuk be CIC-IDS2017 eredményként!
> **ÁTVEZETÉS:** „Nézzük meg, hogyan épül fel mindez egy letisztult szoftver-architektúrában.”
> **VÁRHATÓ KÉRDÉS:** *Mi a különbség a `TPR(γ)` és a ROC-alapú `TPR@FPR` között?* — A `TPR(γ)` a validációból hozott éles küszöb teljesítményét méri (drift mellett is), a ROC-alapú érték pedig az ideális rangsorolást mutatja rögzített teszt-FPR mellett.

---

<!-- @slide 12 Rendszerarchitektúra -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BB/BB/CC/CC collapse -->
<!-- @set-align left -->

## Rendszerarchitektúra (2. féléves pipeline)

***

<!-- @contain -->
<!-- @set-align center -->

```mermaid
flowchart LR
  D[Dataset] --> P[Preprocessing]
  P --> M[SSL Models]
  M --> E[Evaluation]
  E --> U[User Interface]
```

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

- **Dataset:** CIC-IDS2017 adapter, sémavalidáció és minőségjelentés
- **Preprocessing:** szivárgásmentes tisztítás, `RobustScaler`, Parquet mentés
- **SSL Models:** közös PyTorch futtató (**Masked DAE** + **NeuTraL AD**)
- **Evaluation & UI:** `val_normal` γ küszöb, AP/AUROC/LOAFO + passzív elemzői nézet

<!-- @note -->
> **FŐ MONDAT:** Moduláris, 5 rétegű csővezeték — mindkét SSL modell pontosan ugyanazt az adatot, seedet és kiértékelést kapja.
> **MONDD EL:** Kövesd végig az 5 dobozt balról jobbra! A moduláris szétválasztás miatt az adatfeldolgozás, a két modell és a felület külön tesztelhető és cserélhető anélkül, hogy szivárgás csúszna be.
> **FOGALMAK:** *Adapter* = adathalmaz-specifikus beolvasó réteg. *Pipeline* = automatizált, reprodukálható adatfeldolgozó lánc.
> **FIGYELJ:** A csővezeték végén elemzői felület van, NEM tűzfal-vezérlés.
> **ÁTVEZETÉS:** „Milyen konkrét, kipróbált technológiákkal valósítjuk meg ezeket a modulokat?”
> **VÁRHATÓ KÉRDÉS:** *Mi történik, ha az egyik modell futása memóriahibával leáll?* — A két modell elkülönített artefaktokba ment (`NFR-02`), így a másik modell eredményei sértetlenek maradnak.

---

<!-- @slide 13 Technológiai stack -->
<!-- @slide-theme slate cyan zinc -->
<!-- @set-align left -->
<!-- @set-width 96% -->

## Technológiai stack (`ADR-005`)

| Technológia | Konkrét szerep a projektben |
| --- | --- |
| **Python 3.11+** | Egységes fejlesztési és kísérleti nyelv |
| **PyTorch** | Mindkét SSL modell (**Masked DAE**, **NeuTraL AD**) egységes implementációja |
| **pandas / Parquet** | Flow-táblák feldolgozása és gyors, oszlopos tárolása (`pyarrow`) |
| **scikit-learn** | **Kizárólag** előfeldolgozó skálázók és kiértékelési metrikák *(detektor tiltva)* |
| **Streamlit** | 4-lépéses passzív elemzői MVP felület *(CLI + export tartalék)* |
| **pytest (+ ruff)** | Szivárgásvédelmi szerződéstesztek és kódminőség-ellenőrzés |
| **GitHub** | Verziókezelés, PR-review; **GitHub Projects** javasolt *(Trello-csere nyitott)* |

<!-- @note -->
> **FŐ MONDAT:** Letisztult, felesleges komponensektől mentes Python + PyTorch + Parquet + Streamlit stack.
> **MONDD EL:** Minden sorhoz egy mondat elég: PyTorch a két SSL hálóhoz, Parquet a gyors táblázatos tároláshoz, `scikit-learn` szigorúan csak skálázásra és metrikákra, Streamlit pedig azért, hogy kevés UI-kóddal is áttekinthető elemzői MVP-t adjunk.
> **FOGALMAK:** *Parquet* = tömörített oszlopos fájlformátum, többször gyorsabb a CSV-nél. *`ruff`* = gyors Python linter.
> **FIGYELJ:** Mindig mondd hozzá: a `scikit-learn`-ből NEM használunk Isolation Forestet vagy OCSVM-et!
> **ÁTVEZETÉS:** „Nézzük meg, hogyan fog kinézni a tervezett Streamlit felhasználói felület.”
> **VÁRHATÓ KÉRDÉS:** *Van-e már futó kódotok ezzel a stackkel?* — Igen, egy minimális szintetikus füstteszt (`poc/ssl_smoke.py`) 13/13 zöld `pytest` teszttel és 0 `ruff` hibával, ami a szivárgásellenes szabályokat ellenőrzi — hangsúlyozva, hogy ez nem CIC-benchmark.

---

<!-- @slide 14 Tervezett felhasználói felület -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BB/BB/CC/CC/CC collapse -->
<!-- @set-align left -->

## Tervezett felhasználói felület *(MVP terv — még nem implementált)*

***

<!-- @contain -->
<!-- @set-align center -->

```mermaid
flowchart LR
  S1[1. Dataset] --> S2[2. Preprocess]
  S2 --> S3[3. Compare]
  S3 --> S4[4. Alerts]
  S4 --> S5[CSV / JSON]
```

***

<!-- @contain -->
<!-- @set-align center -->

<!-- @scale 85% -->
```text
+-----------------------------------------------------------------------+
| HA-PROJEKT · 2026-ST-02 (TERVEZETT STREAMLIT MVP — PASSZÍV NÉZET)     |
| [1. Dataset]  [2. Preprocess]  [3. Compare]  [4. Alerts (AKTÍV)]      |
+-------------------------+---------------------------------------------+
| Beállítások             | Gyanús flow-k (S(x) >= γ, α = 1% val_normal)|
|  Modell: DAE / NeuTraL  |  #1 score: 4.82 | top: Bytes/s, Fwd Pkts    |
|  Küszöb: γ (val_normal) |  #2 score: 3.91 | top: Duration, SYN Flag   |
|  [Export CSV / JSON]    |  Metrikák: AP · AUROC · Mért teszt FPR      |
+-------------------------+---------------------------------------------+
```

<!-- @note -->
> **FŐ MONDAT:** Tervezett, 4 lépéses passzív Streamlit MVP — a wireframe példaszámokkal mutatja, mit lát majd az elemző.
> **MONDD EL:** Emeld ki világosan: ez egy **tervezett felületi drótváz**, nem kész, lemért rendszer! Az elemző 4 fülön megy végig: adatbetöltés → tisztítás ellenőrzése → két SSL modell összevetése → gyanús flow-k listája és top-5 eltérő jellemző exporttal.
> **FOGALMAK:** *Wireframe / mockup* = a tervezett képernyő szerkezeti vázlata.
> **FIGYELJ:** A drótvázban lévő `4.82` és `3.91` csak szemléltető helykitöltő — mondd is ki, hogy nem valós CIC-mérés!
> **ÁTVEZETÉS:** „Lássuk, milyen ütemezésben építjük meg mindezt a 2. félévben.”
> **VÁRHATÓ KÉRDÉS:** *Mi van, ha a Streamlit fejlesztése elvenné az időt a kísérletektől?* — Az `ADR-005` szerint a CLI + CSV/JSON export dokumentált tartalék, de a 4-füles Streamlit MVP kis kódméretű és priorizált.

---

<!-- @slide 15 Második féléves megvalósítási terv -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BB/BB/CD/CD/CD collapse -->
<!-- @set-align left -->

## Második féléves megvalósítási terv (`M1`–`M6`)

***

<!-- @contain -->
<!-- @set-align center -->

```mermaid
flowchart LR
  M1[M1 Adat] --> M2[M2 Preprocess]
  M2 --> M3[M3 Modellek]
  M3 --> M4[M4 Mérés]
  M4 --> M5[M5 UI MVP]
  M5 --> M6[M6 Teszt]
```

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

### Adat és modellek (`M1`–`M3`)

- **M1:** CIC adapter + minőségjelentés
- **M2:** tisztítás, split, Parquet tárolás
- **M3:** Masked DAE + NeuTraL AD tanítás

***

<!-- @bg cyan-950/30 -->
<!-- @set-align left -->

### Mérés, UI és zárás (`M4`–`M6`)

- **M4:** γ küszöb, AP / AUROC / LOAFO
- **M5:** 4-füles Streamlit MVP + export
- **M6:** tesztek és doksi *(nincs kitalált dátum)*

<!-- @note -->
> **FŐ MONDAT:** Hat logikus mérföldkő (M1–M6) visz az adatelőkészítéstől a lemért SSL-összehasonlításig és a tesztelt MVP-ig.
> **MONDD EL:** A `05-project-2-roadmap.md` fájlban mind a 6 mérföldkő 16 konkrét munkacsomagra (`WP-01`–`WP-16`) van bontva elfogadási kritériumokkal. Hivatalos 2. féléves naptári határidőket nem találunk ki előre.
> **FOGALMAK:** *Mérföldkő (M1–M6)* = ellenőrizhető szállítási pont. *WP* = Work Package (munkacsomag).
> **FIGYELJ:** Ne ígérj pontos 2. féléves naptári dátumot, és említsd meg, hogy az élő PM tábla létrehozása még manuális teendő.
> **ÁTVEZETÉS:** „Zárásként foglaljuk össze a legfontosabb kockázatokat, a kulcsforrásokat és a következő lépést.”
> **VÁRHATÓ KÉRDÉS:** *Hogyan követitek a 2. féléves feladatokat?* — Elkészült a teljes `WP-01`–`WP-16` feladatstruktúra és CSV-sablon; a GitHub Projects használata javasolt, de a kurzus által említett Trello kiváltását még egyeztetjük.

---

<!-- @slide 16 Kockázatok és összefoglalás -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BC/BC/BC collapse -->
<!-- @set-align left -->

## Kockázatok, hivatkozások és összefoglalás

***

<!-- @bg amber-950/30 -->
<!-- @set-align left -->

### Fő kockázatok és kezelésük

- **Tudományos / drift:** hétfői vs kedd–pénteki `BENIGN` eltolódás → M2 mérés + külön cél/teszt FPR
- **Adatminőség:** CICFlowMeter hibák → Engelen-kiadás javaslata + kötelező minőségriport
- **Erőforrás:** CPU/RAM limit → mini-batch / subset; tartalék is **csak SSL** (`MCM` / `SCARF` / `SubTab`)

***

<!-- @bg emerald-950/30 -->
<!-- @set-align left -->

### Eredmény, következő lépés és források

- **Eredmény:** passzív **Masked DAE vs NeuTraL AD** benchmark + Streamlit MVP
- **Következő lépés:** 2. féléves `M1` indulás és PM tábla véglegesítés
- **Források (`docs/references.md`, 22 db):** Qiu 2021; Vincent 2008; Engelen 2021; Sharafaldin 2018; Davis & Goadrich 2006 · [prmd.atom-forge.eu/docs](https://prmd.atom-forge.eu/docs)

<!-- @note -->
> **FŐ MONDAT:** Az 1. féléves SSL-architektúra, protokoll és ütemterv tudományosan védhető és készen áll a 2. féléves megvalósításra.
> **MONDD EL:** Zárd magabiztos, tiszta üzenettel: két eltérő, lektorált SSL-modellt fogunk szivárgásmentesen és fair módon összemérni a CIC-IDS2017-en, előítélet nélkül. Köszönd meg a figyelmet, és jelezd, hogy várod a kérdéseket!
> **FOGALMAK:** *MCM* = Masked Cell Modeling (ICLR 2024, dokumentált 2. féléves opcionális SSL bővítés).
> **FIGYELJ:** Ne ígérj előre győztest és ne említs nem létező mért eredményt!
> **ÁTVEZETÉS:** „Köszönöm a figyelmet! Szívesen válaszolok bármely kérdésre az SSL-modellekről, az adatról vagy a kiértékelésről.”
> **VÁRHATÓ KÉRDÉS:** *Mi az egész 1. féléves tervezés legfontosabb garanciája?* — A kizárólagos SSL-tisztaság (`ADR-003`), a szivárgásmentes `val_normal` γ küszöb (`ADR-004`) és az őszinte, reprodukálható összehasonlítás előre kihirdetett győztes nélkül.
