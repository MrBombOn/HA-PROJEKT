# Presentation 2 — Teljes elmondandó szöveg (owner véglegesített jegyzetek)

> Telefonos / kanonikus jegyzet: [`presentation-2-mobile-notes.md`](presentation-2-mobile-notes.md)

---

## A) Teljes beszéd (16 rész)

### 01. Címdia
Sziasztok, jó napot kívánok!

A mai prezentációmban a hálózati anomáliák önfelügyelt gépi tanulással történő felismerését, azon belül pedig a projektem kezdeti technikai javaslatát fogom bemutatni.

Az előző prezentációhoz képest most sokkal nagyobb hangsúlyt helyezek a technikai részletekre, a kiválasztott modellek működésére és az alkalmazás tervezett felépítésére.

### 02. A funkcionális tervtől a technikai megvalósításig
Az első prezentációmban már bemutattam a projektem alapvető céljait, funkcióit és követelményeit, több-kevesebb sikerrel.

Azóta a témavezetői visszajelzések alapján átdolgoztam a prezentáció felépítését, és több időt, illetve energiát fordítottam a projekt technikai részleteinek megértésére.

A kutatásomat kizárólag önfelügyelt gépi tanulási módszerekre szűkítettem. Ennek során utánanéztem a megfelelő modelleknek, a felhasználható hálózati adatoknak, azok előfeldolgozásának, valamint a megvalósításhoz szükséges technológiáknak.

Jelenleg tehát ott tartok, hogy rendelkezem egy részletes technikai megvalósítási és kiértékelési tervvel, amelyet most szeretnék bemutatni.

### 03. Követelmények és megvalósításuk
A követelményeket két fő csoportra bontottam: funkcionális és nem funkcionális követelményekre.

A funkcionális követelményeknél az adatfeldolgozást automatikus ellenőrzéssel és tisztítással szeretném megoldani.

Az anomáliafelismeréshez két önfelügyelt modellt választottam ki, amelyeket egységes mérési módszer segítségével fogok összehasonlítani.

A nem funkcionális követelményeknél a megbízhatóságot automatizált tesztekkel és adatellenőrzéssel szeretném növelni.

Mentett konfigurációkkal biztosítom majd, hogy azonos körülmények között a kísérleteim megismételhetők, az eredmények pedig ellenőrizhetők legyenek.

Mivel a projektet elsősorban az otthoni számítógépemen fogom fejleszteni és tesztelni, az erőforrás-hatékonyságot is figyelembe vettem. Ennek egyik megoldása a kötegelt adatfeldolgozás, vagyis nem szükséges egyszerre az egész adathalmazt a memóriába töltenem.

### 04. Adathalmaz és előfeldolgozás
A projektemben elsősorban hálózati Flow-adatokat szeretnék elemezni, ugyanis ezek szolgáltatják számomra a szükséges információkat.

Egy hálózati Packet, vagyis csomag többek között fejléceket és továbbított adatokat tartalmaz. Ezzel szemben egy hálózati Flow az összetartozó csomagokból álló hálózati kommunikáció összefoglalója.

Számomra nem a csomagok konkrét tartalma lesz az elsődleges, hanem például a hálózati forgalom időtartama, a csomagok száma és az átvitt bájtok mennyisége.

A projektemhez a Canadian Institute for Cybersecurity által publikált CIC-IDS2017 adathalmazt választottam, amely normális és támadási hálózati forgalmat egyaránt tartalmaz.

Az adathalmaz rekordjaihoz címkék is tartoznak, amelyek megmutatják, hogy az adott esemény normális forgalomhoz vagy támadáshoz tartozik.

Ezeket a nyers adatokat először meg kell tisztítanom. Ennek során ellenőrzöm és kezelem a hibás, hiányos, érvénytelen vagy duplikált rekordokat.

Ezután felosztom az adatokat három különálló halmazra: tanító-, validációs és teszthalmazra.

A következő lépés a skálázás, amely azért szükséges, mert a különböző hálózati jellemzők számértékei jelentősen eltérhetnek egymástól.

Ehhez a RobustScaler nevű módszert fogom alkalmazni, amely a medián és az interkvartilis terjedelem segítségével hozza összehasonlíthatóbb nagyságrendre az értékeket.

A skálázó paramétereit kizárólag a normális tanítóadatokból számítom ki.

Végül az előfeldolgozott adatokat átadom a modelleknek, amelyek megtanulják a normális hálózati mintázatokat, majd anomáliapontszámokat számítanak.

A címkéket nem adom át a modellek bemeneti jellemzőiként, hiszen akkor lényegében előre megadnám nekik a keresett választ.

A címkéket csak a normális tanító- és validációs adatok kiválasztásához, illetve a végső kiértékeléshez használom.

### 05. Önfelügyelt tanulás a projektben
Tehát létrejött egy előfeldolgozott, kizárólag normális hálózati eseményeket tartalmazó tanítóhalmaz.

Ezt két különböző önfelügyelt tanulási módszerhez fogom felhasználni.

Az önfelügyelt tanulás lényege, hogy a modell tanulási feladatát magából az adatból állítom elő. Nem mondom meg neki előre, hogy egy adott hálózati esemény támadás-e.

A célom az, hogy a modell megtanulja, milyen összefüggések és mintázatok jellemzők a normális hálózati forgalomra.

Erre két különböző módszert választottam ki.

Az első a Masked Denoising Autoencoder, amely rekonstrukciós, vagyis helyreállítási módszerrel tanul.

A második a NeuTraL AD, amely kontrasztív, vagyis összehasonlításon alapuló módszert alkalmaz.

Ezt a két eltérő tanulási megközelítést fogom összehasonlítani.

### 06. Masked Denoising Autoencoder – Felépítés
A maszkolt, zajmentesítő autoenkóder működésének lényege, hogy a tanítás során a bemeneti adatok bizonyos értékeit szándékosan elrejtem, úgymond kisatírozom. Ezt nevezem maszkolásnak.

A modellnek a megmaradt információk alapján kell megtanulnia helyreállítani a teljes eredeti adatsort.

A neurális hálózat első része az enkóder, amely a bemeneti adatokból egy tömörebb belső reprezentációt készít.

Ebben a reprezentációban a modell az adatok közötti fontos összefüggéseket próbálja megtanulni.

A hálózat második része a dekóder, amely ebből a tömörített információból próbálja helyreállítani az eredeti adatokat, beleértve a maszkolt értéket is.

A kimeneten tehát egy rekonstruált adatsort kapok, amelyet össze tudok hasonlítani az eredeti adatokkal.

A kettő közötti eltérésből helyreállítási hibát, később pedig anomáliapontszámot tudok számítani.

### 07. Masked DAE – Működés számpéldával
A példában három eredeti értékem van: 12, 80 és 34.

A tanítás során a középső értéket, vagyis a 80-at szándékosan maszkolom. A modell így a módosított adatokat kapja bemenetként.

Az enkóder és a dekóder működése után a modell a példában 13-at, 78-at és 33-at ad vissza.

Látható, hogy nem sikerült pontosan helyreállítania az eredeti adatokat, de megközelítette azokat.

Ennek számszerűsítésére az átlagos négyzetes hibát, vagyis az MSE-t használom.

Kivonom egymásból az eredeti és a helyreállított értékeket, a különbségeket négyzetre emelem, majd kiszámítom az átlagukat.

Ebben a példában az értékek négyzete 1, 4 és 1, ezek összege 6, amelyet hárommal elosztva 2-es MSE-t kapok.

A tanítás során a modell a hálózat súlyainak módosításával próbálja ezt a hibát minimalizálni.

Mivel kizárólag normális hálózati adatokon tanítom be, azt szeretném elérni, hogy a normális forgalmat alacsony hibával állítsa helyre.

A felismerés során már teljes, nem szándékosan maszkolt bemenetet adok a modellnek.

Ha egy szokatlan hálózati eseményt nehezebben tud helyreállítani, akkor magasabb anomáliapontszámot kaphatok.

A cél tehát nem az, hogy minden adatot tökéletesen rekonstruáljon, hanem hogy a normális és rendellenes események között megfelelő különbség alakuljon ki.

### 08. NeuTraL AD – Felépítés
A másik önfelügyelt gépi tanulási modell a Neural Transformation Learning for Anomaly Detection, röviden NeuTraL AD, amely magyarul neurális átalakítások tanulásán alapuló anomáliafelismerést jelent.

Ennek a működése annyiban tér el az előző modelltől, hogy nem egy kisatírozott adatot próbál minél kisebb hibával helyreállítani.

Az eredeti adatot változatlanul hagyja, mellette pedig több, a modell által megtanult átalakítást alkalmaz.

Így rendelkezésére áll az eredeti hálózati adat és annak több átalakított változata.

Ezeket ugyanazon a közös kódolón vezeti keresztül, amely összehasonlítható belső reprezentációkat készít belőlük.

A tanítás során a modell arra törekszik, hogy az átalakított változatok kapcsolódjanak az eredeti adathoz, miközben egymástól megfelelően megkülönböztethetők maradnak.

A modell tehát nem az eredeti számértékeket próbálja rekonstruálni, hanem az eredeti és átalakított adatok közötti viszonyokat tanulja meg.

Ezekből a viszonyokból később anomáliapontszámot tud számítani.

### 09. NeuTraL AD – Működés példával
Ebben a példában az eredeti hálózati adat három értéke 10, 20 és 30.

A modell ebből különböző átalakított változatokat készít.

Az első átalakítás eredménye például 11, 18 és 30, a másodiké pedig 8, 24 és 27.

Az eredeti és az átalakított adatok ugyanazon a közös kódolón haladnak keresztül, majd a modell megvizsgálja az így létrejött belső reprezentációk közötti kapcsolatokat.

Mivel ezt a modellt is kizárólag normális hálózati adatokon tanítom be, a normális forgalomra jellemző viszonyokat próbálja megtanulni.

Ha egy új hálózati esemény esetében ezek a viszonyok eltérnek a megszokottól, akkor az esemény magasabb anomáliapontszámot kaphat.

A dián két különböző esemény lehetséges pontszámát szemléltetem.

Egy 0,15-ös alacsony pontszám például megszokott mintázatra utalhat, míg egy 1,80-as magasabb pontszám gyanús eseményre.

Ezek szemléltető értékek. A tényleges döntést a modellhez meghatározott küszöbérték alapján fogom meghozni.

A lényegi különbség tehát az, hogy míg a Masked DAE a helyreállítási hibát, addig a NeuTraL AD a megtanult hasonlósági viszonyokat használja az anomáliapontszám meghatározásához.

### 10. Modellek összehasonlítása és kiértékelése
A két modellt azonos előfeldolgozott adatokon és azonos mérési feltételek mellett szeretném összehasonlítani.

Először mindkét modellt kizárólag normális hálózati forgalmon tanítom be.

Ezután a validációs halmaz segítségével külön-külön meghatározom a két modellhez tartozó küszöbértéket.

Erre azért van szükség, mert a két modell eltérő módszerrel számítja ki az anomáliapontszámokat, így azok nem feltétlenül azonos skálán mozognak.

Végül mindkét modellt egy független, normális és támadási eseményeket egyaránt tartalmazó teszthalmazon értékelem.

A kiértékelést négy fő szempont alapján végzem el.

Az első a Recall, amely azt mutatja meg, hogy az összes tényleges támadásból mennyit sikerült felismernie a modellnek.

A második a False Positive Rate, vagyis a téves pozitív arány. Ez azt mutatja meg, hogy az összes normális hálózati eseményből mennyit jelölt meg tévesen gyanúsként a modell.

Az AUROC segítségével azt vizsgálom, hogy különböző küszöbértékek mellett mennyire jól különíthetők el a normális és támadási események.

Az Average Precision pedig azt mutatja meg összesítve, hogy a modell mennyire eredményesen rangsorolja a támadásokat úgy, hogy közben figyelembe veszi a téves riasztásokat is.

Nyilván az sem utolsó szempont, hogy mindez mennyi időbe telik, illetve milyen számítási erőforrásokat igényel.

Ezért a felismerési eredmények mellett a futási időt és a memóriaigényt is összehasonlítom, lehetőség szerint azonos hardveren.

A célom annak megállapítása, hogy a két modell milyen előnyökkel és hátrányokkal rendelkezik hálózatbiztonsági alkalmazás esetén.

### 11. Az alkalmazás technikai felépítése
Az alkalmazást technikai szempontból három fő rétegre bontottam.

Az első az adatkezelési réteg, amely a hálózati adatok betöltéséért, ellenőrzéséért, tisztításáért és skálázásáért felel.

Ennek a kimenete egy megfelelően előfeldolgozott adathalmaz, amelyet már át tudok adni a modelleknek.

A második a gépi tanulási réteg, amelyben a Masked DAE és a NeuTraL AD működik majd.

Ez a réteg felel a modellek betanításáért, az anomáliapontszámok kiszámításáért és a kiértékelésért.

A harmadik a megjelenítési réteg, amely a modell eredményeit a felhasználó számára értelmezhető formában jeleníti meg, valamint lehetőséget biztosít a szűrésre és az exportálásra.

Azért választottam ezt a réteges felépítést, mert így az egyes komponenseket egymástól elkülönítve tudom fejleszteni, tesztelni és szükség esetén módosítani.

### 12. Rendszerarchitektúra
A konkrét rendszerarchitektúrában a hálózati adatok CSV vagy Parquet fájlformátumban érkeznek.

Ezeket az adatfeldolgozó modul fogadja, ahol a pandas, a NumPy és a RobustScaler segítségével végzem el a szükséges előfeldolgozási műveleteket.

Az így feldolgozott adatokat mindkét modell számára felhasználható formában biztosítom.

A Masked DAE és a NeuTraL AD megvalósításához a PyTorch keretrendszert tervezem alkalmazni.

Mindkét modell saját anomáliapontszámokat állít elő, amelyeket a kiértékelési modul dolgoz fel.

Ebben a modulban történik a küszöbértékek alkalmazása és a különböző mérőszámok kiszámítása.

Végül az eredményeket a Streamlit felhasználói felületen jelenítem meg, ahol az anomáliák megtekinthetők, szűrhetők és exportálhatók lesznek.

A Python biztosítja az egységes fejlesztési környezetet, a GitHub és a pytest pedig a fejlesztés követhetőségét és tesztelhetőségét.

### 13. Technológiai döntések
Az egységes fejlesztési környezethez a Pythont választottam, mivel az adatfeldolgozáshoz, a gépi tanuláshoz és a felületfejlesztéshez szükséges eszközök egyaránt rendelkezésre állnak hozzá.

Az adatfeldolgozáshoz a pandas segítségével kezelem a táblázatos adatokat, a NumPy pedig a numerikus számításokhoz és a tömbök hatékony kezeléséhez szükséges.

Az egyedi neurális hálózatok megvalósításához a PyTorch-ot választottam, mert rugalmasan tudom kialakítani a modellek felépítését, valamint támogatja az automatikus gradiensszámítást és a grafikus processzoron történő tanítást is.

A scikit-learn könyvtárat elsősorban a skálázáshoz és a kiértékelési mérőszámok kiszámításához fogom használni.

Az adattárolásnál a CSV mellett a Parquet formátumot is alkalmaznám, mivel oszloporientált tárolási módja és tömörítése előnyös lehet nagyobb adathalmazok esetén.

A megjelenítéshez a Streamlitet választottam, mert Pythonból viszonylag egyszerűen tudok interaktív, grafikonokat és táblázatokat tartalmazó elemzőfelületet készíteni.

Az automatizált tesztelést a pytest segítségével végzem majd, a GitHub pedig a verziókezelést, a dokumentáció tárolását és a fejlesztés nyomon követését biztosítja.

### 14. Az alkalmazás felületi terve
Itt látható az alkalmazásom jelenlegi vizuális terve, amelyet négy fő képernyőre bontottam.

Az első az adathalmaz nézete, ahol lehetőség lesz a hálózati adatok betöltésére, valamint azok oszlopainak és értékeinek áttekintésére.

A második az előfeldolgozási felület, ahol követhető lesz az adatellenőrzés, a tisztítás, a felosztás és a skálázás folyamata.

A harmadik a modellek nézete, ahol a két kiválasztott modellt lehet majd futtatni, illetve az eredményeiket különböző grafikonok és mérőszámok segítségével összehasonlítani.

A negyedik az anomáliák nézete, ahol a felismert gyanús hálózati események, azok anomáliapontszámai és a hozzájuk tartozó információk jelennek meg.

Itt keresési, szűrési és exportálási lehetőséget is tervezek biztosítani.

A célom egy olyan áttekinthető elemzőfelület kialakítása, amelyen a teljes folyamat az adatok betöltésétől egészen az eredmények megtekintéséig követhető lesz.

### 15. A megvalósítás lépései
A terveim szerint a második félévben négy fő lépésben fogok haladni.

Először előkészítem a kiválasztott adathalmazt, és megvalósítom a tisztítási, felosztási és skálázási folyamatot.

A második lépésben megvalósítom és betanítom a két önfelügyelt modellt.

A harmadik lépésben elvégzem a tudományos kiértékelést, vagyis a korábban bemutatott mérőszámok alapján összehasonlítom a modellek teljesítményét.

Végül kidolgozom az alkalmazás teljes felhasználói felületét és felhasználói élményét, integrálom az elkészült komponenseket, majd elvégzem a szükséges tesztelést és dokumentációt.

A félév végére tehát egy működő, tesztelt és dokumentált alkalmazást szeretnék elkészíteni, amelyben a két modell eredményei is összehasonlíthatók.

### 16. Kockázatok és összefoglalás
A projekt megtervezése során természetesen a lehetséges technikai problémákat és kockázatokat is figyelembe vettem.

Az első az adatminőség, amelyet megfelelő adatellenőrzéssel és tisztítással szeretnék biztosítani.

A második az adatszivárgás, amely ebben az esetben azt jelenti, hogy a modell olyan információhoz jutna hozzá a tanítás során, amelynek csak a validáció vagy a tesztelés során lenne szabad rendelkezésre állnia.

Ezt az adathalmazok megfelelő elkülönítésével szeretném elkerülni.

A következő kockázat a túl sok téves riasztás, amelyet a modellekhez külön meghatározott validációs küszöbértékekkel próbálok kezelni.

Mivel elsősorban az otthoni számítógépemen fogom végezni a fejlesztést, az erőforrásigény is fontos szempont. Ezt teljesítményméréssel és szükség esetén optimalizálással kezelem majd.

Végül azt is szeretném megvizsgálni, hogy a modellek mennyire képesek a tanítás során nem látott, szokatlan hálózati események felismerésére.

Összességében tehát a projektem végső célja egy működő hálózati anomáliafelismerő alkalmazás elkészítése, valamint két eltérő önfelügyelt gépi tanulási modell tudományos összehasonlítása.

Köszönöm szépen a figyelmet!

---

## B) Fogalmak és átvezetések

A fogalmak és átvezetések a kanonikus [`presentation-2-mobile-notes.md`](presentation-2-mobile-notes.md) fájlban szerepelnek, diánkénti bontásban.
