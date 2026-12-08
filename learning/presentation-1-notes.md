# Prezentáció 1 (átdolgozott) — Mobil előadói jegyzetek (8 dia)

> **Használat telefonon:** Nyisd meg közvetlenül GitHubon, vagy használd a PowerMD Presenter Mode-ot (`00-project/03-presentation-1-revised.md`). Ez a fájl **1:1-ben szinkronizált** a 8 dia `<!-- @note -->` blokkjaival.
>
> **Történeti eredeti P1:** [`../00-project/03-presentation-1.md`](../00-project/03-presentation-1.md) (érintetlen)

---

## 01. dia — Hálózati anomáliák felismerése önfelügyelt gépi tanulással

- **MIT MONDJAK EL?:** Ez a 2026-10-21-én bemutatott első prezentáció átdolgozott változata. A lényeg ugyanaz: hálózati anomáliákat keresünk önfelügyelt gépi tanulással. A legnagyobb változás, hogy az Isolation Forest kikerült, és csak önfelügyelt modellek maradtak.
- **EGYSZERŰEN EZT JELENTI:** Ez a funkcionális terv SSL-tiszta változata. Az eredeti fájl változatlanul megmaradt.
- **FONTOS FOGALMAK:** *Self-Supervised Learning (SSL)* — önfelügyelt tanulás. *Anomáliapontszám* — a gyanú mértékét jelző szám.
- **HA A TANÁR VISSZAKÉRDEZ:** *Miért van két első prezentáció?* — Az eredeti történeti rekord, ez pedig az SSL-tiszta átdolgozás.
- **MIT NE ÁLLÍTSAK?:** Ne ígérjek kész alkalmazást vagy automatikus blokkolást.
- **ÁTVEZETÉS:** Nézzük meg, milyen problémát old meg a rendszer.

---

## 02. dia — Probléma és projektcél

- **MIT MONDJAK EL?:** A probléma az, hogy a szokatlan hálózati forgalom veszélyes lehet, de új esetekhez nem mindig van előre felcímkézett példa. A célunk az, hogy a rendszer a normál forgalomból tanuljon, és pontszámmal jelezze a gyanús eseményeket.
- **EGYSZERŰEN EZT JELENTI:** Nem támadáskatalógust magolunk, hanem a megszokott forgalmat tanuljuk meg.
- **FONTOS FOGALMAK:** *Flow* — egy hálózati kapcsolat összefoglalója. *Anomália* — eltérés a megszokottól.
- **HA A TANÁR VISSZAKÉRDEZ:** *Honnan tudjátok, hogy jó a modell, ha tanításkor nincs címke?* — A címkéket a külön teszthalmazon használjuk ellenőrzéshez.
- **MIT NE ÁLLÍTSAK?:** Ne ígérjek százszázalékos védelmet.
- **ÁTVEZETÉS:** Kik fogják használni a rendszert?

---

## 03. dia — Célfelhasználók

- **MIT MONDJAK EL?:** Három fő szerep van. Az elemző a gyanús listát nézi. A hallgató vagy kutató a két modellt hasonlítja össze. A témavezető a módszertani tisztaságot ellenőrzi. A későbbi felület helyi, egyfelhasználós oktatási prototípus lesz.
- **EGYSZERŰEN EZT JELENTI:** Ez nem vállalati többfelhasználós portál.
- **FONTOS FOGALMAK:** *MVP* — Minimum Viable Product, első használható változat. *Streamlit* — gyors Python felületkészítő.
- **HA A TANÁR VISSZAKÉRDEZ:** *Kell bejelentkezés?* — A tervezett prototípus helyi és egyfelhasználós, belépés nélkül.
- **MIT NE ÁLLÍTSAK?:** Ne ígérjek jogosultságkezelést vagy felhős üzemeltetést.
- **ÁTVEZETÉS:** Nézzük a jóváhagyott hatókört.

---

## 04. dia — Jóváhagyott hatókör

- **MIT MONDJAK EL?:** A rendszer passzív. A CIC-IDS2017 jóváhagyott. Csak önfelügyelt modelleket használunk. Nem indítunk támadást, nem generálunk forgalmat, és nem blokkolunk automatikusan. Az Isolation Forest kikerült.
- **EGYSZERŰEN EZT JELENTI:** Figyelünk és jelzünk, de nem avatkozunk be.
- **FONTOS FOGALMAK:** *Passzív IDS* — csak elemez és jelez. *Isolation Forest* — klasszikus fa-alapú detektor, nem SSL.
- **HA A TANÁR VISSZAKÉRDEZ:** *Miért tiltott a blokkolás?* — Mert a projekt passzív elemző rendszert ír elő.
- **MIT NE ÁLLÍTSAK?:** Ne mondjam, hogy az Isolation Forest rossz. Azt mondjam: nem illik a kizárólagos SSL irányhoz.
- **ÁTVEZETÉS:** Hogyan néz ki a felhasználói folyamat?

---

## 05. dia — Felhasználói munkafolyamat

- **MIT MONDJAK EL?:** Négy lépés vezet az adattól a listáig. Először betöltjük az adatot, aztán előkészítjük. Ezután a két modell fut, végül az elemző megnézi a gyanús eseteket. A felület a 2. félévben készül el; most a tervet mutatjuk.
- **EGYSZERŰEN EZT JELENTI:** Adat be, tisztítás, modellek, lista.
- **FONTOS FOGALMAK:** *Előfeldolgozás* — tisztítás és felkészítés a tanításhoz. *Leakage* — olyan információ, ami csaláshoz vezethet a mérésben.
- **HA A TANÁR VISSZAKÉRDEZ:** *Miért kell kivenni az IP-címet?* — Hogy a modell ne címeket magoljon, hanem forgalmi mintákat tanuljon.
- **MIT NE ÁLLÍTSAK?:** Ne mutassam úgy, mintha a felület már kész lenne.
- **ÁTVEZETÉS:** Milyen követelmények tartoznak ehhez?

---

## 06. dia — Fő követelmények és siker

- **MIT MONDJAK EL?:** A rendszernek ellenőriznie kell az adatot, csak normál forgalomból szabad tanulnia, a küszöböt külön validációs adatból kell kapnia, és szűrhető listát kell adnia. A sikert a 2. félévben mérjük. Most még nincs kész CIC-IDS2017 eredmény.
- **EGYSZERŰEN EZT JELENTI:** Először a szabályok, aztán a mérés.
- **FONTOS FOGALMAK:** *Average Precision (AP)* — a rangsor minőségét mérő mutató. *False Positive Rate (FPR)* — téves riasztások aránya.
- **HA A TANÁR VISSZAKÉRDEZ:** *Miért nem elég az accuracy?* — Ritka támadásnál a „minden normál” modell is magas accuracy-t kaphat.
- **MIT NE ÁLLÍTSAK?:** Ne mondjak kitalált százalékos eredményt.
- **ÁTVEZETÉS:** Röviden a két SSL irány.

---

## 07. dia — Két önfelügyelt irány

- **MIT MONDJAK EL?:** Két különböző tanulási elvet használunk. A Masked DAE hiányos adatot állít helyre. A NeuTraL AD tanult változatokat hasonlít össze. A részletes matematikát a második prezentáció és a tananyag tárgyalja. Győztest nem hirdetünk előre.
- **EGYSZERŰEN EZT JELENTI:** Két út, ugyanaz a mérési pálya.
- **FONTOS FOGALMAK:** *Masked Denoising Autoencoder (Masked DAE)* — maszkolt autoencoder. *NeuTraL AD* — összehasonlításon alapuló anomáliadetektor.
- **HA A TANÁR VISSZAKÉRDEZ:** *Miért nem maradt bent az Isolation Forest?* — Mert a végleges irány kizárólag önfelügyelt összehasonlítást vár el.
- **MIT NE ÁLLÍTSAK?:** Ne hirdessem egyik modellt sem jobbnak.
- **ÁTVEZETÉS:** Zárjuk az állapottal és a következő lépésekkel.

---

## 08. dia — Állapot és következő lépések

- **MIT MONDJAK EL?:** Az első féléves funkcionális alapok készen állnak. A téma és az adathalmaz jóváhagyott. A specifikáció frissült. A technikai részletek a második prezentációban vannak. A következő nagy lépés a 2. féléves megvalósítás. Köszönöm a figyelmet.
- **EGYSZERŰEN EZT JELENTI:** A terv kész, a mérés és az alkalmazás következik.
- **FONTOS FOGALMAK:** *ADR* — Architecture Decision Record, rögzített döntés. *MVP* — első használható változat.
- **HA A TANÁR VISSZAKÉRDEZ:** *Miért maradt meg az eredeti P1 fájl?* — Történeti átláthatóság miatt.
- **MIT NE ÁLLÍTSAK?:** Ne állítsam, hogy az élő projektkövető tábla már biztosan elkészült.
- **ÁTVEZETÉS:** Köszönöm. A technikai részletek a Presentation 2 anyagában vannak.
