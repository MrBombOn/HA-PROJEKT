# Presentation 2 — Teljes elmondandó szöveg + vészhelyzeti rövid változat

> **Használat:** Ez a folyamatos beszédváltozat. A telefonos jegyzet a [`presentation-2-notes.md`](presentation-2-notes.md). A mélyebb magyarázat a [`presentation-2-training.md`](presentation-2-training.md).
>
> **Fontos:** Ne olvasd fel robotosan. A dián csak a rövid állítások vannak; te természetes mondatokban beszélj.

---

## A) Teljes, összefüggő beszéd (16 rész)

### 01. Címdia
Jó napot kívánok. Horváth Ádám vagyok, a projektem azonosítója 2026-ST-02. A témám a hálózati anomáliák felismerése önfelügyelt gépi tanulással. Ma a kezdeti technikai javaslatomat mutatom be: mit fog tudni a rendszer, hogyan tanul két modell, és mi a következő félév terve. Az első prezentációt 2026-10-21-én adtam le; ez a dia a technikai terv.

### 02. Mi változott az első előadás óta?
Az első előadás óta két fontos dolog történt. A témavezető jóváhagyta a CIC-IDS2017 adathalmazt, és kivettük az Isolation Forestet. Most már csak önfelügyelt modellekkel dolgozunk. Emellett mi magunk javasoltuk a két konkrét SSL modellt és a frissített technikai tervet. Amit jóváhagytak, azt elválasztom attól, ami a saját javaslatunk.

### 03. Mit fog tudni az alkalmazás?
Az alkalmazás hálózati adatokat vesz át, megtanulja a megszokott forgalmat, majd megjelöli a szokatlan eseményeket. Két modellt hasonlít össze. Fontos: passzív elemző eszköz. Nem kapcsol ki forgalmat, nem indít támadást, és nem dönt automatikusan a hálózat nevében.

### 04. Hogyan használjuk majd?
A felhasználó négy lépésben dolgozik: betölti az adatot, előkészíti, lefuttatja a modelleket, majd átnézi a gyanús eseményeket. A funkcionális elvárás azt mondja meg, mit csináljon a rendszer. A nem-funkcionális azt, hogy hogyan: reprodukálhatóan, ellenőrizhetően, és lehetőleg átlagos gépen.

### 05. Mi az önfelügyelt tanulás?
Az önfelügyelt tanulás azt jelenti, hogy a modell a saját adatából készít magának feladatot. Olyan ez, mintha egy mondatból kitakarnánk egy szót, és a környezetből kellene kitalálni. Hálózati adatnál ugyanez történik a forgalmi jellemzőkkel. Tanításkor nem kell támadáscímke. A címkéket a későbbi ellenőrzéshez használjuk.

### 06. Első modell: tanulás hiányos adatokból
Az első modellünk egy olyan neurális hálózat, amely megtanulja helyreállítani a hiányos adatokat. Ez olyan, mintha egy mondatból eltávolítanánk egy szót. Tanuláskor szándékosan elrontjuk az adat egy részét. Ellenőrzéskor a teljes adatot kapja, és megnézzük, mennyire tudja visszaadni. Minél nagyobb az eltérés az eredeti és a helyreállított adat között, annál gyanúsabb lehet az esemény. Ez önmagában még nem bizonyít támadást.

### 07. Második modell: tanulás összehasonlítással
A második modellünk a NeuTraL AD. Ez az eredeti adatból tanult módosításokat készít, majd összehasonlítja őket. Ha egy új esemény nem illik ebbe a tanult viszonyrendszerbe, magas pontszámot kap. Fontos: ez nem felügyelt osztályozás. Nem címkézett támadásokat magol be, hanem összehasonlítással tanul.

### 08. Miért két modellt használunk?
Azért használunk két modellt, mert két különböző módon tanulják meg a normál forgalmat. Az egyik hiányos adatot állít helyre, a másik tanult változatokat hasonlít össze. Ugyanazt az adatot és ugyanazokat a mérési szabályokat kapják. Nem döntjük el előre, melyik a jobb. Ezt a későbbi mérések fogják megmutatni.

### 09. Milyen adatokkal dolgozunk?
A CIC-IDS2017 egy nyilvános adathalmaz hálózati forgalomról. Egy sor általában egy kapcsolat összefoglalója: mennyi ideig tartott, hány bájt ment át, hány csomag volt. Azért kell tisztítás, mert az ilyen adatokban lehetnek hibák és zaj. A korlátokat is dokumentáljuk. Nem találunk ki mérési eredményeket.

### 10. Hogyan ismerünk fel egy anomáliát?
Minden esemény kap egy anomáliapontszámot. A magasabb pontszám nagyobb gyanút jelent. A döntési vonalat külön, normál validációs adatból állítjuk be. Ami efelett van, azt megjelöljük. A pontszám önmagában nem bizonyítja, hogy támadás történt, és nem is támadási valószínűség. A dián látható ábra csak illusztráció.

### 11. Honnan tudjuk, hogy jól működik?
Három külön szerepű adatunk van. Tanításkor csak normál forgalmat adunk. Validációnál állítjuk be a küszöböt. A teszthalmazon ellenőrizzük a rendszert. Azt nézzük, hány valódi támadást talál meg, és hány normál esetet jelöl tévesen. A két modellt ugyanígy hasonlítjuk össze. A képleteket a tananyagban tartjuk.

### 12. Hogyan épül fel a rendszer?
A rendszer öt fő részből áll. Először az adathalmaz jön, majd az adatfeldolgozás. Ezután a két tanulómodell fut. Az eredményeket kiértékeljük, végül a felhasználói felületen jelennek meg. Minden modulnak egy feladata van, így a rendszer átlátható marad.

### 13. Milyen technológiákat használunk?
A fő nyelv a Python. A modelleket PyTorchban tanítjuk. Az adatokat pandas kezeli, és Parquet formában tároljuk. A scikit-learn csak segédeszköz. A felület Streamlit lesz. A kódot pytesttel ellenőrizzük, a verziókezelés pedig GitHubon történik.

### 14. Milyen lesz az alkalmazás?
A tervezett felületen a felhasználó betölti az adatot, elindítja az előkészítést, lefuttatja a modelleket, majd átnézi az eredményeket és a gyanús eseményeket. Ez még tervezett wireframe, nem kész termék. A 2. félévben készül el Streamlitben.

### 15. Mi a következő félév terve?
A következő félév hat lépésből áll: adatok előkészítése, modellek megvalósítása, tanítás, mérések, alkalmazás, végül tesztelés és dokumentáció. Nem találunk ki naptári dátumokat előre. A részletes feladatbontás a projekt roadmapben van.

### 16. Összefoglalás és kockázatok
A célunk az, hogy a rendszer a normál forgalomból tanulva jelezze a gyanús eseményeket. Azért használunk két megközelítést, mert így tisztább összehasonlítást kapunk. A fő kockázatok: hibás adat, téves riasztás, ismeretlen események és a számítási korlátok. A következő lépés a 2. féléves megvalósítás. Köszönöm a figyelmet. Várom a kérdéseket.

---

## B) Vészhelyzeti rövid változat (ha kevés az idő)

1. **Cím:** 2026-ST-02, Horváth Ádám — hálózati anomáliák önfelügyelt tanulással; ez technikai terv.
2. **Változás:** CIC-IDS2017 jóváhagyva, Isolation Forest kikerült, csak SSL.
3. **Alkalmazás:** tanulja a normált, jelzi a gyanúsat, nem blokkol.
4. **Használat:** betöltés → előkészítés → futtatás → lista.
5. **SSL:** a modell a saját adatából készít feladatot.
6. **Modell 1:** hiányos adat helyreállítása (Masked DAE).
7. **Modell 2:** tanult változatok összehasonlítása (NeuTraL AD).
8. **Miért kettő?** Két elv, azonos szabályok, nincs előre győztes.
9. **Adat:** CIC-IDS2017 flow-statisztikák, tisztítással.
10. **Anomália:** pontszám + validációs küszöb; nem valószínűség.
11. **Ellenőrzés:** train / val / test; találat és téves riasztás.
12. **Architektúra:** adat → tisztítás → modellek → mérés → UI.
13. **Stack:** Python, PyTorch, pandas, Parquet, Streamlit, pytest, GitHub.
14. **UI:** tervezett négy nézet, még nem kész.
15. **Következő félév:** adat, modell, tanítás, mérés, app, dokumentáció.
16. **Zárás:** cél + kockázatok + 2. félév; köszönöm.

---

## C) Egyoldalas villámismétlő

| Kérdés | Rövid válasz |
| --- | --- |
| Mit készítesz? | Passzív SSL anomáliadetektort két modellel. |
| Miért fontos? | Új mintákhoz nem mindig van kész címke. |
| Mi az SSL? | A modell a saját adatából tanul. |
| Miért normálból? | A megszokott forgalmat tanuljuk meg. |
| Első modell? | Masked DAE: hiány helyreállítása. |
| Második modell? | NeuTraL AD: összehasonlítás. |
| Miért kettő? | Két elv, azonos mérés. |
| Miért nem IF? | Nem SSL. |
| Adat? | CIC-IDS2017. |
| Pontszám? | Gyanú mértéke. |
| Küszöb? | Külön normál validációból. |
| Téves riasztás? | Normál eset gyanúsként. |
| Mi készült el? | Spec, terv, tananyag, szintetikus POC. |
| Mi következik? | 2. féléves megvalósítás és mérés. |
