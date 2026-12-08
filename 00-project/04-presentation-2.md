---
title: "Presentation 2 — Kezdeti technikai javaslat (2026-ST-02)"
---

<!-- @slide 01 Címdia -->
<!-- @contain -->

![Dia 01](assets/presentation-2/full/slide-01.svg)

<!-- @note -->
> **ELMONDANDÓ SZÖVEG:**
> Sziasztok, jó napot kívánok!
>
> A mai prezentációmban a hálózati anomáliák önfelügyelt gépi tanulással történő felismerését, azon belül pedig a projektem kezdeti technikai javaslatát fogom bemutatni.
>
> Az előző prezentációhoz képest most sokkal nagyobb hangsúlyt helyezek a technikai részletekre, a kiválasztott modellek működésére és az alkalmazás tervezett felépítésére.
>
> **FOGALMAK ÉS RÖVIDÍTÉSEK:**
> - Self-Supervised Learning – Önfelügyelt tanulás (SSL)
> - Machine Learning – Gépi tanulás (ML)

---

<!-- @slide 02 Fejlődés -->
<!-- @contain -->

![Dia 02](assets/presentation-2/full/slide-02.svg)

<!-- @note -->
> **ELMONDANDÓ SZÖVEG:**
> Az első prezentációmban már bemutattam a projektem alapvető céljait, funkcióit és követelményeit, több-kevesebb sikerrel.
>
> Azóta a témavezetői visszajelzések alapján átdolgoztam a prezentáció felépítését, és több időt, illetve energiát fordítottam a projekt technikai részleteinek megértésére.
>
> A kutatásomat kizárólag önfelügyelt gépi tanulási módszerekre szűkítettem. Ennek során utánanéztem a megfelelő modelleknek, a felhasználható hálózati adatoknak, azok előfeldolgozásának, valamint a megvalósításhoz szükséges technológiáknak.
>
> Jelenleg tehát ott tartok, hogy rendelkezem egy részletes technikai megvalósítási és kiértékelési tervvel, amelyet most szeretnék bemutatni.
>
> **FOGALMAK ÉS RÖVIDÍTÉSEK:**
> - Self-Supervised Learning – Önfelügyelt tanulás (SSL)
> - Machine Learning – Gépi tanulás (ML)
>
> **ÁTVEZETÉS:**
> Először a követelményeket és az azokhoz tartozó tervezett megoldásokat mutatom be.

---

<!-- @slide 03 Követelmények -->
<!-- @contain -->

![Dia 03](assets/presentation-2/full/slide-03.svg)

<!-- @note -->
> **ELMONDANDÓ SZÖVEG:**
> A követelményeket két fő csoportra bontottam: funkcionális és nem funkcionális követelményekre.
>
> A funkcionális követelményeknél az adatfeldolgozást automatikus ellenőrzéssel és tisztítással szeretném megoldani.
>
> Az anomáliafelismeréshez két önfelügyelt modellt választottam ki, amelyeket egységes mérési módszer segítségével fogok összehasonlítani.
>
> A nem funkcionális követelményeknél a megbízhatóságot automatizált tesztekkel és adatellenőrzéssel szeretném növelni.
>
> Mentett konfigurációkkal biztosítom majd, hogy azonos körülmények között a kísérleteim megismételhetők, az eredmények pedig ellenőrizhetők legyenek.
>
> Mivel a projektet elsősorban az otthoni számítógépemen fogom fejleszteni és tesztelni, az erőforrás-hatékonyságot is figyelembe vettem. Ennek egyik megoldása a kötegelt adatfeldolgozás, vagyis nem szükséges egyszerre az egész adathalmazt a memóriába töltenem.
>
> **FOGALMAK ÉS RÖVIDÍTÉSEK:**
> - Functional Requirements – Funkcionális követelmények: mit kell tudnia a rendszernek.
> - Non-functional Requirements – Nem funkcionális követelmények: milyen minőségben és feltételek mellett kell működnie.
> - Reproducibility – Reprodukálhatóság, az eredmények megismételhetősége.
> - Batch Processing – Kötegelt adatfeldolgozás.
> - Personal Computer – Személyi számítógép (PC)
>
> **ÁTVEZETÉS:**
> Térjünk is rá részletesebben az adathalmazra és annak feldolgozására.

---

<!-- @slide 04 Adathalmaz -->
<!-- @contain -->

![Dia 04](assets/presentation-2/full/slide-04.svg)

<!-- @note -->
> **ELMONDANDÓ SZÖVEG:**
> A projektemben elsősorban hálózati Flow-adatokat szeretnék elemezni, ugyanis ezek szolgáltatják számomra a szükséges információkat.
>
> Egy hálózati Packet, vagyis csomag többek között fejléceket és továbbított adatokat tartalmaz. Ezzel szemben egy hálózati Flow az összetartozó csomagokból álló hálózati kommunikáció összefoglalója.
>
> Számomra nem a csomagok konkrét tartalma lesz az elsődleges, hanem például a hálózati forgalom időtartama, a csomagok száma és az átvitt bájtok mennyisége.
>
> A projektemhez a Canadian Institute for Cybersecurity által publikált CIC-IDS2017 adathalmazt választottam, amely normális és támadási hálózati forgalmat egyaránt tartalmaz.
>
> Az adathalmaz rekordjaihoz címkék is tartoznak, amelyek megmutatják, hogy az adott esemény normális forgalomhoz vagy támadáshoz tartozik.
>
> Ezeket a nyers adatokat először meg kell tisztítanom. Ennek során ellenőrzöm és kezelem a hibás, hiányos, érvénytelen vagy duplikált rekordokat.
>
> Ezután felosztom az adatokat három különálló halmazra: tanító-, validációs és teszthalmazra.
>
> A következő lépés a skálázás, amely azért szükséges, mert a különböző hálózati jellemzők számértékei jelentősen eltérhetnek egymástól.
>
> Ehhez a RobustScaler nevű módszert fogom alkalmazni, amely a medián és az interkvartilis terjedelem segítségével hozza összehasonlíthatóbb nagyságrendre az értékeket.
>
> A skálázó paramétereit kizárólag a normális tanítóadatokból számítom ki.
>
> Végül az előfeldolgozott adatokat átadom a modelleknek, amelyek megtanulják a normális hálózati mintázatokat, majd anomáliapontszámokat számítanak.
>
> A címkéket nem adom át a modellek bemeneti jellemzőiként, hiszen akkor lényegében előre megadnám nekik a keresett választ.
>
> A címkéket csak a normális tanító- és validációs adatok kiválasztásához, illetve a végső kiértékeléshez használom.
>
> **FOGALMAK ÉS RÖVIDÍTÉSEK:**
> - Network Packet – Hálózati csomag.
> - Network Flow – Hálózati adatfolyam.
> - Canadian Institute for Cybersecurity – Kanadai Kiberbiztonsági Intézet (CIC)
> - Intrusion Detection System – Behatolásérzékelő rendszer (IDS)
> - CIC Intrusion Detection Evaluation Dataset 2017 – A CIC 2017-es behatolásérzékelési adathalmaza (CIC-IDS2017)
> - Data Cleaning – Adattisztítás.
> - Data Splitting – Adatok felosztása.
> - Feature Scaling – A jellemzők skálázása.
> - Interquartile Range – Interkvartilis terjedelem (IQR)
> - RobustScaler – Mediánon és interkvartilis terjedelmen alapuló robusztus skálázó.
> - Data Leakage – Adatszivárgás, vagyis a tanításhoz nem megengedett információ felhasználása.
> - Anomaly Score – Anomáliapontszám.
>
> **ÁTVEZETÉS:**
> Most, hogy az adatok megfelelő formában rendelkezésre állnak, térjünk rá magára az önfelügyelt tanulásra.

---

<!-- @slide 05 SSL -->
<!-- @contain -->

![Dia 05](assets/presentation-2/full/slide-05.svg)

<!-- @note -->
> **ELMONDANDÓ SZÖVEG:**
> Tehát létrejött egy előfeldolgozott, kizárólag normális hálózati eseményeket tartalmazó tanítóhalmaz.
>
> Ezt két különböző önfelügyelt tanulási módszerhez fogom felhasználni.
>
> Az önfelügyelt tanulás lényege, hogy a modell tanulási feladatát magából az adatból állítom elő. Nem mondom meg neki előre, hogy egy adott hálózati esemény támadás-e.
>
> A célom az, hogy a modell megtanulja, milyen összefüggések és mintázatok jellemzők a normális hálózati forgalomra.
>
> Erre két különböző módszert választottam ki.
>
> Az első a Masked Denoising Autoencoder, amely rekonstrukciós, vagyis helyreállítási módszerrel tanul.
>
> A második a NeuTraL AD, amely kontrasztív, vagyis összehasonlításon alapuló módszert alkalmaz.
>
> Ezt a két eltérő tanulási megközelítést fogom összehasonlítani.
>
> **FOGALMAK ÉS RÖVIDÍTÉSEK:**
> - Self-Supervised Learning – Önfelügyelt tanulás (SSL)
> - Machine Learning – Gépi tanulás (ML)
> - Masked Denoising Autoencoder – Maszkolt, zajmentesítő autoenkóder (Masked DAE)
> - Neural Transformation Learning for Anomaly Detection – Neurális átalakítások tanulásán alapuló anomáliafelismerés (NeuTraL AD)
> - Reconstruction Learning – Rekonstrukciós tanulás.
> - Contrastive Learning – Kontrasztív tanulás.
>
> **ÁTVEZETÉS:**
> Elsőként a maszkolt, zajmentesítő autoenkóder felépítését mutatom be.

---

<!-- @slide 06 Masked DAE felépítés -->
<!-- @contain -->

![Dia 06](assets/presentation-2/full/slide-06.svg)

<!-- @note -->
> **ELMONDANDÓ SZÖVEG:**
> A maszkolt, zajmentesítő autoenkóder működésének lényege, hogy a tanítás során a bemeneti adatok bizonyos értékeit szándékosan elrejtem, úgymond kisatírozom. Ezt nevezem maszkolásnak.
>
> A modellnek a megmaradt információk alapján kell megtanulnia helyreállítani a teljes eredeti adatsort.
>
> A neurális hálózat első része az enkóder, amely a bemeneti adatokból egy tömörebb belső reprezentációt készít.
>
> Ebben a reprezentációban a modell az adatok közötti fontos összefüggéseket próbálja megtanulni.
>
> A hálózat második része a dekóder, amely ebből a tömörített információból próbálja helyreállítani az eredeti adatokat, beleértve a maszkolt értéket is.
>
> A kimeneten tehát egy rekonstruált adatsort kapok, amelyet össze tudok hasonlítani az eredeti adatokkal.
>
> A kettő közötti eltérésből helyreállítási hibát, később pedig anomáliapontszámot tudok számítani.
>
> **FOGALMAK ÉS RÖVIDÍTÉSEK:**
> - Denoising Autoencoder – Zajmentesítő autoenkóder (DAE)
> - Masked Denoising Autoencoder – Maszkolt, zajmentesítő autoenkóder (Masked DAE)
> - Masking – Maszkolás, bizonyos bemeneti értékek szándékos elrejtése.
> - Encoder – Kódoló, amely belső reprezentációt készít.
> - Latent Representation – Belső, tömörített reprezentáció.
> - Decoder – Dekódoló, amely megpróbálja helyreállítani az adatokat.
> - Reconstruction Error – Helyreállítási hiba.
>
> **ÁTVEZETÉS:**
> A következő dián egy konkrét számpéldán keresztül is bemutatom a működését.

---

<!-- @slide 07 Masked DAE működés -->
<!-- @contain -->

![Dia 07](assets/presentation-2/full/slide-07.svg)

<!-- @note -->
> **ELMONDANDÓ SZÖVEG:**
> A példában három eredeti értékem van: 12, 80 és 34.
>
> A tanítás során a középső értéket, vagyis a 80-at szándékosan maszkolom. A modell így a módosított adatokat kapja bemenetként.
>
> Az enkóder és a dekóder működése után a modell a példában 13-at, 78-at és 33-at ad vissza.
>
> Látható, hogy nem sikerült pontosan helyreállítania az eredeti adatokat, de megközelítette azokat.
>
> Ennek számszerűsítésére az átlagos négyzetes hibát, vagyis az MSE-t használom.
>
> Kivonom egymásból az eredeti és a helyreállított értékeket, a különbségeket négyzetre emelem, majd kiszámítom az átlagukat.
>
> Ebben a példában az értékek négyzete 1, 4 és 1, ezek összege 6, amelyet hárommal elosztva 2-es MSE-t kapok.
>
> A tanítás során a modell a hálózat súlyainak módosításával próbálja ezt a hibát minimalizálni.
>
> Mivel kizárólag normális hálózati adatokon tanítom be, azt szeretném elérni, hogy a normális forgalmat alacsony hibával állítsa helyre.
>
> A felismerés során már teljes, nem szándékosan maszkolt bemenetet adok a modellnek.
>
> Ha egy szokatlan hálózati eseményt nehezebben tud helyreállítani, akkor magasabb anomáliapontszámot kaphatok.
>
> A cél tehát nem az, hogy minden adatot tökéletesen rekonstruáljon, hanem hogy a normális és rendellenes események között megfelelő különbség alakuljon ki.
>
> **FOGALMAK ÉS RÖVIDÍTÉSEK:**
> - Mean Squared Error – Átlagos négyzetes hiba (MSE)
> - Denoising Autoencoder – Zajmentesítő autoenkóder (DAE)
> - Loss Function – Veszteségfüggvény.
> - Neural Network Weights – A neurális hálózat súlyai.
> - Training – Modelltanítás.
> - Inference – A betanított modell alkalmazása új adatokra.
>
> **ÁTVEZETÉS:**
> A másik kiválasztott modell ettől eltérő tanulási elven működik.

---

<!-- @slide 08 NeuTraL felépítés -->
<!-- @contain -->

![Dia 08](assets/presentation-2/full/slide-08.svg)

<!-- @note -->
> **ELMONDANDÓ SZÖVEG:**
> A másik önfelügyelt gépi tanulási modell a Neural Transformation Learning for Anomaly Detection, röviden NeuTraL AD, amely magyarul neurális átalakítások tanulásán alapuló anomáliafelismerést jelent.
>
> Ennek a működése annyiban tér el az előző modelltől, hogy nem egy kisatírozott adatot próbál minél kisebb hibával helyreállítani.
>
> Az eredeti adatot változatlanul hagyja, mellette pedig több, a modell által megtanult átalakítást alkalmaz.
>
> Így rendelkezésére áll az eredeti hálózati adat és annak több átalakított változata.
>
> Ezeket ugyanazon a közös kódolón vezeti keresztül, amely összehasonlítható belső reprezentációkat készít belőlük.
>
> A tanítás során a modell arra törekszik, hogy az átalakított változatok kapcsolódjanak az eredeti adathoz, miközben egymástól megfelelően megkülönböztethetők maradnak.
>
> A modell tehát nem az eredeti számértékeket próbálja rekonstruálni, hanem az eredeti és átalakított adatok közötti viszonyokat tanulja meg.
>
> Ezekből a viszonyokból később anomáliapontszámot tud számítani.
>
> **FOGALMAK ÉS RÖVIDÍTÉSEK:**
> - Neural Transformation Learning for Anomaly Detection – Neurális átalakítások tanulásán alapuló anomáliafelismerés (NeuTraL AD)
> - Neural Transformation – Neurális hálózat által megtanult adatátalakítás.
> - Shared Encoder – Közös kódoló.
> - Contrastive Learning – Kontrasztív tanulás.
> - Deterministic Contrastive Loss – Determinisztikus kontrasztív veszteség (DCL)
>
> **ÁTVEZETÉS:**
> Ezt a működési elvet is bemutatom egy egyszerűsített számpéldán.

---

<!-- @slide 09 NeuTraL működés -->
<!-- @contain -->

![Dia 09](assets/presentation-2/full/slide-09.svg)

<!-- @note -->
> **ELMONDANDÓ SZÖVEG:**
> Ebben a példában az eredeti hálózati adat három értéke 10, 20 és 30.
>
> A modell ebből különböző átalakított változatokat készít.
>
> Az első átalakítás eredménye például 11, 18 és 30, a másodiké pedig 8, 24 és 27.
>
> Az eredeti és az átalakított adatok ugyanazon a közös kódolón haladnak keresztül, majd a modell megvizsgálja az így létrejött belső reprezentációk közötti kapcsolatokat.
>
> Mivel ezt a modellt is kizárólag normális hálózati adatokon tanítom be, a normális forgalomra jellemző viszonyokat próbálja megtanulni.
>
> Ha egy új hálózati esemény esetében ezek a viszonyok eltérnek a megszokottól, akkor az esemény magasabb anomáliapontszámot kaphat.
>
> A dián két különböző esemény lehetséges pontszámát szemléltetem.
>
> Egy 0,15-ös alacsony pontszám például megszokott mintázatra utalhat, míg egy 1,80-as magasabb pontszám gyanús eseményre.
>
> Ezek szemléltető értékek. A tényleges döntést a modellhez meghatározott küszöbérték alapján fogom meghozni.
>
> A lényegi különbség tehát az, hogy míg a Masked DAE a helyreállítási hibát, addig a NeuTraL AD a megtanult hasonlósági viszonyokat használja az anomáliapontszám meghatározásához.
>
> **FOGALMAK ÉS RÖVIDÍTÉSEK:**
> - Neural Transformation Learning for Anomaly Detection – Neurális átalakítások tanulásán alapuló anomáliafelismerés (NeuTraL AD)
> - Deterministic Contrastive Loss – Determinisztikus kontrasztív veszteség (DCL)
> - Similarity – Hasonlóság.
> - Anomaly Score – Anomáliapontszám.
> - Threshold – Döntési küszöbérték.
>
> **ÁTVEZETÉS:**
> Miután bemutattam a két modell működését, térjünk rá arra, hogyan fogom őket összehasonlítani.

---

<!-- @slide 10 Összehasonlítás -->
<!-- @contain -->

![Dia 10](assets/presentation-2/full/slide-10.svg)

<!-- @note -->
> **ELMONDANDÓ SZÖVEG:**
> A két modellt azonos előfeldolgozott adatokon és azonos mérési feltételek mellett szeretném összehasonlítani.
>
> Először mindkét modellt kizárólag normális hálózati forgalmon tanítom be.
>
> Ezután a validációs halmaz segítségével külön-külön meghatározom a két modellhez tartozó küszöbértéket.
>
> Erre azért van szükség, mert a két modell eltérő módszerrel számítja ki az anomáliapontszámokat, így azok nem feltétlenül azonos skálán mozognak.
>
> Végül mindkét modellt egy független, normális és támadási eseményeket egyaránt tartalmazó teszthalmazon értékelem.
>
> A kiértékelést négy fő szempont alapján végzem el.
>
> Az első a Recall, amely azt mutatja meg, hogy az összes tényleges támadásból mennyit sikerült felismernie a modellnek.
>
> A második a False Positive Rate, vagyis a téves pozitív arány. Ez azt mutatja meg, hogy az összes normális hálózati eseményből mennyit jelölt meg tévesen gyanúsként a modell.
>
> Az AUROC segítségével azt vizsgálom, hogy különböző küszöbértékek mellett mennyire jól különíthetők el a normális és támadási események.
>
> Az Average Precision pedig azt mutatja meg összesítve, hogy a modell mennyire eredményesen rangsorolja a támadásokat úgy, hogy közben figyelembe veszi a téves riasztásokat is.
>
> Nyilván az sem utolsó szempont, hogy mindez mennyi időbe telik, illetve milyen számítási erőforrásokat igényel.
>
> Ezért a felismerési eredmények mellett a futási időt és a memóriaigényt is összehasonlítom, lehetőség szerint azonos hardveren.
>
> A célom annak megállapítása, hogy a két modell milyen előnyökkel és hátrányokkal rendelkezik hálózatbiztonsági alkalmazás esetén.
>
> **FOGALMAK ÉS RÖVIDÍTÉSEK:**
> - Training Set – Tanítóhalmaz.
> - Validation Set – Validációs halmaz.
> - Test Set – Teszthalmaz.
> - True Positive – Helyesen felismert támadás (TP)
> - True Negative – Helyesen felismert normális esemény (TN)
> - False Positive – Téves riasztás (FP)
> - False Negative – Fel nem ismert támadás (FN)
> - True Positive Rate – Valódi pozitív arány, más néven Recall (TPR)
> - False Positive Rate – Téves pozitív arány (FPR)
> - Receiver Operating Characteristic – A felismerési és téves riasztási arány kapcsolatát ábrázoló görbe (ROC)
> - Area Under the Receiver Operating Characteristic Curve – Az ROC-görbe alatti terület (AUROC)
> - Average Precision – A Precision–Recall kapcsolat összefoglaló mérőszáma (AP)
> - Precision – A riasztások között található tényleges támadások aránya.
> - Random Access Memory – Operatív memória (RAM)
> - Video Random Access Memory – Grafikus memória (VRAM)
>
> **ÁTVEZETÉS:**
> A következőkben bemutatom, hogy technikailag hogyan építeném be mindezt a tervezett alkalmazásba.

---

<!-- @slide 11 Rétegek -->
<!-- @contain -->

![Dia 11](assets/presentation-2/full/slide-11.svg)

<!-- @note -->
> **ELMONDANDÓ SZÖVEG:**
> Az alkalmazást technikai szempontból három fő rétegre bontottam.
>
> Az első az adatkezelési réteg, amely a hálózati adatok betöltéséért, ellenőrzéséért, tisztításáért és skálázásáért felel.
>
> Ennek a kimenete egy megfelelően előfeldolgozott adathalmaz, amelyet már át tudok adni a modelleknek.
>
> A második a gépi tanulási réteg, amelyben a Masked DAE és a NeuTraL AD működik majd.
>
> Ez a réteg felel a modellek betanításáért, az anomáliapontszámok kiszámításáért és a kiértékelésért.
>
> A harmadik a megjelenítési réteg, amely a modell eredményeit a felhasználó számára értelmezhető formában jeleníti meg, valamint lehetőséget biztosít a szűrésre és az exportálásra.
>
> Azért választottam ezt a réteges felépítést, mert így az egyes komponenseket egymástól elkülönítve tudom fejleszteni, tesztelni és szükség esetén módosítani.
>
> **FOGALMAK ÉS RÖVIDÍTÉSEK:**
> - Data Layer – Adatkezelési réteg.
> - Machine Learning Layer – Gépi tanulási réteg.
> - Presentation Layer – Megjelenítési réteg.
> - User Interface – Felhasználói felület (UI)
> - Modular Architecture – Moduláris rendszerarchitektúra.
>
> **ÁTVEZETÉS:**
> A következő dián a konkrét modulokat és a közöttük lévő adatáramlást mutatom be.

---

<!-- @slide 12 Architektúra -->
<!-- @contain -->

![Dia 12](assets/presentation-2/full/slide-12.svg)

<!-- @note -->
> **ELMONDANDÓ SZÖVEG:**
> A konkrét rendszerarchitektúrában a hálózati adatok CSV vagy Parquet fájlformátumban érkeznek.
>
> Ezeket az adatfeldolgozó modul fogadja, ahol a pandas, a NumPy és a RobustScaler segítségével végzem el a szükséges előfeldolgozási műveleteket.
>
> Az így feldolgozott adatokat mindkét modell számára felhasználható formában biztosítom.
>
> A Masked DAE és a NeuTraL AD megvalósításához a PyTorch keretrendszert tervezem alkalmazni.
>
> Mindkét modell saját anomáliapontszámokat állít elő, amelyeket a kiértékelési modul dolgoz fel.
>
> Ebben a modulban történik a küszöbértékek alkalmazása és a különböző mérőszámok kiszámítása.
>
> Végül az eredményeket a Streamlit felhasználói felületen jelenítem meg, ahol az anomáliák megtekinthetők, szűrhetők és exportálhatók lesznek.
>
> A Python biztosítja az egységes fejlesztési környezetet, a GitHub és a pytest pedig a fejlesztés követhetőségét és tesztelhetőségét.
>
> **FOGALMAK ÉS RÖVIDÍTÉSEK:**
> - Comma-Separated Values – Vesszővel elválasztott értékek (CSV)
> - Apache Parquet – Oszloporientált adattárolási formátum.
> - PyTorch – Neurális hálózatok fejlesztésére szolgáló gépi tanulási keretrendszer.
> - RobustScaler – Robusztus skálázási módszer.
> - User Interface – Felhasználói felület (UI)
>
> **ÁTVEZETÉS:**
> A következő dián részletesebben is bemutatom, miért ezeket a technológiákat választottam.

---

<!-- @slide 13 Technológiák -->
<!-- @contain -->

![Dia 13](assets/presentation-2/full/slide-13.svg)

<!-- @note -->
> **ELMONDANDÓ SZÖVEG:**
> Az egységes fejlesztési környezethez a Pythont választottam, mivel az adatfeldolgozáshoz, a gépi tanuláshoz és a felületfejlesztéshez szükséges eszközök egyaránt rendelkezésre állnak hozzá.
>
> Az adatfeldolgozáshoz a pandas segítségével kezelem a táblázatos adatokat, a NumPy pedig a numerikus számításokhoz és a tömbök hatékony kezeléséhez szükséges.
>
> Az egyedi neurális hálózatok megvalósításához a PyTorch-ot választottam, mert rugalmasan tudom kialakítani a modellek felépítését, valamint támogatja az automatikus gradiensszámítást és a grafikus processzoron történő tanítást is.
>
> A scikit-learn könyvtárat elsősorban a skálázáshoz és a kiértékelési mérőszámok kiszámításához fogom használni.
>
> Az adattárolásnál a CSV mellett a Parquet formátumot is alkalmaznám, mivel oszloporientált tárolási módja és tömörítése előnyös lehet nagyobb adathalmazok esetén.
>
> A megjelenítéshez a Streamlitet választottam, mert Pythonból viszonylag egyszerűen tudok interaktív, grafikonokat és táblázatokat tartalmazó elemzőfelületet készíteni.
>
> Az automatizált tesztelést a pytest segítségével végzem majd, a GitHub pedig a verziókezelést, a dokumentáció tárolását és a fejlesztés nyomon követését biztosítja.
>
> **FOGALMAK ÉS RÖVIDÍTÉSEK:**
> - Python – Általános célú programozási nyelv.
> - pandas – Táblázatos adatfeldolgozó Python-könyvtár.
> - NumPy – Numerikus számításokra szolgáló Python-könyvtár.
> - PyTorch – Gépi és mélytanulási keretrendszer.
> - scikit-learn – Gépi tanulási, előfeldolgozási és kiértékelési könyvtár.
> - Apache Parquet – Oszloporientált adattárolási formátum.
> - Streamlit – Interaktív webes adatalkalmazások fejlesztésére szolgáló Python-keretrendszer.
> - pytest – Automatizált Python-tesztelési keretrendszer.
> - Version Control – Verziókezelés.
> - Central Processing Unit – Központi feldolgozóegység (CPU)
> - Graphics Processing Unit – Grafikus feldolgozóegység (GPU)
> - Automatic Differentiation – Automatikus deriválás, illetve gradiensszámítás.
>
> **ÁTVEZETÉS:**
> Ezekre a technológiákra épülne a következő dián látható tervezett felhasználói felület.

---

<!-- @slide 14 Felület -->
<!-- @contain -->

![Dia 14](assets/presentation-2/full/slide-14.svg)

<!-- @note -->
> **ELMONDANDÓ SZÖVEG:**
> Itt látható az alkalmazásom jelenlegi vizuális terve, amelyet négy fő képernyőre bontottam.
>
> Az első az adathalmaz nézete, ahol lehetőség lesz a hálózati adatok betöltésére, valamint azok oszlopainak és értékeinek áttekintésére.
>
> A második az előfeldolgozási felület, ahol követhető lesz az adatellenőrzés, a tisztítás, a felosztás és a skálázás folyamata.
>
> A harmadik a modellek nézete, ahol a két kiválasztott modellt lehet majd futtatni, illetve az eredményeiket különböző grafikonok és mérőszámok segítségével összehasonlítani.
>
> A negyedik az anomáliák nézete, ahol a felismert gyanús hálózati események, azok anomáliapontszámai és a hozzájuk tartozó információk jelennek meg.
>
> Itt keresési, szűrési és exportálási lehetőséget is tervezek biztosítani.
>
> A célom egy olyan áttekinthető elemzőfelület kialakítása, amelyen a teljes folyamat az adatok betöltésétől egészen az eredmények megtekintéséig követhető lesz.
>
> **FOGALMAK ÉS RÖVIDÍTÉSEK:**
> - User Interface – Felhasználói felület (UI)
> - User Experience – Felhasználói élmény (UX)
> - Dashboard – Elemző- és áttekintőfelület.
> - Wireframe – Felületi drótváz, látványterv.
> - Data Visualization – Adatvizualizáció.
>
> **ÁTVEZETÉS:**
> Végezetül bemutatom, milyen lépésekben szeretném megvalósítani ezt a következő félévben.

---

<!-- @slide 15 Megvalósítás -->
<!-- @contain -->

![Dia 15](assets/presentation-2/full/slide-15.svg)

<!-- @note -->
> **ELMONDANDÓ SZÖVEG:**
> A terveim szerint a második félévben négy fő lépésben fogok haladni.
>
> Először előkészítem a kiválasztott adathalmazt, és megvalósítom a tisztítási, felosztási és skálázási folyamatot.
>
> A második lépésben megvalósítom és betanítom a két önfelügyelt modellt.
>
> A harmadik lépésben elvégzem a tudományos kiértékelést, vagyis a korábban bemutatott mérőszámok alapján összehasonlítom a modellek teljesítményét.
>
> Végül kidolgozom az alkalmazás teljes felhasználói felületét és felhasználói élményét, integrálom az elkészült komponenseket, majd elvégzem a szükséges tesztelést és dokumentációt.
>
> A félév végére tehát egy működő, tesztelt és dokumentált alkalmazást szeretnék elkészíteni, amelyben a két modell eredményei is összehasonlíthatók.
>
> **FOGALMAK ÉS RÖVIDÍTÉSEK:**
> - Implementation – Megvalósítás.
> - Model Training – Modelltanítás.
> - Evaluation – Kiértékelés.
> - System Integration – Rendszerintegráció.
> - User Interface – Felhasználói felület (UI)
> - User Experience – Felhasználói élmény (UX)
>
> **ÁTVEZETÉS:**
> Zárásként még szeretném bemutatni a projekt főbb technikai kockázatait.

---

<!-- @slide 16 Kockázatok -->
<!-- @contain -->

![Dia 16](assets/presentation-2/full/slide-16.svg)

<!-- @note -->
> **ELMONDANDÓ SZÖVEG:**
> A projekt megtervezése során természetesen a lehetséges technikai problémákat és kockázatokat is figyelembe vettem.
>
> Az első az adatminőség, amelyet megfelelő adatellenőrzéssel és tisztítással szeretnék biztosítani.
>
> A második az adatszivárgás, amely ebben az esetben azt jelenti, hogy a modell olyan információhoz jutna hozzá a tanítás során, amelynek csak a validáció vagy a tesztelés során lenne szabad rendelkezésre állnia.
>
> Ezt az adathalmazok megfelelő elkülönítésével szeretném elkerülni.
>
> A következő kockázat a túl sok téves riasztás, amelyet a modellekhez külön meghatározott validációs küszöbértékekkel próbálok kezelni.
>
> Mivel elsősorban az otthoni számítógépemen fogom végezni a fejlesztést, az erőforrásigény is fontos szempont. Ezt teljesítményméréssel és szükség esetén optimalizálással kezelem majd.
>
> Végül azt is szeretném megvizsgálni, hogy a modellek mennyire képesek a tanítás során nem látott, szokatlan hálózati események felismerésére.
>
> Összességében tehát a projektem végső célja egy működő hálózati anomáliafelismerő alkalmazás elkészítése, valamint két eltérő önfelügyelt gépi tanulási modell tudományos összehasonlítása.
>
> Köszönöm szépen a figyelmet!
>
> **FOGALMAK ÉS RÖVIDÍTÉSEK:**
> - Data Quality – Adatminőség.
> - Data Leakage – Gépi tanulási adatszivárgás.
> - False Positive Rate – Téves pozitív arány (FPR)
> - Threshold Calibration – Küszöbérték meghatározása.
> - Generalization – Általánosítási képesség.
> - Optimization – Optimalizálás.
> - Self-Supervised Learning – Önfelügyelt tanulás (SSL)
