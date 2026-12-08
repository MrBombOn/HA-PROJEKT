---
title: "Presentation 2 — Kezdeti technikai javaslat (2026-ST-02)"
---

<!-- @slide 01 Címdia -->
<!-- @contain -->

![Dia 01](assets/presentation-2/full/slide-01.svg)

<!-- @note -->
> **1. ELMONDANDÓ SZÖVEG:** Jó napot kívánok. Horváth Ádám vagyok, a projektem azonosítója 2026-ST-02. A témám a hálózati anomáliák felismerése önfelügyelt gépi tanulással. Ebben az előadásban a kezdeti technikai javaslatomat mutatom be: hogyan készítem elő az adatokat, hogyan tanítom a két modellt, hogyan ellenőrzöm az eredményeket, és hogyan épül fel a tervezett alkalmazás.
> **2. FOGALMAK ÉS RÖVIDÍTÉSEK:** SSL — Self-Supervised Learning — önfelügyelt tanulás
> **3. ÁTVEZETÉS:** Először azt mutatom meg, hogyan jutottam el a funkcionális tervtől a technikai megvalósításig.

---

<!-- @slide 02 Fejlődés -->
<!-- @contain -->

![Dia 02](assets/presentation-2/full/slide-02.svg)

<!-- @note -->
> **1. ELMONDANDÓ SZÖVEG:** Az első prezentációmban a problémát, a célokat és a funkciókat mutattam be. A témavezetői visszajelzés után a projekt kizárólag önfelügyelt módszerekre szűkült. Ezután modelleket, adatokat és technológiákat választottam. Most a részletes megvalósítási és kiértékelési tervet mutatom be. A CIC-IDS2017-et én választottam primer benchmarknak; ez nem témavezetői jóváhagyásként szerepel.
> **2. FOGALMAK ÉS RÖVIDÍTÉSEK:** SSL — Self-Supervised Learning — önfelügyelt tanulás · Isolation Forest — klasszikus fa-alapú detektor, kizárva
> **3. ÁTVEZETÉS:** Nézzük, hogyan kapcsolódnak a követelmények a tervezett megoldásokhoz.

---

<!-- @slide 03 Követelmények -->
<!-- @contain -->

![Dia 03](assets/presentation-2/full/slide-03.svg)

<!-- @note -->
> **1. ELMONDANDÓ SZÖVEG:** A funkcionális oldalon automatikus adatellenőrzést és tisztítást tervezek, két önfelügyelt modellel végzek anomáliafelismerést, és egységes mérési módszerrel hasonlítom össze őket. A nem-funkcionális oldalon automatizált tesztekkel növeltem a megbízhatóságot, mentett konfigurációkkal a reprodukálhatóságot, és kötegelt feldolgozással az erőforrás-hatékonyságot. Az eredményeket a felületen mutatom be és exportálom.
> **2. FOGALMAK ÉS RÖVIDÍTÉSEK:** UI — User Interface — felhasználói felület · POC — Proof of Concept — működési elvet igazoló prototípus
> **3. ÁTVEZETÉS:** Most az adathalmazt és az előfeldolgozást mutatom meg.

---

<!-- @slide 04 Adathalmaz -->
<!-- @contain -->

![Dia 04](assets/presentation-2/full/slide-04.svg)

<!-- @note -->
> **1. ELMONDANDÓ SZÖVEG:** Primer adathalmaznak a CIC-IDS2017-et választottam. Egy hálózati flow egy kapcsolat összefoglalója: időtartam, csomagszám, bájtmennyiség. A táblázatban egyszerűsített példasorokat mutatok. A címke a felosztáshoz és a kiértékeléshez kell, de nem kerül a modell bemenetébe. Az érvénytelen és duplikált sorokat tisztítom. A halmazokat szétválasztom, a RobustScaler paramétereit pedig csak a normális tanítóadatokon illesztem.
> **2. FOGALMAK ÉS RÖVIDÍTÉSEK:** CIC-IDS2017 — nyilvános hálózati forgalmi adathalmaz · RobustScaler — medián és IQR alapú skálázó
> **3. ÁTVEZETÉS:** Nézzük, mit jelent az önfelügyelt tanulás ebben a projektben.

---

<!-- @slide 05 SSL -->
<!-- @contain -->

![Dia 05](assets/presentation-2/full/slide-05.svg)

<!-- @note -->
> **1. ELMONDANDÓ SZÖVEG:** Az önfelügyelt tanulásban a tanulási feladatot magából az adatból képezem. A modell normális forgalmi mintákból tanul. A címkéket a normál tanító- és validációs minták kiválasztásához, valamint a végső kiértékeléshez használom, de az SSL célfüggvénye nem a támadási címke megjósolása. Két különböző módszert hasonlítok össze: a Masked DAE helyreállítással, a NeuTraL AD összehasonlítással tanul.
> **2. FOGALMAK ÉS RÖVIDÍTÉSEK:** SSL — Self-Supervised Learning — önfelügyelt tanulás · DAE — Denoising Autoencoder — zajmentesítő autoenkóder
> **3. ÁTVEZETÉS:** Az első módszer a Masked Denoising Autoencoder felépítése.

---

<!-- @slide 06 Masked DAE felépítés -->
<!-- @contain -->

![Dia 06](assets/presentation-2/full/slide-06.svg)

<!-- @note -->
> **1. ELMONDANDÓ SZÖVEG:** A Masked DAE egy maszkolt, zajmentesítő autoenkóder. A dián a működési elvet mutatom: a bemenet egy része maszkolt, az enkóder tömör belső reprezentációt készít, a dekóder pedig helyreállítja az eredeti adatokat. A helyreállítási hibából anomáliapontszámot számolok. A neuronok száma a dián csak az elvet szemlélteti, nem a végleges hiperparamétereket.
> **2. FOGALMAK ÉS RÖVIDÍTÉSEK:** DAE — Denoising Autoencoder — zajmentesítő autoenkóder · Masked DAE — Masked Denoising Autoencoder — maszkolt zajmentesítő autoenkóder
> **3. ÁTVEZETÉS:** Nézzük ugyanezt számpéldával.

---

<!-- @slide 07 Masked DAE működés -->
<!-- @contain -->

![Dia 07](assets/presentation-2/full/slide-07.svg)

<!-- @note -->
> **1. ELMONDANDÓ SZÖVEG:** Egy számpéldán mutatom be a tanítást. A cél a tiszta eredeti vektor. A bemenetet maszkolom, majd a modell helyreállítja. A helyreállítási hibát átlagos négyzetes hibával számolom; ebben a példában az MSE értéke 2. Tanításkor rontott a bemenet és tiszta a cél. Kiértékeléskor teljes, tiszta bemenetet adok, és a helyreállítási hibából kapom a pontszámot. A kérdésjel a dián vizuális jelölés; a modell valójában számokat kap.
> **2. FOGALMAK ÉS RÖVIDÍTÉSEK:** MSE — Mean Squared Error — átlagos négyzetes hiba · DAE — Denoising Autoencoder — zajmentesítő autoenkóder
> **3. ÁTVEZETÉS:** A második módszer a NeuTraL AD felépítése.

---

<!-- @slide 08 NeuTraL felépítés -->
<!-- @contain -->

![Dia 08](assets/presentation-2/full/slide-08.svg)

<!-- @note -->
> **1. ELMONDANDÓ SZÖVEG:** A NeuTraL AD az eredeti adatból több tanult átalakítást készít. Az eredeti és az átalakított változatok ugyanazon a közös kódolón mennek át. A modell a belső reprezentációkat hasonlítja össze. Ez nem helyreállító autoenkóder, és nem támadáscímkéken tanuló osztályozó. A szokatlan minták magasabb pontszámot kaphatnak.
> **2. FOGALMAK ÉS RÖVIDÍTÉSEK:** NeuTraL AD — Neural Transformation Learning for Anomaly Detection — neurális átalakítás-tanulás anomáliadetektáláshoz · DCL — Deterministic Contrastive Loss — determinisztikus kontrasztív veszteség
> **3. ÁTVEZETÉS:** Nézzük a működést egy számpéldán.

---

<!-- @slide 09 NeuTraL működés -->
<!-- @contain -->

![Dia 09](assets/presentation-2/full/slide-09.svg)

<!-- @note -->
> **1. ELMONDANDÓ SZÖVEG:** Egy számpéldán mutatom be az összehasonlítást. Az eredeti flow-adatból átalakított változatokat készítek, majd a közös kódolóval összevetem őket. A dián látható alacsony és magas pontszám két különböző esemény lehetséges kimenete; nem a megjelenített vektorokból számoltam őket. A hasonlósági viszonyokat a közös kódoló reprezentációin vizsgálom.
> **2. FOGALMAK ÉS RÖVIDÍTÉSEK:** NeuTraL AD — Neural Transformation Learning for Anomaly Detection — neurális átalakítás-tanulás anomáliadetektáláshoz · DCL — Deterministic Contrastive Loss — determinisztikus kontrasztív veszteség
> **3. ÁTVEZETÉS:** Most a két modell összehasonlítását és a kiértékelést mutatom meg.

---

<!-- @slide 10 Összehasonlítás -->
<!-- @contain -->

![Dia 10](assets/presentation-2/full/slide-10.svg)

<!-- @note -->
> **1. ELMONDANDÓ SZÖVEG:** Mindkét modellt a tanítóhalmazon tanítom, a validációs halmazon kalibrálom a küszöböt, és a független teszthalmazon értékelem. A Recall azt mutatja, mennyi támadást ismerek fel. Az FPR azt, mennyi normális eseményt jelölök meg tévesen; a nevező a tényleges normál minták száma. Az AUROC és az AP a szeparációt és a rangsorolást méri; az AP nem azonos a trapéz PR-AUC-val. A teljesítmény az időt és az erőforrást nézi. Modellenként külön küszöböt használok, de közös a mérési módszertan.
> **2. FOGALMAK ÉS RÖVIDÍTÉSEK:** TPR — True Positive Rate — valódi pozitív arány · FPR — False Positive Rate — téves pozitív arány · AUROC — Area Under the ROC Curve — az ROC-görbe alatti terület · AP — Average Precision — a precision–recall kapcsolat összefoglaló mérőszáma
> **3. ÁTVEZETÉS:** Nézzük az alkalmazás technikai rétegeit.

---

<!-- @slide 11 Rétegek -->
<!-- @contain -->

![Dia 11](assets/presentation-2/full/slide-11.svg)

<!-- @note -->
> **1. ELMONDANDÓ SZÖVEG:** Három rétegre bontom az alkalmazást. Az adatkezelési réteg betölti, ellenőrzi, tisztítja és skálázza az adatot. A gépi tanulási réteg tanít, felismer és kiértékel. A megjelenítési réteg az eredményeket, a szűrést és az exportot adja. A rétegek elkülönítettek, ezért külön fejleszthetők és tesztelhetők.
> **2. FOGALMAK ÉS RÖVIDÍTÉSEK:** UI — User Interface — felhasználói felület · pytest — automatizált tesztkeretrendszer
> **3. ÁTVEZETÉS:** Most a moduláris rendszerarchitektúrát mutatom meg.

---

<!-- @slide 12 Architektúra -->
<!-- @contain -->

![Dia 12](assets/presentation-2/full/slide-12.svg)

<!-- @note -->
> **1. ELMONDANDÓ SZÖVEG:** A tervezett architektúrában a hálózati adatok CSV vagy Parquet formában érkeznek. Az adatfeldolgozó modul pandas, NumPy és RobustScaler eszközökkel dolgozik. Ezután párhuzamosan futhat a Masked DAE és a NeuTraL AD PyTorchban. A kiértékelési modul a pontszámokat, küszöböket és metrikákat kezeli, végül a Streamlit felület jeleníti meg az eredményeket. Ez tervezett felépítés.
> **2. FOGALMAK ÉS RÖVIDÍTÉSEK:** UI — User Interface — felhasználói felület · PyTorch — mélytanuló keretrendszer
> **3. ÁTVEZETÉS:** Nézzük a technológiai döntéseket.

---

<!-- @slide 13 Technológiák -->
<!-- @contain -->

![Dia 13](assets/presentation-2/full/slide-13.svg)

<!-- @note -->
> **1. ELMONDANDÓ SZÖVEG:** A Pythont az egységes fejlesztés miatt választottam. A pandas és a NumPy az adatfeldolgozáshoz kell. A PyTorch az egyedi neurális modellekhez. A scikit-learn csak skálázásra és metrikákra szolgál, nem klasszikus anomáliadetektorokra. A Parquet hatékony tárolást ad. A Streamlit gyors elemzőfelületet, a pytest automatikus teszteket, a GitHub pedig verziókezelést biztosít.
> **2. FOGALMAK ÉS RÖVIDÍTÉSEK:** UI — User Interface — felhasználói felület · pytest — automatizált tesztkeretrendszer
> **3. ÁTVEZETÉS:** Mutatom a tervezett felhasználói felület négy képernyőjét.

---

<!-- @slide 14 Felület -->
<!-- @contain -->

![Dia 14](assets/presentation-2/full/slide-14.svg)

<!-- @note -->
> **1. ELMONDANDÓ SZÖVEG:** A tervezett felületen négy fő nézetet készítek. Az adathalmaz nézeten töltöm be és előnézem az adatot. Az előfeldolgozás nézeten követem a tisztítást, a felosztást és a skálázást. A modellek nézeten futtatom és összehasonlítom a Masked DAE-t és a NeuTraL AD-t. Az anomáliák nézeten szűröm a listát és exportálom az eredményeket. Ez tervezett felület; az alkalmazás a 2. félévben készül el.
> **2. FOGALMAK ÉS RÖVIDÍTÉSEK:** UI — User Interface — felhasználói felület · Streamlit — gyors Python felületkészítő
> **3. ÁTVEZETÉS:** Nézzük a második féléves megvalósítás lépéseit.

---

<!-- @slide 15 Megvalósítás -->
<!-- @contain -->

![Dia 15](assets/presentation-2/full/slide-15.svg)

<!-- @note -->
> **1. ELMONDANDÓ SZÖVEG:** A második félévben négy nagy lépésben dolgozom. Először előkészítem az adatokat. Ezután megvalósítom és betanítom a két modellt. Harmadikként elvégzem a tudományos kiértékelést. Végül véglegesítem az alkalmazást, az integrációt és a dokumentációt. A részletes M1–M6 ütemterv a projekt roadmapjében szerepel.
> **2. FOGALMAK ÉS RÖVIDÍTÉSEK:** POC — Proof of Concept — működési elvet igazoló prototípus
> **3. ÁTVEZETÉS:** Zárásként a kockázatokat és a projekt célját foglalom össze.

---

<!-- @slide 16 Kockázatok -->
<!-- @contain -->

![Dia 16](assets/presentation-2/full/slide-16.svg)

<!-- @note -->
> **1. ELMONDANDÓ SZÖVEG:** A fő kockázatokat már a tervben kezelem: az adatminőséget ellenőrzéssel, a szivárgást elkülönített halmazokkal, a téves riasztásokat validációs küszöbbel, az erőforrásigényt méréssel, az ismeretlen támadásokat pedig általánosítási vizsgálattal. A projektem célja egy működő hálózati anomáliafelismerő alkalmazás, két önfelügyelt modell tudományos összehasonlításával. Győztest nem hirdetek előre. Köszönöm a figyelmet.
> **2. FOGALMAK ÉS RÖVIDÍTÉSEK:** FPR — False Positive Rate — téves pozitív arány · SSL — Self-Supervised Learning — önfelügyelt tanulás
> **3. ÁTVEZETÉS:** Várom a kérdéseket.
