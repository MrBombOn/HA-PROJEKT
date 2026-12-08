---
title: "Presentation 2 — Kezdeti technikai javaslat (2026-ST-02)"
text-scale: 76%
h1-scale: 84%
h2-scale: 78%
h3-scale: 78%
table-scale: 70%
quote-scale: 78%
math-scale: 82%
---

<!-- @slide 01 Címdia -->
<!-- @slide-theme slate cyan zinc -->
<!-- @set-align center -->
<!-- @set-width 90% -->

<!-- @space -->
<!-- @space -->

# Hálózati anomáliák felismerése
# önfelügyelt gépi tanulással

<!-- @gap 2 -->

![separator](assets/presentation-2/slide-01-separator.svg)

<!-- @gap 2 -->

### Kezdeti technikai javaslat

<!-- @gap 2 -->

Horváth Ádám · `DJLZI4`

**2026-ST-02**

Témavezető: Tamás STORCZ *(projektbrief szerint)*

<!-- @space -->


<!-- @note -->
> **1. ELMONDANDÓ SZÖVEG:** Jó napot kívánok. Horváth Ádám vagyok, a projektem azonosítója 2026-ST-02. A témám a hálózati anomáliák felismerése önfelügyelt gépi tanulással. Ebben az előadásban a kezdeti technikai javaslatomat mutatom be: hogyan készítem elő az adatokat, hogyan tanítom a két modellt, hogyan ellenőrzöm az eredményeket, és hogyan épül fel a tervezett alkalmazás.
> **2. FOGALMAK ÉS RÖVIDÍTÉSEK:** SSL — Self-Supervised Learning — önfelügyelt tanulás
> **3. ÁTVEZETÉS:** Először azt mutatom meg, hogyan jutottam el a funkcionális tervtől a technikai megvalósításig.

---

<!-- @slide 02 Fejlődés -->
<!-- @slide-theme slate cyan zinc -->
<!-- @set-align left -->

## A funkcionális tervtől a technikai megvalósításig

![Négy lépéses fejlődés](assets/presentation-2/slide-02-timeline.svg)

Két önfelügyelt modell összehasonlítása passzív hálózati elemzéshez.

<!-- @note -->
> **1. ELMONDANDÓ SZÖVEG:** Az első prezentációmban a problémát, a célokat és a funkciókat mutattam be. A témavezetői visszajelzés után a projekt kizárólag önfelügyelt módszerekre szűkült. Ezután modelleket, adatokat és technológiákat választottam. Most a részletes megvalósítási és kiértékelési tervet mutatom be. A CIC-IDS2017-et én választottam primer benchmarknak; ez nem témavezetői jóváhagyásként szerepel.
> **2. FOGALMAK ÉS RÖVIDÍTÉSEK:** SSL — Self-Supervised Learning — önfelügyelt tanulás · Isolation Forest — klasszikus fa-alapú detektor, kizárva
> **3. ÁTVEZETÉS:** Nézzük, hogyan kapcsolódnak a követelmények a tervezett megoldásokhoz.

---

<!-- @slide 03 Követelmények -->
<!-- @slide-theme slate cyan zinc -->
<!-- @set-align left -->

## Követelmények és megvalósításuk

| Követelmény | Tervezett megoldás |
| --- | --- |
| **Funkcionális** | |
| Adatfeldolgozás | Automatikus ellenőrzés és tisztítás |
| Anomáliafelismerés | Két önfelügyelt modell |
| Összehasonlítás | Egységes mérési módszer |
| **Nem-funkcionális** | |
| Megbízhatóság | Automatizált tesztek és adatellenőrzés |
| Reprodukálhatóság | Mentett konfigurációk |
| Erőforrás-hatékonyság | Kötegelt adatfeldolgozás |

Eredmények bemutatása és exportja a tervezett felületen.

<!-- @note -->
> **1. ELMONDANDÓ SZÖVEG:** A funkcionális oldalon automatikus adatellenőrzést és tisztítást tervezek, két önfelügyelt modellel végzek anomáliafelismerést, és egységes mérési módszerrel hasonlítom össze őket. A nem-funkcionális oldalon automatizált tesztekkel növeltem a megbízhatóságot, mentett konfigurációkkal a reprodukálhatóságot, és kötegelt feldolgozással az erőforrás-hatékonyságot. Az eredményeket a felületen mutatom be és exportálom.
> **2. FOGALMAK ÉS RÖVIDÍTÉSEK:** UI — User Interface — felhasználói felület · POC — Proof of Concept — működési elvet igazoló prototípus
> **3. ÁTVEZETÉS:** Most az adathalmazt és az előfeldolgozást mutatom meg.

---

<!-- @slide 04 Adathalmaz -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BB/BB/CC/CC collapse -->
<!-- @set-align left -->

## Adathalmaz és előfeldolgozás

***

<!-- @contain -->
<!-- @set-align center -->

<!-- @scale 88% -->

| Időtartam (µs) | Csomagok | Bájtok | Címke |
| --- | --- | --- | --- |
| 120 000 | 10 | 850 | <span style="color:#86EFAC">Normál</span> |
| 155 000 | 12 | 1 020 | <span style="color:#86EFAC">Normál</span> |
| 80 000 | 950 | 85 000 | <span style="color:#FCA5A5">Támadás</span> |

***

<!-- @scale 92% -->

![Előfeldolgozási lépések](assets/presentation-2/slide-04-pipeline.svg)

<!-- @note -->
> **1. ELMONDANDÓ SZÖVEG:** Primer adathalmaznak a CIC-IDS2017-et választottam. Egy hálózati flow egy kapcsolat összefoglalója: időtartam, csomagszám, bájtmennyiség. A táblázatban egyszerűsített példasorokat mutatok. A címke a felosztáshoz és a kiértékeléshez kell, de nem kerül a modell bemenetébe. Az érvénytelen és duplikált sorokat tisztítom. A halmazokat szétválasztom, a RobustScaler paramétereit pedig csak a normális tanítóadatokon illesztem.
> **2. FOGALMAK ÉS RÖVIDÍTÉSEK:** CIC-IDS2017 — nyilvános hálózati forgalmi adathalmaz · RobustScaler — medián és IQR alapú skálázó
> **3. ÁTVEZETÉS:** Nézzük, mit jelent az önfelügyelt tanulás ebben a projektben.

---

<!-- @slide 05 SSL -->
<!-- @slide-theme slate cyan zinc -->
<!-- @set-align left -->

## Önfelügyelt tanulás a projektben

<!-- @scale 88% -->

![SSL elágazás](assets/presentation-2/slide-05-ssl-branch.svg)

<!-- @note -->
> **1. ELMONDANDÓ SZÖVEG:** Az önfelügyelt tanulásban a tanulási feladatot magából az adatból képezem. A modell normális forgalmi mintákból tanul. A címkéket a normál tanító- és validációs minták kiválasztásához, valamint a végső kiértékeléshez használom, de a SSL célfüggvénye nem a támadási címke megjósolása. Két különböző módszert hasonlítok össze: a Masked DAE helyreállítással, a NeuTraL AD összehasonlítással tanul.
> **2. FOGALMAK ÉS RÖVIDÍTÉSEK:** SSL — Self-Supervised Learning — önfelügyelt tanulás · DAE — Denoising Autoencoder — zajmentesítő autoenkóder
> **3. ÁTVEZETÉS:** Az első módszer a Masked Denoising Autoencoder felépítése.

---

<!-- @slide 06 Masked DAE felépítés -->
<!-- @slide-theme slate cyan zinc -->
<!-- @set-align left -->

## Masked Denoising Autoencoder – Felépítés

*Maszkolt, zajmentesítő autoenkóder*

<!-- @scale 90% -->

![Masked DAE háló](assets/presentation-2/slide-06-dae-architecture.svg)

<!-- @note -->
> **1. ELMONDANDÓ SZÖVEG:** A Masked DAE egy maszkolt, zajmentesítő autoenkóder. A dián a működési elvet mutatom: a bemenet egy része maszkolt, az enkóder tömör belső reprezentációt készít, a dekóder pedig helyreállítja az eredeti adatokat. A helyreállítási hibából anomáliapontszámot számolok. A neuronok száma a dián csak az elvet szemlélteti, nem a végleges hiperparamétereket.
> **2. FOGALMAK ÉS RÖVIDÍTÉSEK:** DAE — Denoising Autoencoder — zajmentesítő autoenkóder · Masked DAE — Masked Denoising Autoencoder — maszkolt zajmentesítő autoenkóder
> **3. ÁTVEZETÉS:** Nézzük ugyanezt számpéldával.

---

<!-- @slide 07 Masked DAE működés -->
<!-- @slide-theme slate cyan zinc -->
<!-- @set-align left -->

## Masked DAE – Működés számpéldával

*Tanulás az adatok helyreállításával*

<!-- @scale 86% -->

![DAE számpélda MSE=2](assets/presentation-2/slide-07-dae-numeric.svg)

<!-- @note -->
> **1. ELMONDANDÓ SZÖVEG:** Egy számpéldán mutatom be a tanítást. A cél a tiszta eredeti vektor. A bemenetet maszkolom, majd a modell helyreállítja. A helyreállítási hibát átlagos négyzetes hibával számolom; ebben a példában az MSE értéke 2. Tanításkor rontott a bemenet és tiszta a cél. Következtetéskor teljes, tiszta bemenetet adok, és a helyreállítási hibából kapom a pontszámot. A kérdésjel a dián vizuális jelölés; a modell valójában számokat kap.
> **2. FOGALMAK ÉS RÖVIDÍTÉSEK:** MSE — Mean Squared Error — átlagos négyzetes hiba · DAE — Denoising Autoencoder — zajmentesítő autoenkóder
> **3. ÁTVEZETÉS:** A második módszer a NeuTraL AD felépítése.

---

<!-- @slide 08 NeuTraL felépítés -->
<!-- @slide-theme slate cyan zinc -->
<!-- @set-align left -->

## NeuTraL AD – Felépítés

*Neural Transformation Learning for Anomaly Detection*

<!-- @scale 90% -->

![NeuTraL AD elágazás](assets/presentation-2/slide-08-neutral-branch.svg)

<!-- @note -->
> **1. ELMONDANDÓ SZÖVEG:** A NeuTraL AD az eredeti adatból több tanult átalakítást készít. Az eredeti és az átalakított változatok ugyanazon a közös kódolón mennek át. A modell a belső reprezentációkat hasonlítja össze. Ez nem helyreállító autoenkóder, és nem támadáscímkéken tanuló osztályozó. A szokatlan minták magasabb pontszámot kaphatnak.
> **2. FOGALMAK ÉS RÖVIDÍTÉSEK:** NeuTraL AD — Neural Transformation Learning for Anomaly Detection — neurális átalakítás-tanulás anomáliadetektáláshoz · DCL — Deterministic Contrastive Loss — determinisztikus kontrasztív veszteség
> **3. ÁTVEZETÉS:** Nézzük a működést egy számpéldán.

---

<!-- @slide 09 NeuTraL működés -->
<!-- @slide-theme slate cyan zinc -->
<!-- @set-align left -->

## NeuTraL AD – Működés példával

*Tanulás az adatok összehasonlításával*

![NeuTraL számpélda](assets/presentation-2/slide-09-neutral-numeric.svg)

<!-- @note -->
> **1. ELMONDANDÓ SZÖVEG:** Egy számpéldán mutatom be az összehasonlítást. Az eredeti flow-adatból átalakított változatokat készítek, majd a közös kódolóval összevetem őket. A dián látható alacsony és magas pontszám két különböző esemény lehetséges kimenete; nem a megjelenített vektorokból számoltam őket. A részletes hasonlósági magyarázat a tananyagban van.
> **2. FOGALMAK ÉS RÖVIDÍTÉSEK:** NeuTraL AD — Neural Transformation Learning for Anomaly Detection — neurális átalakítás-tanulás anomáliadetektáláshoz · DCL — Deterministic Contrastive Loss — determinisztikus kontrasztív veszteség
> **3. ÁTVEZETÉS:** Most a két modell összehasonlítását és a kiértékelést mutatom meg.

---

<!-- @slide 10 Összehasonlítás -->
<!-- @slide-theme slate cyan zinc -->
<!-- @set-align left -->

## Modellek összehasonlítása és kiértékelése

![Kiértékelési folyamat](assets/presentation-2/slide-10-evaluation.svg)

Modellenként külön küszöbérték, közös mérési módszertan.

<!-- @note -->
> **1. ELMONDANDÓ SZÖVEG:** Mindkét modellt a tanítóhalmazon tanítom, a validációs halmazon kalibrálom a küszöböt, és a független teszthalmazon értékelem. A Recall azt mutatja, mennyi támadást ismerek fel. Az FPR azt, mennyi normális eseményt jelölök meg tévesen; a nevező a tényleges normál minták száma. Az AUROC és az AP a szeparációt és a rangsorolást méri; az AP nem azonos a trapéz PR-AUC-val. A teljesítmény az időt és az erőforrást nézi. Modellenként külön küszöböt használok, de közös a mérési módszertan.
> **2. FOGALMAK ÉS RÖVIDÍTÉSEK:** TPR — True Positive Rate — valódi pozitív arány · FPR — False Positive Rate — téves pozitív arány · AUROC — Area Under the ROC Curve — az ROC-görbe alatti terület · AP — Average Precision — a precision–recall kapcsolat összefoglaló mérőszáma
> **3. ÁTVEZETÉS:** Nézzük az alkalmazás technikai rétegeit.

---

<!-- @slide 11 Rétegek -->
<!-- @slide-theme slate cyan zinc -->
<!-- @set-align left -->

## Az alkalmazás technikai felépítése

![Három réteg](assets/presentation-2/slide-11-layers.svg)

Elkülönített, önállóan fejleszthető és tesztelhető rétegek. · Python · GitHub · pytest

<!-- @note -->
> **1. ELMONDANDÓ SZÖVEG:** Három rétegre bontom az alkalmazást. Az adatkezelési réteg betölti, ellenőrzi, tisztítja és skálázza az adatot. A gépi tanulási réteg tanít, felismer és kiértékel. A megjelenítési réteg az eredményeket, a szűrést és az exportot adja. A rétegek elkülönítettek, ezért külön fejleszthetők és tesztelhetők.
> **2. FOGALMAK ÉS RÖVIDÍTÉSEK:** UI — User Interface — felhasználói felület · pytest — automatizált tesztkeretrendszer
> **3. ÁTVEZETÉS:** Most a moduláris rendszerarchitektúrát mutatom meg.

---

<!-- @slide 12 Architektúra -->
<!-- @slide-theme slate cyan zinc -->
<!-- @set-align left -->

## Rendszerarchitektúra

*Tervezett*

![Rendszerarchitektúra](assets/presentation-2/slide-12-architecture.svg)

<!-- @note -->
> **1. ELMONDANDÓ SZÖVEG:** A tervezett architektúrában a hálózati adatok CSV vagy Parquet formában érkeznek. Az adatfeldolgozó modul pandas, NumPy és RobustScaler eszközökkel dolgozik. Ezután párhuzamosan futhat a Masked DAE és a NeuTraL AD PyTorchban. A kiértékelési modul a pontszámokat, küszöböket és metrikákat kezeli, végül a Streamlit felület jeleníti meg az eredményeket. Ez tervezett felépítés.
> **2. FOGALMAK ÉS RÖVIDÍTÉSEK:** UI — User Interface — felhasználói felület · PyTorch — mélytanuló keretrendszer
> **3. ÁTVEZETÉS:** Nézzük a technológiai döntéseket.

---

<!-- @slide 13 Technológiák -->
<!-- @slide-theme slate cyan zinc -->
<!-- @set-align left -->

## Technológiai döntések

| Technológia | Feladata és előnye |
| --- | --- |
| **Python** | Egységes fejlesztési környezet |
| **pandas / NumPy** | Hatékony adatfeldolgozás |
| **PyTorch** | Egyedi neurális hálózatok |
| **scikit-learn** | Skálázás és kiértékelés |
| **Parquet** | Hatékony adattárolás |
| **Streamlit** | Egyszerű elemzőfelület |
| **pytest** | Automatizált tesztelés |
| **GitHub** | Verziókezelés és dokumentáció |

Adatfeldolgozás → Modellek → Kiértékelés → Felület

<!-- @note -->
> **1. ELMONDANDÓ SZÖVEG:** A Pythont az egységes fejlesztés miatt választottam. A pandas és a NumPy az adatfeldolgozáshoz kell. A PyTorch az egyedi neurális modellekhez. A scikit-learn csak skálázásra és metrikákra szolgál, nem klasszikus anomáliadetektorokra. A Parquet hatékony tárolást ad. A Streamlit gyors elemzőfelületet, a pytest automatikus teszteket, a GitHub pedig verziókezelést biztosít.
> **2. FOGALMAK ÉS RÖVIDÍTÉSEK:** UI — User Interface — felhasználói felület · pytest — automatizált tesztkeretrendszer
> **3. ÁTVEZETÉS:** Mutatom a tervezett felhasználói felület négy képernyőjét.

---

<!-- @slide 14 Felület -->
<!-- @slide-theme slate cyan zinc -->
<!-- @set-align left -->

## Az alkalmazás felületi terve

<!-- @scale 82% -->

![Négy képernyős felületi vázlat](assets/presentation-2/slide-14-ui-wireframes.svg)

Tervezett felhasználói felület · Streamlit

<!-- @note -->
> **1. ELMONDANDÓ SZÖVEG:** A tervezett felületen négy fő nézetet készítek. Az adathalmaz nézeten töltöm be és előnézem az adatot. Az előfeldolgozás nézeten követem a tisztítást, a felosztást és a skálázást. A modellek nézeten futtatom és összehasonlítom a Masked DAE-t és a NeuTraL AD-t. Az anomáliák nézeten szűröm a listát és exportálom az eredményeket. Ez tervezett felület; az alkalmazás a 2. félévben készül el.
> **2. FOGALMAK ÉS RÖVIDÍTÉSEK:** UI — User Interface — felhasználói felület · Streamlit — gyors Python felületkészítő
> **3. ÁTVEZETÉS:** Nézzük a második féléves megvalósítás lépéseit.

---

<!-- @slide 15 Megvalósítás -->
<!-- @slide-theme slate cyan zinc -->
<!-- @set-align left -->

## A megvalósítás lépései

*Második féléves terv*

![Négy mérföldkő](assets/presentation-2/slide-15-roadmap.svg)

<!-- @note -->
> **1. ELMONDANDÓ SZÖVEG:** A második félévben négy nagy lépésben dolgozom. Először előkészítem az adatokat. Ezután megvalósítom és betanítom a két modellt. Harmadikként elvégzem a tudományos kiértékelést. Végül véglegesítem az alkalmazást, az integrációt és a dokumentációt. Pontos naptári határidőket most nem találok ki; a részletes M1–M6 ütemterv a roadmap dokumentumban van.
> **2. FOGALMAK ÉS RÖVIDÍTÉSEK:** POC — Proof of Concept — működési elvet igazoló prototípus
> **3. ÁTVEZETÉS:** Zárásként a kockázatokat és a projekt célját foglalom össze.

---

<!-- @slide 16 Kockázatok -->
<!-- @slide-theme slate cyan zinc -->
<!-- @set-align left -->

## Kockázatok és összefoglalás

<!-- @scale 88% -->

![Kockázatok és kezelésük](assets/presentation-2/slide-16-risks.svg)

<!-- @bg cyan-950/30 -->
<!-- @set-align center -->

### A projekt végső célja

Egy működő hálózati anomáliafelismerő alkalmazás, két önfelügyelt modell tudományos összehasonlításával.

<!-- @gap 1 -->

**Köszönöm a figyelmet!**

<!-- @note -->
> **1. ELMONDANDÓ SZÖVEG:** A fő kockázatokat már a tervben kezelem: az adatminőséget ellenőrzéssel, a szivárgást elkülönített halmazokkal, a téves riasztásokat validációs küszöbbel, az erőforrásigényt méréssel, az ismeretlen támadásokat pedig általánosítási vizsgálattal. A projektem célja egy működő hálózati anomáliafelismerő alkalmazás, két önfelügyelt modell tudományos összehasonlításával. Győztest nem hirdetek előre. Köszönöm a figyelmet.
> **2. FOGALMAK ÉS RÖVIDÍTÉSEK:** FPR — False Positive Rate — téves pozitív arány · SSL — Self-Supervised Learning — önfelügyelt tanulás
> **3. ÁTVEZETÉS:** Várom a kérdéseket.
