# Prezentáció 2 — Mobil előadói jegyzetek (16 dia)

> **Használat telefonon:** Nyisd meg közvetlenül GitHubon, vagy használd a PowerMD Presenter Mode-ot (`00-project/04-presentation-2.md`). Ez a fájl **1:1-ben szinkronizált** a 16 dia `<!-- @note -->` blokkjaival.
>
> **Teljes elmondandó szöveg:** [`complete-presentation-2-script.md`](complete-presentation-2-script.md)  
> **16 fejezetes tananyag:** [`presentation-2-training.md`](presentation-2-training.md)  
> **45+ védési kérdés:** [`05-kerdesbank-es-vedesi-trening.md`](05-kerdesbank-es-vedesi-trening.md)

---

## 01. dia — Hálózati anomáliák felismerése önfelügyelt gépi tanulással

- **MIT MONDJAK EL?:** Jó napot kívánok. Horváth Ádám vagyok, a projektem azonosítója 2026-ST-02. A témám a hálózati anomáliák felismerése önfelügyelt gépi tanulással. Ma a kezdeti technikai javaslatomat mutatom be: mit fog tudni a rendszer, hogyan tanul két modell, és mi a következő félév terve.
- **EGYSZERŰEN EZT JELENTI:** Ez még nem egy kész, lemért alkalmazás. Ez a megvalósítás technikai terve.
- **FONTOS FOGALMAK:** *Self-Supervised Learning (SSL)* — önfelügyelt tanulás: a modell a saját adatából készít tanulófeladatot. Kiejtés: esz-esz-el.
- **HA A TANÁR VISSZAKÉRDEZ:** *Ez már le is van mérve?* — Nem. Ez az 1. féléves technikai javaslat; a teljes CIC-IDS2017 kísérlet a 2. félév feladata.
- **MIT NE ÁLLÍTSAK?:** Ne mondjam, hogy a rendszer már kész, vagy hogy már van teljes CIC-IDS2017 eredményünk.
- **ÁTVEZETÉS:** Kezdjük azzal, mi változott az első előadás óta.

---

## 02. dia — Mi változott az első előadás óta?

- **MIT MONDJAK EL?:** Az első előadás óta két fontos dolog történt. A témavezető jóváhagyta a CIC-IDS2017 adathalmazt, és kivettük az Isolation Forestet. Most már csak önfelügyelt modellekkel dolgozunk. Emellett mi magunk javasoltuk a két konkrét SSL modellt és a frissített technikai tervet.
- **EGYSZERŰEN EZT JELENTI:** Ami jóváhagyott, azt nem találjuk ki újra. Ami saját javaslat, azt világosan megjelöljük.
- **FONTOS FOGALMAK:** *Isolation Forest* — klasszikus fa-alapú anomáliadetektor, nem önfelügyelt tanulás. *CIC-IDS2017* — nyilvános hálózati forgalmi adathalmaz.
- **HA A TANÁR VISSZAKÉRDEZ:** *Miért került ki az Isolation Forest?* — Mert a végleges irány kizárólag önfelügyelt modelleket vár el, és az Isolation Forest nem ilyen.
- **MIT NE ÁLLÍTSAK?:** Ne mondjam, hogy az Isolation Forest rossz. Azt mondjam: módszertanilag nem illik a kizárólagos SSL irányhoz.
- **ÁTVEZETÉS:** Nézzük meg, mit fog tudni az alkalmazás.

---

## 03. dia — Mit fog tudni az alkalmazás?

- **MIT MONDJAK EL?:** Az alkalmazás hálózati adatokat vesz át, megtanulja a megszokott forgalmat, majd megjelöli a szokatlan eseményeket. Két modellt hasonlít össze. Fontos: passzív elemző eszköz. Nem kapcsol ki forgalmat, és nem dönt automatikusan a hálózat nevében.
- **EGYSZERŰEN EZT JELENTI:** Segít észrevenni a gyanús mintákat, de nem tűzfal.
- **FONTOS FOGALMAK:** *Anomália* — szokatlan esemény a megszokott forgalomhoz képest. *Passzív elemzés* — csak figyel és jelez, nem avatkozik be.
- **HA A TANÁR VISSZAKÉRDEZ:** *Blokkól majd a rendszer?* — Nem. Csak pontszámot és listát ad az elemzőnek.
- **MIT NE ÁLLÍTSAK?:** Ne ígérjek valós idejű védelmi rendszert vagy automatikus blokkolást.
- **ÁTVEZETÉS:** Most nézzük meg, hogyan használjuk majd.

---

## 04. dia — Hogyan használjuk majd?

- **MIT MONDJAK EL?:** A felhasználó négy lépésben dolgozik: betölti az adatot, előkészíti, lefuttatja a modelleket, majd átnézi a gyanús eseményeket. A funkcionális elvárás azt mondja meg, mit csináljon a rendszer. A nem-funkcionális azt, hogy hogyan: reprodukálhatóan, ellenőrizhetően, és lehetőleg átlagos gépen.
- **EGYSZERŰEN EZT JELENTI:** Először az adat, aztán a modellek, végül a lista.
- **FONTOS FOGALMAK:** *Funkcionális követelmény* — mit tud a rendszer. *Nem-funkcionális követelmény* — milyen minőségben működik.
- **HA A TANÁR VISSZAKÉRDEZ:** *Mi a legfontosabb szabály a tanításnál?* — A tanítóhalmazban ne legyen támadás.
- **MIT NE ÁLLÍTSAK?:** Ne soroljam fel az összes FR és NFR kódot. A lényeget mondjam el.
- **ÁTVEZETÉS:** Ehhez meg kell érteni, mi az önfelügyelt tanulás.

---

## 05. dia — Mi az önfelügyelt tanulás?

- **MIT MONDJAK EL?:** Az önfelügyelt tanulás azt jelenti, hogy a modell a saját adatából készít magának feladatot. Olyan ez, mintha egy mondatból kitakarnánk egy szót, és a környezetből kellene kitalálni. Hálózati adatnál ugyanez történik a forgalmi jellemzőkkel. Fontos: a benchmark címkéit a későbbi ellenőrzéshez használjuk, de a modell tanításához nem kell támadáscímke.
- **EGYSZERŰEN EZT JELENTI:** A modell magából az adatból tanul, nem ember által felcímkézett támadásokból.
- **FONTOS FOGALMAK:** *Self-Supervised Learning (SSL)* — önfelügyelt tanulás. *Címke* — ember által megadott helyes válasz, például „támadás” vagy „normál”.
- **HA A TANÁR VISSZAKÉRDEZ:** *Akkor a címkéket soha nem használjátok?* — Tanításkor nem. A teszthalmazon igen, hogy megmérjük, mennyire jó a rendszer.
- **MIT NE ÁLLÍTSAK?:** Ne mondjam, hogy a projektben sehol sincsenek címkék. A kiértékeléshez kellenek.
- **ÁTVEZETÉS:** Nézzük az első modellt.

---

## 06. dia — Első modell: tanulás hiányos adatokból

- **MIT MONDJAK EL?:** Az első modellünk egy olyan neurális hálózat, amely megtanulja helyreállítani a hiányos adatokat. Ez olyan, mintha egy mondatból eltávolítanánk egy szót, és a modellnek ki kellene találnia. Tanuláskor szándékosan elrontjuk az adat egy részét. Ellenőrzéskor viszont már a teljes adatot kapja, és megnézzük, mennyire tudja visszaadni. Ha nagy az eltérés, az esemény gyanús lehet, de ez önmagában még nem bizonyít támadást.
- **EGYSZERŰEN EZT JELENTI:** A modell a hiány pótlásából tanulja meg a normál forgalmat.
- **FONTOS FOGALMAK:** *Autoencoder (AE)* — automatikus kódoló: tömörít, majd visszaállít. Kiejtés: autóenkóder. *Masked Denoising Autoencoder (Masked DAE)* — maszkolt, zajálló autoencoder.
- **HA A TANÁR VISSZAKÉRDEZ:** *Miért kell hiányossá tenni az adatot?* — Hogy a modell ne csak átmásolja a számokat, hanem összefüggéseket tanuljon.
- **MIT NE ÁLLÍTSAK?:** Ne mondjam, hogy a nagy eltérés biztosan támadás. Csak gyanút jelez.
- **ÁTVEZETÉS:** A második modell másképp tanul.

---

## 07. dia — Második modell: tanulás összehasonlítással

- **MIT MONDJAK EL?:** A második modellünk a NeuTraL AD. Ez az eredeti adatból tanult módosításokat készít, majd összehasonlítja őket. Ha egy új esemény nem illik ebbe a tanult viszonyrendszerbe, magas pontszámot kap. Fontos: ez nem azt csinálja, hogy címkézett támadásokat magol be. Összehasonlítással tanul.
- **EGYSZERŰEN EZT JELENTI:** A modell azt figyeli, mennyire illeszkedik az új adat a tanult változatok viszonyához.
- **FONTOS FOGALMAK:** *NeuTraL AD* — Neural Transformation Learning for Anomaly Detection. *Anomáliapontszám* — szám, amely a gyanú mértékét fejezi ki.
- **HA A TANÁR VISSZAKÉRDEZ:** *Ez felügyelt osztályozó?* — Nem. Nem támadáscímkéken tanul.
- **MIT NE ÁLLÍTSAK?:** Ne mondjam el a teljes DCL képletet a dián. A részletek a tananyagban vannak.
- **ÁTVEZETÉS:** Miért van szükség mindkettőre?

---

## 08. dia — Miért két modellt használunk?

- **MIT MONDJAK EL?:** Azért használunk két modellt, mert két különböző módon tanulják meg a normál forgalmat. Az egyik hiányos adatot állít helyre, a másik tanult változatokat hasonlít össze. Ugyanazt az adatot és ugyanazokat a mérési szabályokat kapják. Nem döntjük el előre, melyik a jobb. Ezt a későbbi mérések fogják megmutatni.
- **EGYSZERŰEN EZT JELENTI:** Két út, ugyanaz a versenypálya.
- **FONTOS FOGALMAK:** *Benchmark* — egységes mérési feladat. *POC* — Proof of Concept, kis ellenőrző próba, nem teljes kísérlet.
- **HA A TANÁR VISSZAKÉRDEZ:** *Melyik a jobb modell?* — Még nem tudjuk. A 2. féléves mérések döntik el.
- **MIT NE ÁLLÍTSAK?:** Ne hirdessem egyiket sem győztesnek.
- **ÁTVEZETÉS:** Nézzük, milyen adatokkal dolgozunk.

---

## 09. dia — Milyen adatokkal dolgozunk?

- **MIT MONDJAK EL?:** A CIC-IDS2017 egy nyilvános adathalmaz hálózati forgalomról. Egy sor általában egy kapcsolat összefoglalója: mennyi ideig tartott, hány bájt ment át, hány csomag volt. Azért kell tisztítás, mert az ilyen adatokban lehetnek hibák és zaj. A korlátokat is dokumentáljuk. Fontos: nem találunk ki mérési eredményeket.
- **EGYSZERŰEN EZT JELENTI:** Valós forgalmi statisztikákkal dolgozunk, nem nyers videóval vagy képpel.
- **FONTOS FOGALMAK:** *Network flow* — hálózati kapcsolat összefoglalója. *IDS* — Intrusion Detection System, behatolásjelző rendszer.
- **HA A TANÁR VISSZAKÉRDEZ:** *Miért pont a CIC-IDS2017?* — Mert a témavezető ezt hagyta jóvá primer benchmarkként.
- **MIT NE ÁLLÍTSAK?:** Ne mondjak olyan pontosságokat vagy eredményeket, amelyeket még nem mértünk.
- **ÁTVEZETÉS:** Hogyan lesz ebből anomáliafelismerés?

---

## 10. dia — Hogyan ismerünk fel egy anomáliát?

- **MIT MONDJAK EL?:** Minden esemény kap egy anomáliapontszámot. A magasabb pontszám nagyobb gyanút jelent. A döntési vonalat külön, normál validációs adatból állítjuk be. Ami efelett van, azt megjelöljük. De a pontszám önmagában nem bizonyítja, hogy támadás történt, és nem is támadási valószínűség.
- **EGYSZERŰEN EZT JELENTI:** Magas pontszám = gyanús. Nem egyenlő a bizonyított támadással.
- **FONTOS FOGALMAK:** *Küszöbérték* — a vonal, amely felett riasztunk. *Validációs adat* — külön normál adat a küszöb beállításához.
- **HA A TANÁR VISSZAKÉRDEZ:** *Honnan jön a küszöb?* — Külön normál validációs adatból, nem a teszthalmazból.
- **MIT NE ÁLLÍTSAK?:** Ne mondjam, hogy a pontszám támadási valószínűség.
- **ÁTVEZETÉS:** Honnan tudjuk majd, hogy jól működik?

---

## 11. dia — Honnan tudjuk, hogy jól működik?

- **MIT MONDJAK EL?:** Három külön szerepű adatunk van. Tanításkor csak normál forgalmat adunk. Validációnál állítjuk be a küszöböt. A teszthalmazon ellenőrizzük a rendszert. Azt nézzük, hány valódi támadást talál meg, és hány normál esetet jelöl tévesen. A két modellt ugyanígy hasonlítjuk össze. A képleteket a tananyagban tartjuk.
- **EGYSZERŰEN EZT JELENTI:** Külön tanul, külön állít küszöböt, külön vizsgázik.
- **FONTOS FOGALMAK:** *False Positive Rate (FPR)* — téves riasztások aránya. *True Positive Rate (TPR)* — megtalált valódi támadások aránya. *Average Precision (AP)* — rangsorolás minőségét mérő mutató.
- **HA A TANÁR VISSZAKÉRDEZ:** *Miért kell külön teszthalmaz?* — Hogy ne magunknak írjuk meg a dolgozatot. A modell ne lássa előre a vizsgát.
- **MIT NE ÁLLÍTSAK?:** Ne keverjem össze a cél-FPR-t a mért FPR-rel.
- **ÁTVEZETÉS:** Lássuk a rendszer felépítését.

---

## 12. dia — Hogyan épül fel a rendszer?

- **MIT MONDJAK EL?:** A rendszer öt fő részből áll. Először az adathalmaz jön, majd az adatfeldolgozás. Ezután a két tanulómodell fut. Az eredményeket kiértékeljük, végül a felhasználói felületen jelennek meg. Minden modulnak egy feladata van, így a rendszer átlátható marad.
- **EGYSZERŰEN EZT JELENTI:** Adat → tisztítás → modellek → mérés → felület.
- **FONTOS FOGALMAK:** *Architektúra* — a rendszer fő részeinek kapcsolata. *Modul* — önálló feladatú egység.
- **HA A TANÁR VISSZAKÉRDEZ:** *Hol történik a döntés?* — A kiértékelő modulban a pontszám és a küszöb alapján.
- **MIT NE ÁLLÍTSAK?:** Ne mondjam, hogy a felület már teljes mértékben elkészült.
- **ÁTVEZETÉS:** Milyen technológiákat használunk ehhez?

---

## 13. dia — Milyen technológiákat használunk?

- **MIT MONDJAK EL?:** A fő nyelv a Python. A modelleket PyTorchban tanítjuk. Az adatokat pandas kezeli, és Parquet formában tároljuk. A scikit-learn csak segédeszköz. A felület Streamlit lesz. A kódot pytesttel ellenőrizzük, a verziókezelés pedig GitHubon történik.
- **EGYSZERŰEN EZT JELENTI:** Egy egységes Python stack a tanuláshoz, méréshez és felülethez.
- **FONTOS FOGALMAK:** *PyTorch* — mélytanuló keretrendszer. *Streamlit* — gyors webes felületkészítő. *pytest* — automatikus teszteszköz.
- **HA A TANÁR VISSZAKÉRDEZ:** *Miért PyTorch?* — Mert mindkét SSL modell ugyanazon a kereten valósítható meg.
- **MIT NE ÁLLÍTSAK?:** Ne mondjam, hogy a teljes alkalmazás már kész Streamlitben.
- **ÁTVEZETÉS:** Nézzük a tervezett felületet.

---

## 14. dia — Milyen lesz az alkalmazás?

- **MIT MONDJAK EL?:** A tervezett felületen a felhasználó betölti az adatot, elindítja az előkészítést, lefuttatja a modelleket, majd átnézi az eredményeket és a gyanús eseményeket. Ez még tervezett wireframe, nem kész termék. A 2. félévben készül el Streamlitben.
- **EGYSZERŰEN EZT JELENTI:** Négy nézet: adat, tisztítás, futtatás, eredmények.
- **FONTOS FOGALMAK:** *UI* — User Interface, felhasználói felület. *MVP* — Minimum Viable Product, első használható változat. *Wireframe* — vázlatos felületi terv.
- **HA A TANÁR VISSZAKÉRDEZ:** *Ez már létezik?* — Nem. Ez a tervezett 2. féléves felület vázlata.
- **MIT NE ÁLLÍTSAK?:** Ne mutassam úgy, mintha kész képernyőfotó lenne.
- **ÁTVEZETÉS:** Mi a következő félév terve?

---

## 15. dia — Mi a következő félév terve?

- **MIT MONDJAK EL?:** A következő félév hat lépésből áll: adatok előkészítése, modellek megvalósítása, tanítás, mérések, alkalmazás, végül tesztelés és dokumentáció. Nem találunk ki naptári dátumokat előre. A részletes feladatbontás a projekt roadmapben van.
- **EGYSZERŰEN EZT JELENTI:** Először az adat és a modellek, aztán a mérés, végül a felület.
- **FONTOS FOGALMAK:** *Roadmap* — megvalósítási ütemterv. *Mérföldkő* — nagyobb ellenőrzési pont.
- **HA A TANÁR VISSZAKÉRDEZ:** *Mikor lesz kész az alkalmazás?* — A 2. félévben, a roadmap hat lépése szerint. Pontos naptári dátumot most nem találok ki.
- **MIT NE ÁLLÍTSAK?:** Ne ígérjek olyan dátumokat, amelyek nincsenek jóváhagyva.
- **ÁTVEZETÉS:** Zárjuk rövid összefoglalóval és a kockázatokkal.

---

## 16. dia — Összefoglalás és kockázatok

- **MIT MONDJAK EL?:** A célunk az, hogy a rendszer a normál forgalomból tanulva jelezze a gyanús eseményeket. Azért használunk két megközelítést, mert így tisztább összehasonlítást kapunk. A fő kockázatok: hibás adat, téves riasztás, ismeretlen események és a számítási korlátok. A következő lépés a 2. féléves megvalósítás. Köszönöm a figyelmet.
- **EGYSZERŰEN EZT JELENTI:** Terv kész, mérés és alkalmazás következik.
- **FONTOS FOGALMAK:** *Téves riasztás* — normál esemény gyanúsként jelölése. *Kockázat* — ami elronthatja a mérést vagy a használhatóságot.
- **HA A TANÁR VISSZAKÉRDEZ:** *Mi a legnagyobb kockázat?* — A rossz adatminőség és a téves riasztások kezelése.
- **MIT NE ÁLLÍTSAK?:** Ne állítsam, hogy a kockázatokat már teljesen megoldottuk.
- **ÁTVEZETÉS:** Köszönöm a figyelmet. Várom a kérdéseket.
