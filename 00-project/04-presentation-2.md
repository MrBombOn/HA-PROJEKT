---
title: "Presentation 2 — Kezdeti technikai javaslat (2026-ST-02)"
table-scale: 88%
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

---

<!-- @slide Változások P1 óta -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AAA/BCD -->
<!-- @set-align left -->

## Mérföldkövek és módszertani fordulat a P1 óta

***

<!-- @bg emerald-950/30 -->
<!-- @set-align left -->

### Jóváhagyott alapok

- Téma (**2026-ST-02**) jóváhagyva
- **CIC-IDS2017** jóváhagyva (`ADR-002`)
- P1 bemutatva (`2026-10-21`), megőrizve

***

<!-- @bg cyan-950/30 -->
<!-- @set-align left -->

### Kizárólagos SSL-döntés

- **Nincs** Isolation Forest / OCSVM / LOF / PCA
- Két eltérő neurális **SSL-modell** (`ADR-003`)
- Nincs előre kihirdetett győztes

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

### Dokumentált rigor

- `02-specification.md` és `ADR-001..005` frissítve
- `03-presentation-1-revised.md` elkészült
- Feladatkövetés: **GitHub Projects**

<!-- @note -->
> **FŐ MONDAT:** A legfontosabb változás P1 óta: az Isolation Forestet kivezettük, és két tiszta SSL-módszerre álltunk át.
> **MONDD EL:** Miért jó ez? Mert így nem keverünk össze egy fa-alapú klasszikus modellt egy neurális hálóval; mindkét jelölt valódi önfelügyelt reprezentációt tanul azonos PyTorch pipeline-on.
> **FOGALMAK:** *ADR* = Architecture Decision Record; *Isolation Forest* = klasszikus fa-alapú outlier detektor (nálunk kizárva).
> **FIGYELJ:** Az eredeti `03-presentation-1.md` megmaradt történeti fájlként.
> **ÁTVEZETÉS:** „Nézzük meg a tudományos indoklást: miért pont a kizárólagos önfelügyelt tanulást választjuk táblázatos hálózati flow-kra?”
> **VÁRHATÓ KÉRDÉS:** *Miért nem tartottátok meg az Isolation Forestet kontrollként?* — A témavezetői és projektirány-döntés alapján kizárólagos SSL-összehasonlítást végzünk; a két eltérő SSL-paradigma önmagában tiszta, fair kísérleti kontrasztot ad (`ADR-003`).

---

<!-- @slide Miért SSL -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AB -->
<!-- @set-align left -->

## Miért kizárólagos önfelügyelt tanulás?

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

### A táblázatos SSL kihívása

- A hálózati flow-rekordok **heterogén oszlopok** (nincs képi vagy szöveges sorrend)
- *Wang et al. (2024)*: a táblázatos SSL három fő ága: **prediktív**, **kontrasztív**, **hibrid**
- A pretext feladatnak a **normál forgalom** belső összefüggéseit kell megtanulnia

***

<!-- @bg cyan-950/30 -->
<!-- @set-align left -->

### Miért zárjuk ki a klasszikus modelleket?

- Nincs tanult, nemlineáris reprezentációtér (IF) vagy túlérzékeny a dimenziószámra (OCSVM)
- A feladat **két eltérő SSL-irány** fair összevetése
- Közös PyTorch adatsor és szigorú `BENIGN`-only edzés

<!-- @note -->
> **FŐ MONDAT:** Flow-táblánál nincs képi/szöveges szomszédság, ezért jól megtervezett táblázatos SSL pretext task kell.
> **MONDD EL:** Wang et al. (2024) felmérése alapján a prediktív és kontrasztív irányokat választottuk szét, hogy valóban eltérő indukciós torzítást hasonlítsunk össze.
> **FOGALMAK:** *Indukciós torzítás* = milyen szerkezeti feltételezéssel tanul a modell (rekonstrukció vs transzformációs invariancia).
> **FIGYELJ:** Ne állítsd, hogy a mély SSL automatikusan minden feladaton veri a klasszikus módszereket — nálunk a módszertani fókusz a tiszta SSL-összehasonlítás.
> **ÁTVEZETÉS:** „Tekintsük át a konkrét, ellenőrzött szakirodalmi térképet, amiből a két modellt kiválasztottuk.”
> **VÁRHATÓ KÉRDÉS:** *A Wang et al. (2024) cikk lektorált publikáció?* — Nem, arXiv preprint (`arXiv:2402.01204`); a taxonómiánkat peer-reviewed főművek (ICML, NeurIPS, ICLR, IEEE TKDE) egészítik ki, ahogy a `docs/references.md` is elkülöníti.

---

<!-- @slide Szakirodalmi térkép -->
<!-- @slide-theme slate cyan zinc -->
<!-- @set-align left -->
<!-- @set-width 96% -->

## Ellenőrzött szakirodalmi háttér

<!-- @gap 1 -->

| SSL család | Meghatározó munkák | Alapötlet | Szerep a projektben |
| --- | --- | --- | --- |
| **Prediktív / rekonstrukciós** | Vincent et al. (ICML 2008); Sakurada & Yairi (2014); **VIME** (Yoon et al., NeurIPS 2020) | Korrumpált / maszkolt bemenet visszaállítása | **Fő modell A (Masked DAE)** |
| **Tanulható transzformációs kontrasztív** | **NeuTraL AD** (Qiu et al., ICML 2021) | Tanult transzformációk + Determinisztikus Kontrasztív Veszteség (DCL) | **Fő modell B (NeuTraL AD)** |
| **Példány-kontrasztív / hibrid** | **SCARF** (Bahri et al., ICLR 2022); **SubTab** (Uçar et al., NeurIPS 2021); **CLAN** (Wilkie et al., 2025) | Marginális csere (InfoNCE) vagy oszloprészhalmazok | Dokumentált **SSL-tartalék** |
| **Gráf / csomag-szekvencia SSL** | Koukoulis et al. (2025); GNN-NIDS | Nyers PCAP szekvencia vagy IP-gráf élek | Hatókörön kívül (jövőbeli irány) |

<!-- @gap 1 -->

<!-- @callout tip -->
> **Módszertani szabály:** Tartalékcsere esetén is kizárólag SSL-modell jöhet szóba (`ADR-003`).

<!-- @note -->
> **FŐ MONDAT:** Négy ellenőrzött SSL-családból választottuk a két legalkalmasabb táblázatos anomáliadetektort.
> **MONDD EL:** A VIME/SCARF eredetileg osztályozásra készült, míg a NeuTraL AD (ICML 2021) kifejezetten táblázatos és kiberbiztonsági anomáliadetektálásra! A PCAP-alapú transzformerek nyers csomagokat igényelnek, mi viszont CIC flow CSV-kkel dolgozunk.
> **FOGALMAK:** *SCARF* = feature-csere marginális eloszlásból + InfoNCE. *SubTab* = oszloprészhalmazos rekonstrukció.
> **FIGYELJ:** Minden idézett szerző és évszám valós publikáció.
> **ÁTVEZETÉS:** „Lépjünk be először az A modell, a Masked Denoising Autoencoder működésébe.”
> **VÁRHATÓ KÉRDÉS:** *Miért nem a SCARF-ot vagy a SubTabot választottátok fő modellnek?* — A SCARF osztályozási előtanításra készült (külön anomália-scoring fejet igényelne), a SubTab pedig több párhuzamos részhalmaz-enkóder miatt nagyobb CPU-költségű; mindkettőt dokumentált SSL-tartalékként tartjuk meg.

---

<!-- @slide Modell A Masked DAE -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AB -->
<!-- @set-align left -->

## Modell A · Masked Denoising Autoencoder

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

### Pretext feladat (tanítás `train_normal`-on)

1. Véletlen bináris maszk: $m \sim \text{Bernoulli}(p)$
2. Maszkolt oszlopok nullázása / normál cseréje: $\tilde{x}$
3. Enkóder–dekóder rekonstruálja a **tiszta** flow-t: $\hat{x} = D(E(\tilde{x}))$
4. Veszteség:

$$
\mathcal{L}_{\text{DAE}} = \frac{1}{d} \lVert x - \hat{x} \rVert_2^2
$$

***

<!-- @bg cyan-950/30 -->
<!-- @set-align left -->

### Pontozás és elemzői erősség

- **Tesztpontszám:** tiszta bemeneten mért $\text{MSE}(x, \hat{x})$ (nagyobb = gyanúsabb)
- **Magyarázhatóság (`FR-19`):** oszloponkénti reziduum $(x_j - \hat{x}_j)^2$ → **top-5 eltérő jellemző** az elemzőnek
- **Kockázat:** túl nagy bottleneck esetén az anomáliát is jól rekonstruálhatja

<!-- @note -->
> **FŐ MONDAT:** A Masked DAE a bemeneti jellemzők közti összefüggéseket tanulja meg maszkolt rekonstrukcióval.
> **MONDD EL:** Nem egyszerű „identitás-másoló” AE: a véletlen maszkolás rákényszeríti a hálót, hogy a többi oszlopból következtesse ki a hiányzó flow-értékeket. Bónusz az elemzőnek: megmutatja, melyik 5 feature hibája volt a legnagyobb!
> **FOGALMAK:** *Bottleneck* = szűkített látens réteg. *Reziduum* = a várt és tényleges érték közötti különbség.
> **FIGYELJ:** A maszkolás arányát (`p`) és a rejtett méretet kizárólag `val_normal`-on ellenőrizzük.
> **ÁTVEZETÉS:** „Ezzel szemben a B modellünk egy teljesen más — kontrasztív transzformációs — SSL-elvvel dolgozik.”
> **VÁRHATÓ KÉRDÉS:** *Tesztidőben is maszkoljátok a bemenetet a Masked DAE-nál?* — Nem; a maszkolás tanítási pretext feladat. Tesztidőben a tiszta normalizált bemeneten mérjük a determinisztikus $\text{MSE}(x, \hat{x})$ hibát, hogy a pontszám ne függjön véletlen seedtől.

---

<!-- @slide Modell B NeuTraL AD -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AB -->
<!-- @set-align left -->

## Modell B · NeuTraL AD (Qiu et al., ICML 2021)

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

### Tanulható transzformációk + DCL

- $K$ darab tanult neurális transzformáció: $x_k = T_k(x)$
- Közös enkóder $f_\phi(x)$ koszinusz-hasonlósággal ($h(x_k, x_l)$)
- **Cél:** $T_k(x)$ maradjon közel az eredeti $x$-hez, de távolodjon a többi $T_{l \neq k}(x)$ nézettől

$$
S(x) = -\sum_{k=1}^{K} \log \frac{h(x_k, x)}{h(x_k, x) + \sum_{l \neq k} h(x_k, x_l)}
$$

***

<!-- @bg cyan-950/30 -->
<!-- @set-align left -->

### Miért erős táblázatos SSL-pár?

- **Nincs kézi augmentáció:** a háló maga tanulja a flow-hoz illő transzformációkat
- **Közvetlen pontszám:** a **DCL-érték $S(x)$ maga az anomáliapontszám**
- **Nincs negatív minibatch igény** tesztidőben (determinisztikus soronkénti scoring)

<!-- @note -->
> **FŐ MONDAT:** A NeuTraL AD tanult transzformációkkal és determinisztikus kontrasztív veszteséggel közvetlenül ad pontszámot.
> **MONDD EL:** Ha kérdik, miben más a SCARF-tól vagy SimCLR-től: nem igényel negatív mintákat másik sorokból a tesztidőben, hanem ugyanannak a sornak a $K$ tanult transzformált nézetét veti össze az eredetivel!
> **FOGALMAK:** *DCL* = Deterministic Contrastive Loss. *Hőmérséklet ($\tau$)* = a koszinusz-hasonlóság élességét szabályozó paraméter.
> **FIGYELJ:** Szabályosan mondd ki: a magasabb $S(x)$ azt jelenti, hogy a minta sérti a normál forgalmon tanult invarianciát.
> **ÁTVEZETÉS:** „Tegyük egymás mellé a két SSL-modellt egy áttekintő tervezési mátrixban.”
> **VÁRHATÓ KÉRDÉS:** *Mi akadályozza meg, hogy a $T_k$ transzformációk mind az identitásra essenek össze?* — A DCL nevezőjében szereplő $\sum_{l \neq k} h(x_k, x_l)$ tag bünteti, ha a különböző transzformált nézetek túl közel kerülnek egymáshoz a látens térben.

---

<!-- @slide Modell összehasonlítás -->
<!-- @slide-theme slate cyan zinc -->
<!-- @set-align left -->
<!-- @set-width 95% -->

## A két SSL-módszer összehasonlítása (tervezési mátrix)

<!-- @gap 1 -->

| Szempont | Modell A · Masked DAE | Modell B · NeuTraL AD |
| --- | --- | --- |
| **SSL paradigma** | Prediktív / rekonstrukciós | Tanulható transzformációs kontrasztív |
| **Indukciós torzítás** | Input-térbeli feature-korreláció | Látens térbeli szemantikai invariancia |
| **Anomáliapontszám** | $\text{MSE}(x, \hat{x})$ | Determinisztikus Kontrasztív Veszteség $S(x)$ |
| **Feature-magyarázat (`FR-19`)** | Közvetlen (top-5 oszlop-reziduum) | Alapból globális; külön érzékenység-analízist igényel |
| **Fő hiperparaméterek** | Maszkolási arány $p$, bottleneck, depth | Transzformációk száma $K$, hőmérséklet $\tau$, latent dim |
| **Fő elméleti kockázat** | Skálaérzékenység, manifolton kívüli pontok | Transzformációk összeomlása / finom pontanomáliák |

<!-- @gap 1 -->

<!-- @callout warning -->
> **Nincs előre kihirdetett győztes:** A rangsort a 2. féléves CIC-IDS2017 kísérletek döntik el.

<!-- @note -->
> **FŐ MONDAT:** Két valóban eltérő elméleti alapú SSL-módszert hasonlítunk össze, előítélet nélkül.
> **MONDD EL:** Pontosan azért érdekes a kísérlet, mert más típusú támadásoknál (pl. volumetrikus DoS vs ritka Web/BruteForce) várhatóan eltérően viselkedik az input-rekonstrukció és a kontrasztív transzformáció.
> **FOGALMAK:** *Point anomaly* = egyedi kiugró pont; *Volumetric shift* = mennyiségi eltolódás (pl. csomagszám).
> **FIGYELJ:** Ne jelentsd ki, hogy a NeuTraL AD „biztosan jobb”.
> **ÁTVEZETÉS:** „Mindkét modell csak annyira megbízható, amennyire tiszta az adathalmaz — nézzük a CIC-IDS2017 ismert hibáit.”
> **VÁRHATÓ KÉRDÉS:** *Hogyan biztosítjátok a fair összehasonlítást?* — Mindkét modell azonos `train_normal` / `val_normal` / `test` felosztáson, azonos skálázóval, azonos több-seedes protokollal és azonos `val_normal` FPR-küszöbszabállyal fut (`BR-09`).

---

<!-- @slide CIC-IDS2017 és hibák -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BC -->
<!-- @set-align left -->

## Adatreprezentáció · CIC-IDS2017 és ismert hibái

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

### Jóváhagyott benchmark (`ADR-002`)

- **Sharafaldin et al. (2018):** 5 nap (~2,83M flow), 80+ jellemző
- Hétfő (`Monday`): tisztán `BENIGN`
- Kedd–péntek: `BENIGN` + 14 támadáscsalád/osztály (DoS, DDoS, PortScan, Brute Force, Web, Botnet, Infiltration)

***

<!-- @bg amber-950/30 -->
<!-- @set-align left -->

### Irodalmi hibák és válaszunk

- **Engelen et al. (2021) / Liu et al. (2022):** >25% TCP „appendix” töredék, hibás `FIN`/`RST`, időablak-zaj
- **Válasz:** javított Engelen-kiadás preferált; nyers CSV-nél szigorú verzió- és minőségjelentés
- `Flow ID`, IP, `Timestamp` tiltva; `Inf` → `NaN`; duplikátum-napló

<!-- @note -->
> **FŐ MONDAT:** A CIC-IDS2017 jóváhagyott, de az Engelen (2021) és Liu (2022) által feltárt hibákat tudatosan kezeljük.
> **MONDD EL:** Ez az egyik legerősebb szakmai pont a védésen: ismerjük a CICFlowMeter TCP FIN appendix hibáját (>25% töredék az eredeti adathalmazban), ezért dokumentáljuk a verziót, és szivárgó IP/Timestamp mezőket sosem adunk a modellnek!
> **FOGALMAK:** *TCP appendix* = idő előtti FIN-zárás miatt keletkező tartalmatlan 2-csomagos töredék flow.
> **FIGYELJ:** A >25% szám az Engelen et al. (2021) cikkből idézett irodalmi tény, nem saját mérés.
> **ÁTVEZETÉS:** „Lássuk, hogyan épül fel a szivárgásmentes felosztás és a validációs küszöbkalibrálás.”
> **VÁRHATÓ KÉRDÉS:** *Miért használjátok mégis a CIC-IDS2017-et, ha hibás?* — Egyrészt jóváhagyott primer benchmark (`ADR-002`), másrészt a javított Engelen-kiadás és a dokumentált minőségjelentés épp a hibák kiküszöbölését biztosítja, miközben az irodalommal összevethető marad.

---

<!-- @slide Split és küszöb -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout A/BC -->
<!-- @set-align left -->

## Szivárgásmentes split és validációs küszöb (`ADR-004`)

***

<!-- @contain -->
<!-- @set-align center -->

```mermaid
flowchart LR
  M[Hétfő BENIGN + blokkok] --> TR[train_normal: 0 támadás]
  M --> VN[val_normal: csak BENIGN]
  TF[Kedd–Péntek kevert] --> TE[test: végső mérés]
  TF --> LO[LOAFO holdout család]
  TR -->|fit scaler/imputer| VN
  TR -->|fit scaler/imputer| TE
```

***

<!-- @bg slate-900/20 -->
<!-- @set-align left -->

- **Hard guard (`FR-07`):** `assert n_attack_in_train == 0`
- **Scaler (`FR-08`):** `fit` kizárólag `train_normal`-on (`RobustScaler` / `log1p + StandardScaler`)
- **Küszöb (`ADR-004`):** $\tau = Q_{1-\alpha}(S(\text{val\_normal}))$, alapértelmezett $\alpha = 1\%$ FPR — **zéró `test`-hangolás**

<!-- @note -->
> **FŐ MONDAT:** Szigorú idő-/nap-tudatos split, skálázó fit csak `train_normal`-on, küszöb csak `val_normal`-ról.
> **MONDD EL:** Kiemelendő kockázat: a hétfői és a kedd–pénteki `BENIGN` forgalom között is lehet eloszláseltolódás (*distribution shift*), ezt a 2. félév M2 fázisában mérjük! A küszöböt FPR-költségvetésből választjuk (pl. 1%), nem találomra.
> **FOGALMAK:** *Threshold leakage* = amikor a teszt eloszlásához igazítjuk a riasztási határt.
> **FIGYELJ:** Véletlen sor-split csak végső tartalék figyelmeztetéssel.
> **ÁTVEZETÉS:** „Ha már rögzítettük a küszöböt, milyen metrikákkal mérjük a két modell teljesítményét?”
> **VÁRHATÓ KÉRDÉS:** *Miért nem a `train_normal`-on számoljátok a küszöböt?* — A tanítóhalmazon a modell túlilleszkedése miatt alacsonyabbak lehetnek a pontszámok, így a küszöb túl szigorú lenne és sok téves riasztást okozna; ezért kell független `val_normal`.

---

<!-- @slide Metrikák és LOAFO -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BC -->
<!-- @set-align left -->

## Kiértékelési protokoll · Kiegyensúlyozatlan adaton

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

### Miért nem Accuracy?

- Ritka támadások (<1%, pl. Infiltration, Web, Heartbleed) mellett a „mindent normálnak jelző” modell is 99% accuracy-t kap
- **Elsődleges rangsor:** **PR-AUC** (érzékeny a ritka pozitív osztályra) + **AUROC**
- **Üzemeltetői nézet:** **TPR @ rögzített FPR** ($0{,}5\%, 1\%, 5\%$) + valós teszt FPR

***

<!-- @bg cyan-950/30 -->
<!-- @set-align left -->

### Általánosítás és erőforrás (`FR-14`, `FR-15`)

- **LOAFO (Leave-One-Attack-Family-Out):** egy támadáscsalád teljesen kimarad a hangolásból, csak a végső jelentésben szerepel
- **Több seed** (pl. 42, 43, 44) átlag + szórás
- **Költség:** wall-clock tanítási/inferencia-idő és csúcs-RAM/VRAM

<!-- @note -->
> **FŐ MONDAT:** PR-AUC, TPR@fixed FPR és LOAFO holdout — az accuracy tiltólistás egyensúlyhiány miatt.
> **MONDD EL:** Az üzemeltető számára az számít, hogy 1% téves riasztási költségkeret mellett a támadások hány százalékát kapjuk el (TPR@1%FPR). A LOAFO méri, mennyire általánosít a modell valóban nem látott támadáscsaládra.
> **FOGALMAK:** *PR-AUC* = Precision-Recall görbe alatti terület. *LOAFO* = egy teljes támadáscsalád kizárása minden fejlesztői döntésből.
> **FIGYELJ:** Nincsenek még mért CIC-eredmények!
> **ÁTVEZETÉS:** „Nézzük meg, hogyan áll össze mindez egy végponttól végpontig futtatható rendszerarchitektúrává.”
> **VÁRHATÓ KÉRDÉS:** *Ha a tanítás normal-only, miért van értelme a LOAFO-nak?* — Bár a modell súlyai nem látnak támadást, a fejlesztő hajlamos lehet architektúrát vagy hiperparamétert hangolni látott teszteredmények alapján; a LOAFO kizár egy teljes támadáscsaládot a fejlesztői visszacsatolásból.

---

<!-- @slide Architektúra -->
<!-- @slide-theme slate cyan zinc -->
<!-- @set-align left -->

## Rendszerarchitektúra (2. féléves PyTorch + Streamlit pipeline)

<!-- @contain -->

```mermaid
flowchart LR
  U[Elemző / Kutató] --> UI[Streamlit MVP UI]
  UI --> CFG[YAML Config + Seed]
  CFG --> ADP[CIC-IDS2017 Adapter]
  ADP --> PRE[Szivárgásmentes Preprocess]
  PRE --> TR[train_normal / val_normal / test]
  TR --> DAE[Masked DAE PyTorch]
  TR --> NEU[NeuTraL AD PyTorch]
  DAE --> CAL[val_normal FPR Küszöb]
  NEU --> CAL
  CAL --> EVAL[PR-AUC / AUROC / LOAFO]
  EVAL --> UI
```

<!-- @note -->
> **FŐ MONDAT:** Mindkét SSL-modell azonos előfeldolgozáson, seeden és validációs kalibráláson osztozik.
> **MONDD EL:** Kövesd végig a diagramot balról jobbra: bemenet → adatadapter → szivárgásmentes preprocess → két párhuzamos PyTorch SSL-ág → közös `val_normal` küszöb → kiértékelő → Streamlit UI.
> **FOGALMAK:** *Adapter* = adathalmaz-specifikus beolvasó modul, amely egységes belső formátumra hoz.
> **FIGYELJ:** Nincs tűzfalszabály-kimenet a diagram végén.
> **ÁTVEZETÉS:** „Milyen konkrét szoftver-stackkel és 4-lépéses UI-val valósítjuk meg ezt a csővezetéket?”
> **VÁRHATÓ KÉRDÉS:** *Mi történik, ha az egyik modell futása közben memóriahiba lép fel?* — A két ág elszigetelt artefaktba ment (`NFR-02`), így a sikeresen lefutott modell és a korábbi checkpointok sértetlenek maradnak.

---

<!-- @slide Stack és UI -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AB -->
<!-- @set-align left -->

## Technológiai stack és elemzői MVP (`ADR-005`)

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

### Szoftver-stack

- **Python 3.11+** + **PyTorch** (mindkét SSL-modellhez)
- `pandas` + `pyarrow` (**Parquet** gyors olvasáshoz)
- `scikit-learn`: **kizárólag** skálázás és metrikák (`IF`/`OCSVM`/`PCA` tiltva)
- `pytest` + `ruff` + YAML config (determinisztikus seed)

***

<!-- @bg cyan-950/30 -->
<!-- @set-align left -->

### Streamlit MVP UI (4 lépés)

1. **Dataset:** CIC verzió + minőségjelentés
2. **Preprocess:** split, 0 támadás ellenőrzés
3. **Run / Compare:** Masked DAE vs NeuTraL AD tábla
4. **Alerts:** szűrhető lista + top-5 reziduum (nincs blokkolás)

<!-- @note -->
> **FŐ MONDAT:** Egységes PyTorch mag + Parquet adatréteg + 4-képernyős passzív Streamlit MVP.
> **MONDD EL:** Ha kérdezik, miért nem FastAPI + React: egyfelhasználós kutatási MVP-hez a Streamlit minimális UI-költséggel ad bemutatható felületet; a CLI+CSV export tartalék marad, ha a UI az ML-mérések rovására menne.
> **FOGALMAK:** *Parquet* = oszlopos bináris formátum, sokkal gyorsabb a CSV-nél nagy flow-tábláknál.
> **FIGYELJ:** `scikit-learn` csak segédeszköz, nem detektor!
> **ÁTVEZETÉS:** „Zárásként nézzük a fő kockázatokat, az SSL-tartaléktervet és a 2. féléves ütemtervet.”
> **VÁRHATÓ KÉRDÉS:** *Van-e már futtatható kódotok?* — Igen, egy minimális szintetikus füstteszt POC (`poc/ssl_smoke.py`) 8/8 zöld `pytest` szerződésteszttel, amely a szivárgásellenes szabályokat és a két PyTorch modellt ellenőrzi — hangsúlyozva, hogy ez nem CIC-benchmark.

---

<!-- @slide Kockázatok és ütemterv -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AB -->
<!-- @set-align left -->

## Kockázatok, SSL-tartalék és 2. féléves ütemterv

***

<!-- @bg amber-950/30 -->
<!-- @set-align left -->

### Fő kockázatok és kezelésük

- **Compute / memória CIC-en:** dokumentált subset + mini-batch; tartalék esetén is **csak SSL** (pl. SCARF / SubTab + ADR)
- **Napok közti drift (`Mon` vs `Tue–Fri`):** eloszlásmérés az M2-ben
- **Címkezaj:** Engelen-kiadás preferálása

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

### 2. féléves mérföldkövek (M1–M6)

- **M1–M2:** CIC-adapter, minőségjelentés, szivárgásmentes split
- **M3–M4:** Masked DAE + NeuTraL AD tanítás, `val_normal` küszöb, LOAFO
- **M5–M6:** Streamlit MVP, `pytest`/`ruff` CI, végső jelentés (`GitHub Projects`)

<!-- @note -->
> **FŐ MONDAT:** Konkrét M1–M6 terv, dokumentált SSL-only tartalékstratégiával a 2. félévre.
> **MONDD EL:** Zárd magabiztosan: a funkcionális specifikáció, az 5 ADR, a két SSL-architektúra és a szivárgásmentes kiértékelési protokoll készen áll a 2. féléves implementációra. Köszönd meg a figyelmet és várd a kérdéseket!
> **FOGALMAK:** *GitHub Projects* = hivatalos feladatkövető táblánk (M1–M6 issue-kkal).
> **FIGYELJ:** Ne ígérj előre mért CIC-számokat a védésen.
> **ÁTVEZETÉS:** „Köszönöm a figyelmet! Örömmel válaszolok a kérdésekre — akár az SSL-modellek matematikájáról, akár a CIC-IDS2017 protokollról.”
> **VÁRHATÓ KÉRDÉS:** *Mi történik, ha az M3-ban túl lassúnak bizonyul a NeuTraL AD?* — Először hiperparaméter-/subset-optimalizálás (kisebb $K$ vagy rejtett dimenzió), végső esetben pedig dokumentált SSL-tartalék (SCARF vagy SubTab) külön ADR-rel és témavezetői jóváhagyással; klasszikus modellre sosem lépünk vissza.
