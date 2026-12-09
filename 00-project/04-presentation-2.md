---
title: "Presentation 2 — Kezdeti technikai javaslat (2026-ST-02)"
---

<!-- @slide 01 Címdia -->
<!-- @contain -->

![Dia 01](assets/presentation-2/full/slide-01.svg)

<!-- @note -->
> **ELMONDANDÓ SZÖVEG**
> Sziasztok, jó napot kívánok!
>
> A mai prezentációmban a hálózati anomáliák felismerésével foglalkozom önfelügyelt gépi tanulás segítségével, mégpedig a projektem kezdeti technikai javaslatát fogom bemutatni.
>
> **FOGALMAK ÉS RÖVIDÍTÉSEK**
> - Self-Supervised Learning – Önfelügyelt tanulás (SSL)
> - Machine Learning – Gépi tanulás (ML)
>
>
> **KÖVETKEZŐ DIÁK**
> 02 Fejlődés
> 03 Követelmények

---

<!-- @slide 02 Fejlődés -->
<!-- @contain -->

![Dia 02](assets/presentation-2/full/slide-02.svg)

<!-- @note -->
> **ELMONDANDÓ SZÖVEG**
> Az első prezentációmban már bemutattam a projektem alapvető céljait, funkcióit és követelményeit, több-kevesebb sikerrel.
>
> Azóta a témavezetői visszajelzések alapján magát a prezentáció felépítését is átdolgoztam, és több időt, illetve energiát fordítottam a projektem technikai részleteinek megértésére.
>
> A kutatásom során már kizárólag önfelügyelt módszerekkel foglalkoztam, utánanéztem a ténylegesen önfelügyelt gépi tanulási modelleknek, a beolvasott adatoknak, azok feldolgozásának és optimalizálásának.
>
> Valamint részletesebben kidolgoztam azokat a technikai megoldásokat is, amelyeket a projektem megvalósításához szeretnék alkalmazni.
>
> És igazából itt tartok jelenleg, ezeket fogom most részletesebben bemutatni.
>
> **FOGALMAK ÉS RÖVIDÍTÉSEK**
> - Self-Supervised Learning – Önfelügyelt tanulás (SSL)
> - Machine Learning – Gépi tanulás (ML)
>
>
> **KÖVETKEZŐ DIÁK**
> 03 Követelmények
> 04 Adathalmaz

---

<!-- @slide 03 Követelmények -->
<!-- @contain -->

![Dia 03](assets/presentation-2/full/slide-03.svg)

<!-- @note -->
> **ELMONDANDÓ SZÖVEG**
> A funkcionális követelményeknél az adatfeldolgozásra az automatikus ellenőrzést és tisztítást tartottam megfelelő megoldásnak.
>
> Az anomáliafelismeréshez két önfelügyelt modellt fogok alkalmazni, amelyeket egy egységes mérési módszeren keresztül fogok összehasonlítani.
>
> A nem funkcionális követelményeknél nyilván a megbízhatóságot automatizált tesztekkel és adatellenőrzéssel szeretném növelni.
>
> Mentett konfigurációkkal pedig azt szeretném biztosítani, hogy a kísérleteim és azok eredményei reprodukálhatók legyenek.
>
> Mivel ezt az egész projektet elsősorban az otthoni PC-mről fogom folyamatosan kutatni, fejleszteni és tesztelni, ezért az erőforrás-hatékonyságot is figyelembe vettem.
>
> Erre lenne megoldás például a kötegelt adatfeldolgozás, tehát hogy ne kelljen egyszerre az egész adathalmazt feldolgoznom.
>
> **FOGALMAK ÉS RÖVIDÍTÉSEK**
> - Functional Requirements – Funkcionális követelmények, vagyis mit kell tudnia a rendszernek.
> - Non-functional Requirements – Nem funkcionális követelmények, vagyis milyen feltételek mellett és milyen minőségben működjön.
> - Reproducibility – Reprodukálhatóság, megismételhetőség.
> - Batch Processing – Kötegelt adatfeldolgozás.
> - Personal Computer – Személyi számítógép (PC)
>
>
> **KÖVETKEZŐ DIÁK**
> 04 Adathalmaz
> 05 SSL

---

<!-- @slide 04 Adathalmaz -->
<!-- @contain -->

![Dia 04](assets/presentation-2/full/slide-04.svg)

<!-- @note -->
> **ELMONDANDÓ SZÖVEG**
> Térjünk is rá részletesebben az adathalmaz feldolgozására.
>
> Ehhez elsősorban hálózati Flow-adatokat szeretnék elemezni, ugyanis ezek fogják számomra azt az információt szolgáltatni, amelyre szükségem van.
>
> Egy hálózati Packet, vagyis csomag például fejléceket, protokollinformációkat és továbbított adatokat tartalmaz.
>
> Nekem viszont itt nem a csomagok konkrét tartalma lesz a fő prioritás, hanem például egy hálózati forgalom időtartama, a Packetek mennyisége és az átvitt bájtok száma.
>
> Ezeket az információkat egy hálózati Flow összesítve tartalmazza.
>
> Az általam választott adathalmazban ezekhez a Flow-adatokhoz tartozik egy címke is, miszerint normális forgalomról vagy támadásról van szó.
>
> A nyers hálózati adatokat jelen esetben a Canadian Institute for Cybersecurity által 2017-ben publikált CIC-IDS2017 adathalmazból fogom felhasználni.
>
> - Ezeket az adatokat először le kell tisztítanom, tehát a hibás, hiányos vagy duplikált adatokat úgymond ki kell szűrnöm, illetve megfelelően kezelnem kell.
>
> - Majd fel kell osztanom őket tanító-, validációs és tesztadatokra.
>
> - Ezután skáláznom kell az értékeket, hogy nagyságrendileg összehasonlíthatóbbak legyenek. Ehhez a RobustScaler nevű módszert fogom alkalmazni, amelynek paramétereit kizárólag a normális tanítóadatokból számítom ki.
>
> - Majd következik maga a modellek tanítása és később az anomáliapontszámok kiszámítása.
>
> Nyilván a címkék nem kerülhetnek bele a modell bemeneti adataiba, mivel akkor nem maguktól tanulnák meg a normális forgalom összefüggéseit, hanem lényegében előre megmondanám nekik a keresett választ.
>
> A címkéket a normális adatok kiválasztásához és a kiértékeléshez használom, a modelleket pedig kizárólag normális forgalmon fogom betanítani.
>
> **FOGALMAK ÉS RÖVIDÍTÉSEK**
> - Network Packet – Hálózati csomag.
> - Network Flow – Összetartozó hálózati csomagokból képzett forgalmi adatfolyam.
> - Canadian Institute for Cybersecurity – Kanadai Kiberbiztonsági Intézet (CIC)
> - Intrusion Detection System – Behatolásérzékelő rendszer (IDS)
> - CIC Intrusion Detection Evaluation Dataset 2017 – A CIC 2017-es behatolásérzékelési adathalmaza (CIC-IDS2017)
> - Data Cleaning – Adattisztítás.
> - Data Splitting – Adatok felosztása.
> - Feature Scaling – A jellemzők skálázása.
> - RobustScaler – Mediánon és interkvartilis terjedelmen alapuló robusztus skálázó.
> - Interquartile Range – Interkvartilis terjedelem (IQR)
> - Data Leakage – Adatszivárgás.
> - Anomaly Score – Anomáliapontszám.
>
>
> **KÖVETKEZŐ DIÁK**
> 05 SSL
> 06 Masked DAE felépítés

---

<!-- @slide 05 SSL -->
<!-- @contain -->

![Dia 05](assets/presentation-2/full/slide-05.svg)

<!-- @note -->
> **ELMONDANDÓ SZÖVEG**
> Tehát létrejön egy tanítóhalmaz, amely kizárólag normális hálózati adatokat tartalmaz.
>
> Ezt fogom felhasználni az önfelügyelt tanuláshoz, amit röviden SSL-nek nevezünk.
>
> Itt a modell tanulási feladatát magából az adatból állítom elő. A feladata lényegében az lesz, hogy megtanulja, milyen mintázatok és összefüggések jellemzők egy normális hálózati Flow-ra.
>
> Erre kétféle módszert fogok letesztelni és összehasonlítani.
>
> Az egyik a Masked DAE, a másik pedig a NeuTraL AD.
>
> Az egyik rekonstrukciós, tehát helyreállítási módszerrel, a másik pedig kontrasztív, tehát összehasonlításon alapuló módszerrel tanul.
>
> **FOGALMAK ÉS RÖVIDÍTÉSEK**
> - Self-Supervised Learning – Önfelügyelt tanulás (SSL)
> - Machine Learning – Gépi tanulás (ML)
> - Masked Denoising Autoencoder – Maszkolt, zajmentesítő autoenkóder (Masked DAE)
> - Neural Transformation Learning for Anomaly Detection – Neurális átalakítások tanulásán alapuló anomáliafelismerés (NeuTraL AD)
> - Reconstruction Learning – Rekonstrukciós tanulás.
> - Contrastive Learning – Kontrasztív tanulás.
>
>
> **KÖVETKEZŐ DIÁK**
> 06 Masked DAE felépítés
> 07 Masked DAE működés

---

<!-- @slide 06 Masked DAE felépítés -->
<!-- @contain -->

![Dia 06](assets/presentation-2/full/slide-06.svg)

<!-- @note -->
> **ELMONDANDÓ SZÖVEG**
> Az első ilyen modell a maszkolt, zajmentesítő autoenkóder.
>
> Ennek a működési lényege, hogy a tanítás során a bemenet egyik vagy akár több értékét úgymond kisatírozom, tehát maszkolom.
>
> A modellnek a megmaradt információkból kell megtanulnia, hogy milyen értékek lehettek a hiányzó adatok helyén.
>
> Ez egy enkódolással kezdődik, amely során az enkóder egy tömör belső reprezentációt készít az adatokból.
>
> Majd a dekóder ebből a tömörített információból próbálja helyreállítani az eredeti adatokat.
>
> A kimenet tehát egy, a modell által kiszámított adatsor, amelyben már a maszkolt érték helyére is kerül egy érték.
>
> Fontos, hogy nem csak a hiányzó értéket állítja helyre, hanem a teljes eredeti adatsort.
>
> Ezt fogom majd összehasonlítani az eredeti adatokkal.
>
> **FOGALMAK ÉS RÖVIDÍTÉSEK**
> - Denoising Autoencoder – Zajmentesítő autoenkóder (DAE)
> - Masked Denoising Autoencoder – Maszkolt, zajmentesítő autoenkóder (Masked DAE)
> - Masking – Maszkolás, az adatok szándékos elrejtése.
> - Encoder – Enkóder, kódoló.
> - Latent Representation – Belső, tömörített reprezentáció.
> - Decoder – Dekóder, dekódoló.
> - Reconstruction Error – Helyreállítási hiba.
>
>
> **KÖVETKEZŐ DIÁK**
> 07 Masked DAE működés
> 08 NeuTraL felépítés

---

<!-- @slide 07 Masked DAE működés -->
<!-- @contain -->

![Dia 07](assets/presentation-2/full/slide-07.svg)

<!-- @note -->
> **ELMONDANDÓ SZÖVEG**
> Itt egy egyszerűbb számpéldán keresztül látható ugyanez a működés.
>
> Van három eredeti értékem, a 12, a 80 és a 34.
>
> Ebből a tanítás során a 80-at úgymond kisatírozom, majd a modell az általa megtanult összefüggések alapján megpróbálja helyreállítani az adatokat.
>
> A kimeneten jelen esetben 13-at, 78-at és 33-at kapok.
>
> Ezután egy MSE, vagyis átlagos négyzetes hiba alapján számítom ki, hogy mekkora eltérés van az eredeti és a helyreállított adatok között.
>
> A különbségeket négyzetre emelem, összeadom, majd elosztom az értékek számával. Így jelen esetben 2-es MSE-t kapok.
>
> A tanítás során a modell arra törekszik, hogy ez a helyreállítási hiba minél kisebb legyen.
>
> Nyilván mivel csak normális hálózati adatokon lesz betanítva, azt szeretném elérni, hogy ezeket minél kevesebb hibával tudja helyreállítani.
>
> A tényleges felismerésnél már nem maszkolom az adatokat. Ha a modell egy rendellenes hálózati eseményt nagyobb hibával állít helyre, akkor az magasabb anomáliapontszámot kaphat.
>
> Tehát a sikerességét nem önmagában az alacsony MSE fogja meghatározni, hanem az is, hogy mennyire jól különülnek el a normális és rendellenes adatok hibái.
>
> **FOGALMAK ÉS RÖVIDÍTÉSEK**
> - Mean Squared Error – Átlagos négyzetes hiba (MSE)
> - Denoising Autoencoder – Zajmentesítő autoenkóder (DAE)
> - Loss Function – Veszteségfüggvény.
> - Training – Modelltanítás.
> - Inference – A betanított modell alkalmazása új adatokra.
>
>
> **KÖVETKEZŐ DIÁK**
> 08 NeuTraL felépítés
> 09 NeuTraL működés

---

<!-- @slide 08 NeuTraL felépítés -->
<!-- @contain -->

![Dia 08](assets/presentation-2/full/slide-08.svg)

<!-- @note -->
> **ELMONDANDÓ SZÖVEG**
> A másik önfelügyelt gépi tanulási modell a Neural Transformation Learning for Anomaly Detection, magyarul neurális átalakítások tanulásán alapuló anomáliafelismerés.
>
> Ennek a működési lényege annyiban tér el az előző modelltől, hogy nem egy kisatírozott adatot próbál minél kevesebb hibával helyreállítani.
>
> Hanem az eredeti adatot változatlanul hagyja, és mellette több különböző, általa megtanult átalakítást alkalmaz ugyanarra az adatra.
>
> Ezeket az eredeti adattal együtt átvezeti egy közös kódolón, majd az így létrejött belső reprezentációkat hasonlítja össze.
>
> A tanítás során azt próbálja megtanulni, hogy az átalakított változatok hogyan kapcsolódjanak az eredeti adathoz, miközben egymástól megkülönböztethetők maradnak.
>
> Tehát itt nem helyreállításról, hanem összehasonlításról beszélünk.
>
> **FOGALMAK ÉS RÖVIDÍTÉSEK**
> - Self-Supervised Learning – Önfelügyelt tanulás (SSL)
> - Machine Learning – Gépi tanulás (ML)
> - Neural Transformation Learning for Anomaly Detection – Neurális átalakítások tanulásán alapuló anomáliafelismerés (NeuTraL AD)
> - Neural Transformation – Tanult neurális adatátalakítás.
> - Shared Encoder – Közös kódoló.
> - Deterministic Contrastive Loss – Determinisztikus kontrasztív veszteség (DCL)
>
>
> **KÖVETKEZŐ DIÁK**
> 09 NeuTraL működés
> 10 Összehasonlítás

---

<!-- @slide 09 NeuTraL működés -->
<!-- @contain -->

![Dia 09](assets/presentation-2/full/slide-09.svg)

<!-- @note -->
> **ELMONDANDÓ SZÖVEG**
> Itt is van egy számpélda a működésére.
>
> Az eredeti adatom jelen esetben a 10, a 20 és a 30.
>
> Ebből a modell több különböző átalakítást készít, az egyik például a 11, 18 és 30, a másik pedig a 8, 24 és 27.
>
> Majd az eredeti és az átalakított adatok belső reprezentációit összehasonlítja.
>
> Mivel ezt a modellt is normális adatokon tanítom be, ezekből az összehasonlításokból tanulja meg, hogy milyen viszonyok számítanak megszokottnak.
>
> Ha egy új hálózati eseménynél ezek a viszonyok eltérnek a megszokottól, akkor az magasabb anomáliapontszámot kaphat.
>
> Tehát valami megszokottnak számíthat az összehasonlítások alapján, valami pedig gyanúsnak.
>
> Itt például két különböző esemény lehetséges pontszáma látható, egy 0,15-ös alacsony és egy 1,80-as magasabb érték.
>
> Nyilván azt, hogy mi számít ténylegesen gyanúsnak, majd a modellhez meghatározott küszöbérték alapján fogom eldönteni.
>
> **FOGALMAK ÉS RÖVIDÍTÉSEK**
> - Neural Transformation Learning for Anomaly Detection – Neurális átalakítások tanulásán alapuló anomáliafelismerés (NeuTraL AD)
> - Deterministic Contrastive Loss – Determinisztikus kontrasztív veszteség (DCL)
> - Similarity – Hasonlóság.
> - Anomaly Score – Anomáliapontszám.
> - Threshold – Küszöbérték.
>
>
> **KÖVETKEZŐ DIÁK**
> 10 Összehasonlítás
> 11 Rétegek

---

<!-- @slide 10 Összehasonlítás -->
<!-- @contain -->

![Dia 10](assets/presentation-2/full/slide-10.svg)

<!-- @note -->
> **ELMONDANDÓ SZÖVEG**
> A két modell összehasonlításánál mindkettő normális és előre letisztított, skálázott adatokból fog tanulni.
>
> Majd a validációs adatok segítségével mindkettőhöz külön meghatározok egy küszöbértéket.
>
> Ezután vegyes, tehát hol normális, hol támadási adatokkal fogom letesztelni őket, hogy mennyire volt sikeres a tanulásuk az anomáliafelismerés szempontjából.
>
> Egységes mérési módszer alapján fogom őket elemezni.
>
> Egyrészt azt vizsgálom meg, hogy mennyi tényleges támadást ismertek fel. Ezt mutatja meg a Recall.
>
> Másrészt azt, hogy a normális adatok közül mennyit jelöltek meg tévesen gyanúsként. Ezt mutatja meg az FPR.
>
> Az AUROC és az AP segítségével pedig azt vizsgálom, hogy a két modell mennyire jól tudja elkülöníteni és rangsorolni a normális, illetve a rendellenes hálózati eseményeket.
>
> Nyilván az sem utolsó szempont, hogy ez az egész mennyi időbe telik, milyen erőforrásokat igényel, és milyen hardveren működik.
>
> Tehát nemcsak a felismerés sikerességét, hanem a modellek erőforrás-hatékonyságát is össze fogom hasonlítani.
>
> **FOGALMAK ÉS RÖVIDÍTÉSEK**
> - Recall – Felismert támadások aránya az összes tényleges támadáshoz képest.
> - True Positive Rate – Valódi pozitív arány (TPR), más néven Recall.
> - False Positive Rate – Téves pozitív arány (FPR)
> - Precision – A tényleges támadások aránya a riasztások között.
> - Receiver Operating Characteristic – A valódi és téves pozitív arány kapcsolatát ábrázoló görbe (ROC)
> - Area Under the Receiver Operating Characteristic Curve – Az ROC-görbe alatti terület (AUROC)
> - Average Precision – A Precision és Recall értékek kapcsolatát összefoglaló mérőszám (AP)
> - True Positive – Helyesen felismert támadás (TP)
> - True Negative – Helyesen kezelt normális esemény (TN)
> - False Positive – Téves riasztás (FP)
> - False Negative – Fel nem ismert támadás (FN)
> - Random Access Memory – Operatív memória (RAM)
> - Video Random Access Memory – Grafikus memória (VRAM)
>
>
> **KÖVETKEZŐ DIÁK**
> 11 Rétegek
> 12 Architektúra

---

<!-- @slide 11 Rétegek -->
<!-- @contain -->

![Dia 11](assets/presentation-2/full/slide-11.svg)

<!-- @note -->
> **ELMONDANDÓ SZÖVEG**
> A technikai felépítés szempontjából három fő rétegre bontottam az alkalmazást, amelyekhez a Python lenne az egységes fejlesztési alap.
>
> Az adatkezelési rétegben történne a hálózati adatok betöltése, ellenőrzése, tisztítása és skálázása.
>
> A gépi tanulási rétegben történne meg a két kiválasztott modell tanítása, az anomáliák felismerése és azok kiértékelése.
>
> A megjelenítési réteghez pedig az eredmények vizuális megjelenítése, szűrése és exportálása tartozna.
>
> Azért bontottam ezeket külön rétegekre, hogy egymástól függetlenebbül tudjam őket fejleszteni és tesztelni.
>
> **FOGALMAK ÉS RÖVIDÍTÉSEK**
> - Data Layer – Adatkezelési réteg.
> - Machine Learning Layer – Gépi tanulási réteg.
> - Presentation Layer – Megjelenítési réteg.
> - Modular Architecture – Moduláris rendszerarchitektúra.
> - User Interface – Felhasználói felület (UI)
> - Python – Általános célú programozási nyelv; az egységes fejlesztési alap.
> - pandas – Táblázatos adatfeldolgozó Python-könyvtár.
> - NumPy – Numerikus számításokra és tömbkezelésre szolgáló Python-könyvtár.
> - Apache Parquet – Oszloporientált, tömöríthető adattárolási formátum.
> - scikit-learn – Gépi tanulási, előfeldolgozási és kiértékelési könyvtár.
> - PyTorch – Neurális hálózatok fejlesztésére szolgáló gépi tanulási keretrendszer.
> - Masked Denoising Autoencoder – Maszkolt, zajmentesítő autoenkóder (Masked DAE)
> - Neural Transformation Learning for Anomaly Detection – Neurális átalakítások tanulásán alapuló anomáliafelismerés (NeuTraL AD)
> - Anomaly Score – Anomáliapontszám.
> - Streamlit – Interaktív webes adatalkalmazások fejlesztésére szolgáló Python-keretrendszer.
> - GitHub – Git-alapú fejlesztési és verziókezelési platform.
> - pytest – Automatizált Python-tesztelési keretrendszer.
> - Feature Scaling – A jellemzők skálázása.
> - Data Cleaning – Adattisztítás.
>
> **KÖVETKEZŐ DIÁK**
> 12 Architektúra
> 13 Technológiák

---

<!-- @slide 12 Architektúra -->
<!-- @contain -->

![Dia 12](assets/presentation-2/full/slide-12.svg)

<!-- @note -->
> **ELMONDANDÓ SZÖVEG**
> Magát a rendszerarchitektúrát úgy terveztem meg, hogy a hálózati adatokat CSV vagy Parquet fájlformátumban olvassam be.
>
> Ezek az adatfeldolgozó modulba kerülnének, ahol a pandas, a NumPy és a RobustScaler segítségével történne meg az előfeldolgozás.
>
> Az így feldolgozott adatokat kapná meg a két önfelügyelt modell, a Masked DAE és a NeuTraL AD, amelyeket PyTorch segítségével valósítanék meg.
>
> Az ezekből kijövő anomáliapontszámokat a kiértékelési modul dolgozná fel, itt történne a küszöbértékek alkalmazása és a mérőszámok kiszámítása.
>
> Majd az egésznek a vizuális megjelenítése egy Streamlit felületen történne, ahol az eredmények, riasztások és exportálási lehetőségek is megtalálhatók lennének.
>
> **FOGALMAK ÉS RÖVIDÍTÉSEK**
> - Comma-Separated Values – Vesszővel elválasztott értékek (CSV)
> - Apache Parquet – Oszloporientált adattárolási formátum.
> - pandas – Táblázatos adatfeldolgozó Python-könyvtár.
> - NumPy – Numerikus számításokra és tömbkezelésre szolgáló Python-könyvtár.
> - RobustScaler – Mediánon és interkvartilis terjedelmen alapuló robusztus skálázó.
> - Masked Denoising Autoencoder – Maszkolt, zajmentesítő autoenkóder (Masked DAE)
> - Neural Transformation Learning for Anomaly Detection – Neurális átalakítások tanulásán alapuló anomáliafelismerés (NeuTraL AD)
> - Self-Supervised Learning – Önfelügyelt tanulás (SSL)
> - PyTorch – Gépi és mélytanulási keretrendszer.
> - Anomaly Score – Anomáliapontszám.
> - Threshold – Döntési küszöbérték.
> - Evaluation Metrics – Kiértékelési mérőszámok.
> - Streamlit – Interaktív webes adatalkalmazások fejlesztésére szolgáló Python-keretrendszer.
> - User Interface – Felhasználói felület (UI)
> - Python – Általános célú programozási nyelv.
> - GitHub – Git-alapú fejlesztési és verziókezelési platform.
> - pytest – Automatizált Python-tesztelési keretrendszer.
>
> **KÖVETKEZŐ DIÁK**
> 13 Technológiák
> 14 Felület

---

<!-- @slide 13 Technológiák -->
<!-- @contain -->

![Dia 13](assets/presentation-2/full/slide-13.svg)

<!-- @note -->
> **ELMONDANDÓ SZÖVEG**
> Technológiai szempontból tehát a Python lenne az egységes fejlesztési környezetem alapja.
>
> Az adatfeldolgozáshoz a pandast és a NumPyt használnám, mert az egyik a táblázatos adatok kezelésére, a másik pedig a numerikus számításokra alkalmas.
>
> Az adatok tárolására a CSV mellett a Parquet formátumot is alkalmaznám, amely a tömörítése és az oszloporientált adattárolása miatt nagyobb adatmennyiségnél is előnyös lehet.
>
> A scikit-learn lenne a skálázás és a kiértékelések megoldására.
>
> A gépi tanulási réteghez PyTorch-ot használnék az egyedi tanulómodellek megvalósításához. A kutatásaim alapján ezt találtam megfelelőnek, mert rugalmasan tudom vele kialakítani a neurális hálózatokat és azok rétegeit.
>
> A megjelenítési réteghez a Streamlitet választottam, a gyorsan elkészíthető, ábrázolásokkal és grafikonokkal teli felülethez.
>
> A pytest lenne az automatizált tesztelésekhez, a GitHub pedig a dokumentáció és a verziókezelt fejlesztés felülete.
>
> **FOGALMAK ÉS RÖVIDÍTÉSEK**
> - Python – Általános célú programozási nyelv.
> - pandas – Táblázatos adatfeldolgozó könyvtár.
> - NumPy – Numerikus számításokra és tömbkezelésre szolgáló könyvtár.
> - Comma-Separated Values – Vesszővel elválasztott értékek (CSV)
> - Apache Parquet – Oszloporientált adattárolási formátum.
> - RobustScaler – Medián és interkvartilis terjedelem alapú skálázó.
> - scikit-learn – Gépi tanulási, előfeldolgozási és kiértékelési könyvtár.
> - PyTorch – Neurális hálózatok fejlesztésére szolgáló keretrendszer.
> - Neural Network – Neurális hálózat.
> - Streamlit – Interaktív webes adatalkalmazások fejlesztésére szolgáló keretrendszer.
> - pytest – Automatizált Python-tesztelési keretrendszer.
> - GitHub – Git-alapú fejlesztési és verziókezelési platform.
> - Version Control – Verziókezelés.
> - Graphics Processing Unit – Grafikus feldolgozóegység (GPU)
> - Central Processing Unit – Központi feldolgozóegység (CPU)
>
> **KÖVETKEZŐ DIÁK**
> 14 Felület
> 15 Megvalósítás

---

<!-- @slide 14 Felület -->
<!-- @contain -->

![Dia 14](assets/presentation-2/full/slide-14.svg)

<!-- @note -->
> **ELMONDANDÓ SZÖVEG**
> Itt látható ugye az alkalmazásom jelenleg tervezett vizuális felülete.
>
> Ezt négy fő részre bontottam.
>
> Az első az adathalmaz betöltésére és áttekintésére, a második az előfeldolgozási folyamatok megjelenítésére szolgálna.
>
> A harmadik felületen a két modell futtatása és grafikonokon keresztül történő összehasonlítása lenne látható.
>
> A negyedik pedig a felismert anomáliák megjelenítésére, azok szűrésére és exportálására szolgálna.
>
> Nyilván ez jelenleg még csak egy vizuális terv, amelyet majd a második félévben szeretnék ténylegesen megvalósítani.
>
> **FOGALMAK ÉS RÖVIDÍTÉSEK**
> - User Interface – Felhasználói felület (UI)
> - User Experience – Felhasználói élmény (UX)
> - Dashboard – Elemző- és áttekintőfelület.
> - Wireframe – Felületi drótváz.
> - Data Visualization – Adatvizualizáció.
> - Streamlit – Interaktív webes adatalkalmazások fejlesztésére szolgáló Python-keretrendszer.
> - Comma-Separated Values – Vesszővel elválasztott értékek (CSV)
> - Apache Parquet – Oszloporientált adattárolási formátum.
> - CIC Intrusion Detection Evaluation Dataset 2017 – A CIC 2017-es behatolásérzékelési adathalmaza (CIC-IDS2017)
> - Network Flow – Összetartozó hálózati csomagokból képzett forgalmi adatfolyam.
> - Data Cleaning – Adattisztítás.
> - Data Splitting – Adatok felosztása (train / val / test).
> - Feature Scaling – A jellemzők skálázása.
> - Training Set – Tanítóhalmaz.
> - Validation Set – Validációs halmaz.
> - Test Set – Teszthalmaz.
> - Masked Denoising Autoencoder – Maszkolt, zajmentesítő autoenkóder (Masked DAE)
> - Neural Transformation Learning for Anomaly Detection – Neurális átalakítások tanulásán alapuló anomáliafelismerés (NeuTraL AD)
> - Anomaly Score – Anomáliapontszám.
> - Label – Címke (normál vagy támadás).
>
> **KÖVETKEZŐ DIÁK**
> 15 Megvalósítás
> 16 Kockázatok

---

<!-- @slide 15 Megvalósítás -->
<!-- @contain -->

![Dia 15](assets/presentation-2/full/slide-15.svg)

<!-- @note -->
> **ELMONDANDÓ SZÖVEG**
> A terveim szerint négy fő lépésben fogok majd haladni a második félévben.
>
> Először az adatokat készítem elő, tehát megvalósítom a tisztítást, a felosztást és a skálázást.
>
> Utána megvalósítom és betanítom a két önfelügyelt modellt.
>
> Majd kiértékelem és összehasonlítom az eredményeket a korábban bemutatott szempontok alapján.
>
> Végül az alkalmazás teljes felhasználói élményét és felületi megjelenítését dolgozom ki, összekapcsolom az elkészült komponenseket, majd letesztelem és dokumentálom az alkalmazást.
>
> **FOGALMAK ÉS RÖVIDÍTÉSEK**
> - Implementation – Megvalósítás.
> - Model Training – Modelltanítás.
> - Evaluation – Kiértékelés.
> - System Integration – Rendszerintegráció.
> - User Interface – Felhasználói felület (UI)
> - User Experience – Felhasználói élmény (UX)
> - Data Cleaning – Adattisztítás.
> - Data Splitting – Adatok felosztása.
> - Feature Scaling – A jellemzők skálázása.
> - Self-Supervised Learning – Önfelügyelt tanulás (SSL)
> - Masked Denoising Autoencoder – Maszkolt, zajmentesítő autoenkóder (Masked DAE)
> - Neural Transformation Learning for Anomaly Detection – Neurális átalakítások tanulásán alapuló anomáliafelismerés (NeuTraL AD)
> - Evaluation Metrics – Kiértékelési mérőszámok.
> - Documentation – Dokumentáció.
>
> **KÖVETKEZŐ DIÁK**
> 16 Kockázatok

---

<!-- @slide 16 Kockázatok -->
<!-- @contain -->

![Dia 16](assets/presentation-2/full/slide-16.svg)

<!-- @note -->
> **ELMONDANDÓ SZÖVEG**
> Nyilván a projekt megtervezésénél az esetleges kockázatokat is figyelembe vettem.
>
> Ilyen lehet például az adatok nem megfelelő minősége, amelyre az automatikus ellenőrzés és tisztítás lenne a megoldás.
>
> Az adatszivárgást a tanító-, validációs és tesztadatok megfelelő elkülönítésével szeretném elkerülni.
>
> A téves riasztások mennyiségét a validáció során meghatározott küszöbértékekkel próbálom kezelni.
>
> Mivel ezt az egész projektet az otthoni számítógépemen fogom megvalósítani, nyilván az erőforrásigényeket és az optimalizálást is figyelembe kell vennem.
>
> Valamint azt is szeretném majd megvizsgálni, hogy a modellek mennyire képesek olyan rendellenes hálózati mintázatokat felismerni, amelyekkel a tanítás során nem találkoztak.
>
> Összességében tehát a célom egy működő hálózati anomáliafelismerő alkalmazás elkészítése, amelyen keresztül két különböző önfelügyelt gépi tanulási modellt tudok tudományos szempontok alapján összehasonlítani.
>
> Köszönöm szépen a figyelmet!
>
> **FOGALMAK ÉS RÖVIDÍTÉSEK**
> - Data Quality – Adatminőség.
> - Data Cleaning – Adattisztítás.
> - Data Leakage – Adatszivárgás, a tanításhoz nem megengedett információ felhasználása.
> - Training Set – Tanítóhalmaz.
> - Validation Set – Validációs halmaz.
> - Test Set – Teszthalmaz.
> - False Positive – Téves riasztás (FP)
> - False Positive Rate – Téves pozitív arány (FPR)
> - Threshold – Döntési küszöbérték.
> - Threshold Calibration – Küszöbérték meghatározása.
> - Generalization – Általánosítási képesség.
> - Optimization – Optimalizálás.
> - Self-Supervised Learning – Önfelügyelt tanulás (SSL)
> - Machine Learning – Gépi tanulás (ML)
> - Anomaly Detection – Anomáliafelismerés.
> - Network Anomaly Detection Application – Hálózati anomáliafelismerő alkalmazás.
