---
title: "Presentation 1 (Revised SSL) — 2026-ST-02"
text-scale: 80%
h1-scale: 86%
h2-scale: 82%
h3-scale: 82%
quote-scale: 82%
---

<!-- @slide 01 Cím -->
<!-- @slide-theme slate cyan zinc -->
<!-- @set-align center -->
<!-- @set-width 88% -->

<!-- @space -->

# Hálózati anomáliák felismerése önfelügyelt gépi tanulással

<!-- @gap 2 -->

**Horváth Ádám (`DJLZI4`)** · Témavezető: Tamás STORCZ *(brief szerint)*  
Projekt: **2026-ST-02** · *1. prezentáció — átdolgozott SSL-változat*

<!-- @gap 1 -->

Normál forgalomból tanuló passzív rendszer · pontszám és lista

<!-- @space -->

<!-- @note -->
> **MIT MONDJAK EL?** Ez a 2026-10-21-én bemutatott első prezentáció átdolgozott változata. A lényeg ugyanaz: hálózati anomáliákat keresünk önfelügyelt gépi tanulással. A legnagyobb változás, hogy az Isolation Forest kikerült, és csak önfelügyelt modellek maradtak.
> **EGYSZERŰEN EZT JELENTI:** Ez a funkcionális terv SSL-tiszta változata. Az eredeti fájl változatlanul megmaradt.
> **FONTOS FOGALMAK:** *Self-Supervised Learning (SSL)* — önfelügyelt tanulás. *Anomáliapontszám* — a gyanú mértékét jelző szám.
> **HA A TANÁR VISSZAKÉRDEZ:** *Miért van két első prezentáció?* — Az eredeti történeti rekord, ez pedig az SSL-tiszta átdolgozás.
> **MIT NE ÁLLÍTSAK?** Ne ígérjek kész alkalmazást vagy automatikus blokkolást.
> **ÁTVEZETÉS:** Nézzük meg, milyen problémát old meg a rendszer.

---

<!-- @slide 02 Probléma -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BC/BC/BC collapse -->
<!-- @set-align left -->

## Probléma és projektcél

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

### A probléma

- A szokatlan forgalom hibára vagy támadásra utalhat
- Új esetekhez nem mindig van kész címke
- A merev szabályok nehezen követik az ismeretlen mintákat

***

<!-- @bg cyan-950/30 -->
<!-- @set-align left -->

### A cél

- Normál forgalomból tanuló **SSL** rendszer
- Minden esemény kap egy pontszámot
- Az elemző listában látja a gyanús eseteket

<!-- @note -->
> **MIT MONDJAK EL?** A probléma az, hogy a szokatlan hálózati forgalom veszélyes lehet, de új esetekhez nem mindig van előre felcímkézett példa. A célunk az, hogy a rendszer a normál forgalomból tanuljon, és pontszámmal jelezze a gyanús eseményeket.
> **EGYSZERŰEN EZT JELENTI:** Nem támadáskatalógust magolunk, hanem a megszokott forgalmat tanuljuk meg.
> **FONTOS FOGALMAK:** *Flow* — egy hálózati kapcsolat összefoglalója. *Anomália* — eltérés a megszokottól.
> **HA A TANÁR VISSZAKÉRDEZ:** *Honnan tudjátok, hogy jó a modell, ha tanításkor nincs címke?* — A címkéket a külön teszthalmazon használjuk ellenőrzéshez.
> **MIT NE ÁLLÍTSAK?** Ne ígérjek százszázalékos védelmet.
> **ÁTVEZETÉS:** Kik fogják használni a rendszert?

---

<!-- @slide 03 Felhasználók -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AAA/BCD/BCD/BCD collapse -->
<!-- @set-align center -->

## Célfelhasználók

***

<!-- @bg slate-900/25 -->
<!-- @set-align center -->

### Elemző

Rendezett listát néz.  
Nem nyúl a hálózathoz.

***

<!-- @bg cyan-950/30 -->
<!-- @set-align center -->

### Hallgató / kutató

Két SSL modellt hasonlít össze  
azonos szabályokkal.

***

<!-- @bg slate-900/25 -->
<!-- @set-align center -->

### Témavezető

Ellenőrzi a módszertant,  
a hatókört és a dokumentációt.

<!-- @note -->
> **MIT MONDJAK EL?** Három fő szerep van. Az elemző a gyanús listát nézi. A hallgató vagy kutató a két modellt hasonlítja össze. A témavezető a módszertani tisztaságot ellenőrzi. A későbbi felület helyi, egyfelhasználós oktatási prototípus lesz.
> **EGYSZERŰEN EZT JELENTI:** Ez nem vállalati többfelhasználós portál.
> **FONTOS FOGALMAK:** *MVP* — Minimum Viable Product, első használható változat. *Streamlit* — gyors Python felületkészítő.
> **HA A TANÁR VISSZAKÉRDEZ:** *Kell bejelentkezés?* — A tervezett prototípus helyi és egyfelhasználós, belépés nélkül.
> **MIT NE ÁLLÍTSAK?** Ne ígérjek jogosultságkezelést vagy felhős üzemeltetést.
> **ÁTVEZETÉS:** Nézzük a jóváhagyott hatókört.

---

<!-- @slide 04 Hatókör -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BC/BC/BC collapse -->
<!-- @set-align left -->

## Jóváhagyott hatókör

***

<!-- @bg emerald-950/30 -->
<!-- @set-align left -->

### Bent van

- **CIC-IDS2017** adathalmaz
- Csak **önfelügyelt** modellek
- Passzív elemzés és riasztási lista
- Két modell összehasonlítása

***

<!-- @bg rose-950/25 -->
<!-- @set-align left -->

### Kint van

- Támadásvégrehajtás
- Forgalomgenerálás
- Automatikus blokkolás
- Isolation Forest és hasonló klasszikus detektorok

<!-- @note -->
> **MIT MONDJAK EL?** A rendszer passzív. A CIC-IDS2017 jóváhagyott. Csak önfelügyelt modelleket használunk. Nem indítunk támadást, nem generálunk forgalmat, és nem blokkolunk automatikusan. Az Isolation Forest kikerült.
> **EGYSZERŰEN EZT JELENTI:** Figyelünk és jelzünk, de nem avatkozunk be.
> **FONTOS FOGALMAK:** *Passzív IDS* — csak elemez és jelez. *Isolation Forest* — klasszikus fa-alapú detektor, nem SSL.
> **HA A TANÁR VISSZAKÉRDEZ:** *Miért tiltott a blokkolás?* — Mert a projekt passzív elemző rendszert ír elő.
> **MIT NE ÁLLÍTSAK?** Ne mondjam, hogy az Isolation Forest rossz. Azt mondjam: nem illik a kizárólagos SSL irányhoz.
> **ÁTVEZETÉS:** Hogyan néz ki a felhasználói folyamat?

---

<!-- @slide 05 Folyamat -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BB/BB/CC/CC collapse -->
<!-- @set-align left -->

## Felhasználói munkafolyamat

***

<!-- @contain -->
<!-- @set-align center -->

```mermaid
flowchart LR
  A[Adatbetöltés] --> B[Előfeldolgozás]
  B --> C[SSL futtatás]
  C --> D[Gyanús lista]
```

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

- Betöltjük és ellenőrizzük az adatot
- Eltávolítjuk az azonosítókat és tisztítunk
- Lefuttatjuk a két SSL modellt
- Az elemző átnézi a gyanús listát

<!-- @note -->
> **MIT MONDJAK EL?** Négy lépés vezet az adattól a listáig. Először betöltjük az adatot, aztán előkészítjük. Ezután a két modell fut, végül az elemző megnézi a gyanús eseteket. A felület a 2. félévben készül el; most a tervet mutatjuk.
> **EGYSZERŰEN EZT JELENTI:** Adat be, tisztítás, modellek, lista.
> **FONTOS FOGALMAK:** *Előfeldolgozás* — tisztítás és felkészítés a tanításhoz. *Leakage* — olyan információ, ami csaláshoz vezethet a mérésben.
> **HA A TANÁR VISSZAKÉRDEZ:** *Miért kell kivenni az IP-címet?* — Hogy a modell ne címeket magoljon, hanem forgalmi mintákat tanuljon.
> **MIT NE ÁLLÍTSAK?** Ne mutassam úgy, mintha a felület már kész lenne.
> **ÁTVEZETÉS:** Milyen követelmények tartoznak ehhez?

---

<!-- @slide 06 Követelmények -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BC/BC/BC collapse -->
<!-- @set-align left -->

## Fő követelmények és siker

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

### Amit tudnia kell

- Adatminőség ellenőrzése
- Tanítás csak normál adatból
- Küszöb külön validációs adatból
- Szűrhető gyanús lista

***

<!-- @bg cyan-950/30 -->
<!-- @set-align left -->

### Mit mérünk majd?

- Két SSL modell azonos szabályokkal
- Találati és tévesriasztási mutatók
- Általánosítás ismeretlen esetekre
- Még nincs kész CIC-eredmény

<!-- @note -->
> **MIT MONDJAK EL?** A rendszernek ellenőriznie kell az adatot, csak normál forgalomból szabad tanulnia, a küszöböt külön validációs adatból kell kapnia, és szűrhető listát kell adnia. A sikert a 2. félévben mérjük. Most még nincs kész CIC-IDS2017 eredmény.
> **EGYSZERŰEN EZT JELENTI:** Először a szabályok, aztán a mérés.
> **FONTOS FOGALMAK:** *Average Precision (AP)* — a rangsor minőségét mérő mutató. *False Positive Rate (FPR)* — téves riasztások aránya.
> **HA A TANÁR VISSZAKÉRDEZ:** *Miért nem elég az accuracy?* — Ritka támadásnál a „minden normál” modell is magas accuracy-t kaphat.
> **MIT NE ÁLLÍTSAK?** Ne mondjak kitalált százalékos eredményt.
> **ÁTVEZETÉS:** Röviden a két SSL irány.

---

<!-- @slide 07 Két SSL irány -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BC/BC/BC collapse -->
<!-- @set-align left -->

## Két önfelügyelt irány

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

### Masked DAE

- Hiányos adat helyreállítása
- Nagy eltérés = nagyobb gyanú
- Jól magyarázható jellemzőkkel

***

<!-- @bg cyan-950/30 -->
<!-- @set-align left -->

### NeuTraL AD

- Tanult változatok összehasonlítása
- Nem felügyelt osztályozás
- Nincs előre kihirdetett győztes

<!-- @note -->
> **MIT MONDJAK EL?** Két különböző tanulási elvet használunk. A Masked DAE hiányos adatot állít helyre. A NeuTraL AD tanult változatokat hasonlít össze. A részletes matematikát a második prezentáció és a tananyag tárgyalja. Győztest nem hirdetünk előre.
> **EGYSZERŰEN EZT JELENTI:** Két út, ugyanaz a mérési pálya.
> **FONTOS FOGALMAK:** *Masked Denoising Autoencoder (Masked DAE)* — maszkolt autoencoder. *NeuTraL AD* — összehasonlításon alapuló anomáliadetektor.
> **HA A TANÁR VISSZAKÉRDEZ:** *Miért nem maradt bent az Isolation Forest?* — Mert a végleges irány kizárólag önfelügyelt összehasonlítást vár el.
> **MIT NE ÁLLÍTSAK?** Ne hirdessem egyik modellt sem jobbnak.
> **ÁTVEZETÉS:** Zárjuk az állapottal és a következő lépésekkel.

---

<!-- @slide 08 Állapot -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BB/BB/CC/CC collapse -->
<!-- @set-align left -->

## Állapot és következő lépések

***

<!-- @contain -->
<!-- @set-align center -->

<!-- @scale 80% -->
```mermaid
flowchart LR
  A[P1 leadva] --> B[SSL döntések]
  B --> C[P2 terv]
  C --> D[2. félév]
```

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

- Jóváhagyva: téma és CIC-IDS2017
- Frissítve: specifikáció és SSL irány
- Kész: Presentation 2 technikai javaslat
- Következik: 2. féléves megvalósítás

<!-- @note -->
> **MIT MONDJAK EL?** Az első féléves funkcionális alapok készen állnak. A téma és az adathalmaz jóváhagyott. A specifikáció frissült. A technikai részletek a második prezentációban vannak. A következő nagy lépés a 2. féléves megvalósítás. Köszönöm a figyelmet.
> **EGYSZERŰEN EZT JELENTI:** A terv kész, a mérés és az alkalmazás következik.
> **FONTOS FOGALMAK:** *ADR* — Architecture Decision Record, rögzített döntés. *MVP* — első használható változat.
> **HA A TANÁR VISSZAKÉRDEZ:** *Miért maradt meg az eredeti P1 fájl?* — Történeti átláthatóság miatt.
> **MIT NE ÁLLÍTSAK?** Ne állítsam, hogy az élő projektkövető tábla már biztosan elkészült.
> **ÁTVEZETÉS:** Köszönöm. A technikai részletek a Presentation 2 anyagában vannak.
