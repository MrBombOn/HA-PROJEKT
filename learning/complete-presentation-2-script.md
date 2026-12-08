# Presentation 2 — Teljes elmondandó szöveg (egyes szám első személy)

> Telefonos rövid jegyzet: [`presentation-2-notes.md`](presentation-2-notes.md)  
> Mélyebb tananyag: [`presentation-2-training.md`](presentation-2-training.md)

---

## A) Teljes beszéd (16 rész)

### 01. Címdia
Jó napot kívánok. Horváth Ádám vagyok, a projektem azonosítója 2026-ST-02. A témám a hálózati anomáliák felismerése önfelügyelt gépi tanulással. Ebben az előadásban a kezdeti technikai javaslatomat mutatom be: hogyan készítem elő az adatokat, hogyan tanítom a két modellt, hogyan ellenőrzöm az eredményeket, és hogyan épül fel a tervezett alkalmazás.

### 02. A funkcionális tervtől a technikai megvalósításig
Az első prezentációmban a problémát, a célokat és a funkciókat mutattam be. A témavezetői visszajelzés után a projekt kizárólag önfelügyelt módszerekre szűkült. Ezután modelleket, adatokat és technológiákat választottam. Most a részletes megvalósítási és kiértékelési tervet mutatom be. A CIC-IDS2017-et én választottam primer benchmarknak; ez nem témavezetői jóváhagyásként szerepel.

### 03. Követelmények és megvalósításuk
A funkcionális oldalon automatikus adatellenőrzést és tisztítást tervezek, két önfelügyelt modellel végzek anomáliafelismerést, és egységes mérési módszerrel hasonlítom össze őket. A nem-funkcionális oldalon automatizált tesztekkel növeltem a megbízhatóságot, mentett konfigurációkkal a reprodukálhatóságot, és kötegelt feldolgozással az erőforrás-hatékonyságot. Az eredményeket a felületen mutatom be és exportálom.

### 04. Adathalmaz és előfeldolgozás
Primer adathalmaznak a CIC-IDS2017-et választottam. Egy hálózati flow egy kapcsolat összefoglalója: időtartam, csomagszám, bájtmennyiség. A táblázatban egyszerűsített példasorokat mutatok. A címke a felosztáshoz és a kiértékeléshez kell, de nem kerül a modell bemenetébe. Az érvénytelen és duplikált sorokat tisztítom. A halmazokat szétválasztom, a RobustScaler paramétereit pedig csak a normális tanítóadatokon illesztem.

### 05. Önfelügyelt tanulás a projektben
Az önfelügyelt tanulásban a tanulási feladatot magából az adatból képezem. A modell normális forgalmi mintákból tanul. A címkéket a normál tanító- és validációs minták kiválasztásához, valamint a végső kiértékeléshez használom, de a SSL célfüggvénye nem a támadási címke megjósolása. Két különböző módszert hasonlítok össze: a Masked DAE helyreállítással, a NeuTraL AD összehasonlítással tanul.

### 06. Masked Denoising Autoencoder – Felépítés
A Masked DAE egy maszkolt, zajmentesítő autoenkóder. A dián a működési elvet mutatom: a bemenet egy része maszkolt, az enkóder tömör belső reprezentációt készít, a dekóder pedig helyreállítja az eredeti adatokat. A helyreállítási hibából anomáliapontszámot számolok. A neuronok száma a dián csak az elvet szemlélteti, nem a végleges hiperparamétereket.

### 07. Masked DAE – Működés számpéldával
Egy számpéldán mutatom be a tanítást. A cél a tiszta eredeti vektor. A bemenetet maszkolom, majd a modell helyreállítja. A helyreállítási hibát átlagos négyzetes hibával számolom; ebben a példában az MSE értéke 2. Tanításkor rontott a bemenet és tiszta a cél. Következtetéskor teljes, tiszta bemenetet adok, és a helyreállítási hibából kapom a pontszámot. A kérdésjel a dián vizuális jelölés; a modell valójában számokat kap.

### 08. NeuTraL AD – Felépítés
A NeuTraL AD az eredeti adatból több tanult átalakítást készít. Az eredeti és az átalakított változatok ugyanazon a közös kódolón mennek át. A modell a belső reprezentációkat hasonlítja össze. Ez nem helyreállító autoenkóder, és nem támadáscímkéken tanuló osztályozó. A szokatlan minták magasabb pontszámot kaphatnak.

### 09. NeuTraL AD – Működés példával
Egy számpéldán mutatom be az összehasonlítást. Az eredeti flow-adatból átalakított változatokat készítek, majd a közös kódolóval összevetem őket. A dián látható alacsony és magas pontszám két különböző esemény lehetséges kimenete; nem a megjelenített vektorokból számoltam őket. A részletes hasonlósági magyarázat a tananyagban van.

### 10. Modellek összehasonlítása és kiértékelése
Mindkét modellt a tanítóhalmazon tanítom, a validációs halmazon kalibrálom a küszöböt, és a független teszthalmazon értékelem. A Recall azt mutatja, mennyi támadást ismerek fel. Az FPR azt, mennyi normális eseményt jelölök meg tévesen; a nevező a tényleges normál minták száma. Az AUROC és az AP a szeparációt és a rangsorolást méri; az AP nem azonos a trapéz PR-AUC-val. A teljesítmény az időt és az erőforrást nézi. Modellenként külön küszöböt használok, de közös a mérési módszertan.

### 11. Az alkalmazás technikai felépítése
Három rétegre bontom az alkalmazást. Az adatkezelési réteg betölti, ellenőrzi, tisztítja és skálázza az adatot. A gépi tanulási réteg tanít, felismer és kiértékel. A megjelenítési réteg az eredményeket, a szűrést és az exportot adja. A rétegek elkülönítettek, ezért külön fejleszthetők és tesztelhetők.

### 12. Rendszerarchitektúra
A tervezett architektúrában a hálózati adatok CSV vagy Parquet formában érkeznek. Az adatfeldolgozó modul pandas, NumPy és RobustScaler eszközökkel dolgozik. Ezután párhuzamosan futhat a Masked DAE és a NeuTraL AD PyTorchban. A kiértékelési modul a pontszámokat, küszöböket és metrikákat kezeli, végül a Streamlit felület jeleníti meg az eredményeket. Ez tervezett felépítés.

### 13. Technológiai döntések
A Pythont az egységes fejlesztés miatt választottam. A pandas és a NumPy az adatfeldolgozáshoz kell. A PyTorch az egyedi neurális modellekhez. A scikit-learn csak skálázásra és metrikákra szolgál, nem klasszikus anomáliadetektorokra. A Parquet hatékony tárolást ad. A Streamlit gyors elemzőfelületet, a pytest automatikus teszteket, a GitHub pedig verziókezelést biztosít.

### 14. Az alkalmazás felületi terve
A tervezett felületen négy fő nézetet készítek. Az adathalmaz nézeten töltöm be és előnézem az adatot. Az előfeldolgozás nézeten követem a tisztítást, a felosztást és a skálázást. A modellek nézeten futtatom és összehasonlítom a Masked DAE-t és a NeuTraL AD-t. Az anomáliák nézeten szűröm a listát és exportálom az eredményeket. Ez tervezett felület; az alkalmazás a 2. félévben készül el.

### 15. A megvalósítás lépései
A második félévben négy nagy lépésben dolgozom. Először előkészítem az adatokat. Ezután megvalósítom és betanítom a két modellt. Harmadikként elvégzem a tudományos kiértékelést. Végül véglegesítem az alkalmazást, az integrációt és a dokumentációt. Pontos naptári határidőket most nem találok ki; a részletes M1–M6 ütemterv a roadmap dokumentumban van.

### 16. Kockázatok és összefoglalás
A fő kockázatokat már a tervben kezelem: az adatminőséget ellenőrzéssel, a szivárgást elkülönített halmazokkal, a téves riasztásokat validációs küszöbbel, az erőforrásigényt méréssel, az ismeretlen támadásokat pedig általánosítási vizsgálattal. A projektem célja egy működő hálózati anomáliafelismerő alkalmazás, két önfelügyelt modell tudományos összehasonlításával. Győztest nem hirdetek előre. Köszönöm a figyelmet.

---

## B) Vészhelyzeti rövid változat

1. Kezdeti technikai javaslat: adat, két SSL modell, ellenőrzés, alkalmazás.
2. P1 → SSL-szűkítés → technikai választás → részletes terv; CIC-t én választottam.
3. Funkcionális és nem-funkcionális követelmények → megoldások.
4. CIC flow-példa + tisztítás / felosztás / skálázás; címke nem bemenet.
5. SSL: tanulási cél az adatból; címke felosztáshoz/értékeléshez.
6. Masked DAE felépítés: maszk → enkóder → dekóder → hiba.
7. MSE = 2 számpélda; tanítás vs. következtetés.
8. NeuTraL AD: tanult átalakítások + közös kódoló.
9. NeuTraL példa: összehasonlítás; pontszámok külön eseményekre.
10. train / val / test; Recall, FPR, AUROC, AP; külön küszöb.
11. Három réteg: adatkezelés, gépi tanulás, megjelenítés.
12. Tervezett moduláris architektúra.
13. Python / PyTorch / Streamlit stack indoklással.
14. Négy tervezett UI képernyő.
15. Négy második féléves lépés; M1–M6 a roadmapben.
16. Kockázatok + cél + köszönés.
