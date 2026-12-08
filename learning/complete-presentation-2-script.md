# Presentation 2 — Teljes elmondandó szöveg (egyes szám első személy)

> Telefonos rövid jegyzet: [`presentation-2-notes.md`](presentation-2-notes.md)  
> Mélyebb tananyag: [`presentation-2-training.md`](presentation-2-training.md)

---

## A) Teljes beszéd (16 rész)

### 01. Címdia
Jó napot kívánok. Horváth Ádám vagyok, a projektem azonosítója 2026-ST-02. A témám a hálózati anomáliák felismerése önfelügyelt gépi tanulással. Ebben az előadásban a technikai megvalósítás tervét mutatom be: hogyan készítem elő az adatokat, hogyan tanítom a két modellt, hogyan ellenőrzöm az eredményeket, és hogyan épül fel a tervezett rendszer.

### 02. Változások az első előadás óta
Az első előadás óta a témavezető három döntést rögzített: a projekt témája elfogadott, a rendszer kizárólag önfelügyelt tanulással dolgozik, és az Isolation Forest kikerült. A CIC-IDS2017 adathalmazt én választottam primer benchmarknak. Emellett én választottam a két SSL módszert, a Masked DAE-t és a NeuTraL AD-t, és ehhez készítettem el a technikai megvalósítási tervet.

### 03. Aktualizált specifikáció
A specifikációm szerint a rendszer CSV vagy Parquet formátumú flow-adatot kap. A feldolgozás során ellenőrzöm és tisztítom az adatot, csak normál mintákon tanítok, majd két SSL modellt futtatok. A kimenet soronkénti anomáliapontszám, megjelölt eseménylista, összehasonlító metrikák és exportálható eredmény. A rendszer passzív: nem blokkol forgalmat.

### 04. Technikai adatfeldolgozási folyamat
Az adatokat hat lépésben dolgozom fel. Először ellenőrzöm az oszlopokat, majd tisztítom a hiányzó és érvénytelen értékeket. Ezután felosztom a halmazokat, és csak a normál tanítóadatból illesztem a skálázót. A címkéket és az azonosítókat, például IP-címet vagy időbélyeget, nem adom modellbemenetnek. Így csökkentem a szivárgás kockázatát, és csak a tényleges forgalmi jellemzők maradnak.

### 05. Önfelügyelt tanulás
Az önfelügyelt tanulásban a modell a saját adatából kap feladatot. Egy flow-nál például az időtartam, a csomagszám és az átlagos csomagméret összefüggéseiből tanulok. A benchmark címkéit a normál tanító- és validációs minták kiválasztásához, valamint a teszt kiértékeléséhez használom. A címke nem a SSL célfüggvényének jósolt kimenete.

### 06. Masked Denoising Autoencoder
Az első modellként egy Masked Denoising Autoencodert választottam. A tanítás során a normális hálózati adatok bizonyos értékeit szándékosan eltakarom vagy módosítom. A modell megtanulja helyreállítani az eredeti adatokat. Ehhez először egy belső leírást készít a bemenetről, majd ebből próbálja visszaállítani az eredeti értékeket. A tanítás után már teljes adatokat adok a modellnek. Egy számpéldán mutatom be a helyreállítást: ha a helyreállított és az eredeti adat között nagy az eltérés, az eseményt gyanúsként jelölhetem meg. A hibát átlagos négyzetes hibával mérem.

### 07. NeuTraL AD
A második modellként a NeuTraL AD módszert választottam. Az eredeti flow-adatból több tanulható átalakítást készítek, majd egy közös enkóderrel belső reprezentációkat számolok. A modell azt tanulja meg, hogy az eredeti minta és a saját átalakításai hasonlóak maradjanak, miközben a különböző átalakítások megkülönböztethetők legyenek. Egy számpéldán mutatom be a nézeteket. Ha egy új esemény megsérti ezt a viszonyrendszert, magas anomáliapontszámot kap. Ez nem támadáscímkéken tanuló osztályozó, és nem autoencoderes helyreállítás.

### 08. Modellválasztás és összehasonlítás
A Masked DAE-t azért választottam, mert a helyreállítási hiba közvetlenül értelmezhető. A NeuTraL AD-t azért, mert tanult átalakításokkal, címke nélküli összehasonlítással dolgozik. A két megközelítést ugyanazon az adaton és ugyanazokkal a szabályokkal fogom összehasonlítani. Nem hirdetek előre győztest. A várható tulajdonságokat a szakirodalmi áttekintés alapján rögzítettem; a tényleges sorrendet csak a 2. féléves mérések dönthetik el.

### 09. CIC-IDS2017 és konkrét adatok
Primer benchmarknak a CIC-IDS2017 adathalmazt választottam. Egy sor egy kapcsolat összefoglalója: időtartam, csomagszám, bájtmennyiség és átlagos csomagméret. A modellbe csak a numerikus jellemzők mennek be. A címkét a felosztáshoz és a kiértékeléshez használom. A skálázást RobustScalerrel végzem, és a paramétereket csak a normál tanítóhalmazon illesztem. Az adathalmaz ismert korlátait dokumentálom; a javított kiadás szakmai javaslat, nem külön témavezetői jóváhagyás.

### 10. Anomáliapontszám és küszöbérték
Mindkét modellhez saját anomáliapontszámot számolok. A Masked DAE-nél a helyreállítási hiba, a NeuTraL AD-nél a kontrasztív pontszám a döntés alapja. A két skála különböző, ezért mindkét modellhez külön küszöböt kalibrálok a normál validációs mintákon. Egy számpéldán mutatom be: az A és B esemény a 0.50-es küszöb alatt marad, a C felette van, ezért megjelölöm. A pontszám nem támadási valószínűség. A cél-FPR a validációs beállítás, a mért FPR pedig a teszthalmazon derül ki.

### 11. Tudományos kiértékelés
A tanítóhalmazon tanítom a modelleket, a validációs halmazon állítom a küszöböt, és a független teszthalmazon mérek. Ha például 100 támadásból 80-at találok meg, a recall 80 százalék. Emellett nézem a téves pozitív arányt, az AUROC-ot és az Average Precisiont. Az accuracy önmagában félrevezető lehet ritka támadásnál. A teszthalmaz nem befolyásolhatja a modellválasztást vagy a küszöbkalibrálást.

### 12. Moduláris rendszerarchitektúra
A tervezett rendszer moduláris. Az adatok CSV vagy Parquet tárból jönnek, majd validálom és előkészítem őket. Ezután párhuzamosan futtatható a két PyTorch modell. A pontszámokat, küszöböket és metrikákat külön kiértékelő modul kezeli, végül a Streamlit felületen jelennek meg az eredmények. Elmentem az előfeldolgozási konfigurációt, a modellparamétereket és a kalibrált küszöböket. A tanítás és a következtetés felelősségét szétválasztom.

### 13. Technológiák és indoklásuk
A Python azért alkalmas, mert az egész folyamatot egy nyelven tartom. A pandas és a NumPy a táblás és numerikus műveletekhez kell. A Parquet hatékonyan tárolja a nagy flow-táblákat. A PyTorchot azért választottam, mert mindkét SSL modell ugyanazon a kereten megvalósítható. A scikit-learn csak skálázásra és metrikákra szolgál, nem Isolation Forest vagy hasonló detektorra. A Streamlit gyors elemzői felületet ad, a pytest a szerződéseket ellenőrzi, a GitHub pedig a verziókezelést.

### 14. Tényleges felületi vázlat
A tervezett felületen oldalsávból választom az adatkészletet, az előfeldolgozást, a modellfuttatást és a riasztásokat. A fő nézeten látom a betöltött fájlt, a pontszámtáblát, a szűrést és a rövid összefoglaló metrikákat. Ezt egy számpéldán mutatom be. A Streamlit alkalmazást a 2. félévben készítem el.

### 15. Második féléves fejlesztési terv
A következő félévben hat mérföldkő mentén dolgozom. Először beszerzem és auditálom az adatot, majd reprodukálható előfeldolgozást készítek. Ezután implementálom és tanítom a modelleket, lefuttatom a kísérleteket, majd integrálom az alkalmazást. Végül tesztelést és dokumentációt készítek. A lépések egymásra épülnek. Pontos naptári dátumokat most nem találok ki.

### 16. Kockázatok és összefoglalás
A fő kockázatokat már most kezelem a tervben: az adatminőséget auditálással, a szivárgást független felosztással, a téves riasztásokat validációs küszöbbel, a gyenge általánosítást külön támadásértékeléssel, a számítást pedig méret- és időméréssel. A specifikáció és a technikai terv elkészült. A szintetikus POC a működési elvet igazolta. A teljes CIC-IDS2017 kísérlet és a felhasználói felület a 2. félév feladata. Köszönöm a figyelmet.

---

## B) Vészhelyzeti rövid változat

1. Technikai tervet mutatok: adat, két SSL modell, ellenőrzés, architektúra.
2. Témavezető: téma, kizárólagos SSL, IF kivezetése. CIC-t én választottam.
3. Bemenet → feldolgozás → pontszám, lista, metrikák.
4. Hat lépéses előfeldolgozás, leakage ellen.
5. SSL: tanulójel az adatból; címke felosztáshoz/értékeléshez.
6. Masked DAE: maszk → helyreállítás → hiba = pontszám.
7. NeuTraL AD: tanult átalakítások → hasonlóság → pontszám.
8. Két elv, nincs előre győztes.
9. CIC flow jellemzők + RobustScaler csak train_normal-on.
10. Számpélda a küszöbre; külön kalibrálás modelleként.
11. train / val / test; AP, TPR, FPR, AUROC.
12. Moduláris tervezett architektúra + mentett artefaktok.
13. Python/PyTorch stack indoklással.
14. Tervezett UI képernyővázlat.
15. M1–M6 függőségekkel.
16. Kockázatok + állapot + köszönés.
