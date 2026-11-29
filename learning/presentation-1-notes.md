# Prezentáció 1 (Átdolgozott SSL változat) — Mobil előadói jegyzetek (8 dia)

> **Használat telefonon:** Nyisd meg közvetlenül a GitHub mobilnézetben, vagy használd a PowerMD Presenter Mode-ot (`00-project/03-presentation-1-revised.md`). Ez a fájl **1:1-ben szinkronizált** a diák `<!-- @note -->` blokkjaival, így akkor is pontosan ugyanazt látod telefonon, ha csak a Markdown-fájlt nyitod meg!
>
> **Megjegyzés:** Az eredeti 2026-10-21-i beadás (`00-project/03-presentation-1.md`) történeti okból érintetlen. Ez a jegyzet az átdolgozott, kizárólagos SSL változathoz (`00-project/03-presentation-1-revised.md`) tartozik.

---

## 01. dia — Cím

- **FŐ MONDAT:** Az 1. prezentáció SSL-tiszta, funkcionális változata: téma és CIC-IDS2017 jóváhagyva, csak önfelügyelt modellek.
- **MONDD EL:** Ez a 2026-10-21-én bemutatott 1. prezentáció frissített változata (az eredeti `03-presentation-1.md` változatlanul megmaradt). A legfőbb változás, hogy kivezettük az Isolation Forestet, és két önfelügyelt (SSL) megközelítésre fókuszálunk.
- **FOGALMAK:** *SSL (Self-Supervised Learning)* = címke nélküli adatból önmaga képez tanulófeladatot. *Score* = gyanúszám (nagyobb = gyanúsabb).
- **FIGYELJ:** Ne ígérj aktív blokkolást vagy éles SOC-rendszert, és ne menj mély matematikába ezen a funkcionális decken.
- **ÁTVEZETÉS:** „Nézzük meg röviden, milyen gyakorlati problémát old meg a rendszer.”
- **VÁRHATÓ KÉRDÉS:** *Miért van két 1. prezentáció a repóban?* — Az eredeti 2026-10-21-i beadás történeti megőrzése miatt (`03-presentation-1.md`), míg ez a változat a véglegesített SSL-irányt mutatja.

---

## 02. dia — Probléma és cél

- **FŐ MONDAT:** Támadáscímke nélkül, kizárólag normál forgalomból tanuljuk meg a megszokott viselkedést, és pontszámmal jelezzük az eltérést.
- **MONDD EL:** A lényeg, hogy a tanításhoz nem kell ember által felcímkézett támadás. A címkéket csak a végső kiértékeléshez (`test`) használjuk, és egy magas pontszám gyanút jelent, nem biztos támadást.
- **FOGALMAK:** *Flow* = egy kétirányú hálózati kapcsolat összegzett statisztikai rekordja. *Anomália* = eltérés a megtanult normáltól.
- **FIGYELJ:** Ne ígérj 100%-os zero-day védelmet.
- **ÁTVEZETÉS:** „Nézzük meg, kik használják majd ezt a rendszert.”
- **VÁRHATÓ KÉRDÉS:** *Honnan tudjátok, hogy jó-e a modell, ha tanításkor nincs címke?* — A támadáscímkék kizárólag a szeparált teszthalmazon és a LOAFO vizsgálatban jelennek meg.

---

## 03. dia — Célfelhasználók

- **FŐ MONDAT:** Három szerepkör: az elemző listát vizsgál, a hallgató két SSL-modellt hasonlít össze, a témavezető a módszertant ellenőrzi.
- **MONDD EL:** A 2. félévben helyi, egyfelhasználós MVP felület készül (`Streamlit`). Nincs többfelhasználós céges portál vagy érzékeny éles adat.
- **FOGALMAK:** *MVP* = minimálisan működőképes, bemutatható prototípus. *Streamlit* = Python-alapú webes elemzői felület.
- **FIGYELJ:** Ne ígérj jogosultságkezelést (RBAC) vagy felhős üzemeltetést.
- **ÁTVEZETÉS:** „Ezekből a szerepkörökből fakad a jóváhagyott hatókör és a P1 óta történt frissítés.”
- **VÁRHATÓ KÉRDÉS:** *Szükséges felhasználói bejelentkezés a prototípushoz?* — Nem, a 2. féléves rendszer helyi, egyfelhasználós oktatási és kutatási MVP.

---

## 04. dia — Hatókör és döntések

- **FŐ MONDAT:** Passzív detekció jóváhagyott CIC-IDS2017 adaton, kizárólag SSL modellekkel; nincs támadás, blokkolás vagy Isolation Forest.
- **MONDD EL:** Emeld ki a P1 óta történt döntést: a témavezetői visszajelzés és a projektirány alapján a CIC-IDS2017 jóváhagyva, az Isolation Forest pedig teljesen kivezetve. A jobb oszlop kötelező biztonsági határ.
- **FOGALMAK:** *Passzív IDS* = csak elemez és jelez, nem blokkol forgalmat. *γ küszöb* = validációs döntési határérték.
- **FIGYELJ:** Különítsd el: a CIC-IDS2017 jóváhagyott, az Engelen-féle javított kiadás szakmailag javasolt.
- **ÁTVEZETÉS:** „Nézzük meg, hogyan használja majd az elemző az alkalmazást lépésről lépésre.”
- **VÁRHATÓ KÉRDÉS:** *Miért tiltott az automatikus tűzfal-blokkolás?* — A projektbrief szigorúan passzív, nem beavatkozó elemzői rendszert ír elő (`ADR-001`).

---

## 05. dia — Felhasználói folyamat

- **FŐ MONDAT:** Négy egyértelmű lépés visz a nyers flow-adattól a rendezett elemzői riasztási listáig.
- **MONDD EL:** Kövesd végig a négy dobozt: betöltés és hibariport → szivárgásmentes előfeldolgozás → két SSL modell futtatása → riasztások és összehasonlítás áttekintése.
- **FOGALMAK:** *Leakage* = azonosító- vagy tesztinformáció beszivárgása a tanításba. *`val_normal`* = külön normál validációs halmaz.
- **FIGYELJ:** Hangsúlyozd, hogy a felület a 2. félévben készül el, most a tervet mutatod be.
- **ÁTVEZETÉS:** „Milyen konkrét funkcionális követelmények és sikerkritériumok tartoznak ehhez?”
- **VÁRHATÓ KÉRDÉS:** *Mi történik, ha az adatban `Inf` vagy `NaN` érték van?* — A 2. lépésben automatikusan dokumentáljuk és szivárgásmentesen kezeljük, a `train_normal` csak tiszta `BENIGN` sorokat kaphat.

---

## 06. dia — Követelmények

- **FŐ MONDAT:** Szigorú szivárgásvédelem, validációs γ küszöb és kiegyensúlyozatlan metrikák — még nincsenek mért CIC-számok.
- **MONDD EL:** Fontos őszintén kimondani: ezek a 2. féléves megvalósítás objektív mérőszámai. Ritka támadásoknál az accuracy félrevezető, ezért Average Precision-t és alacsony FPR melletti TPR-t használunk.
- **FOGALMAK:** *Average Precision (AP)* = Precision–Recall rangsorolási metrika. *LOAFO* = egy támadáscsalád kizárása a hangolásból.
- **FIGYELJ:** Soha ne mondj kitalált százalékos teljesítményt!
- **ÁTVEZETÉS:** „Röviden nézzük meg, melyik két önfelügyelt irányt hasonlítjuk össze.”
- **VÁRHATÓ KÉRDÉS:** *Miért nem jó az accuracy?* — Ha a támadás 1% alatti, a mindent normálnak jelző modell is 99% accuracy-t kap nulla detekcióval.

---

## 07. dia — Két SSL irány

- **FŐ MONDAT:** Két eltérő SSL-elv — maszkolt rekonstrukció és kontrasztív transzformáció — győztes hirdetése nélkül.
- **MONDD EL:** Funkcionális szinten ennyi bőven elég: a két modell két különböző szempontból tanulja meg a normál forgalmat. A matematikai és architekturális részleteket a Presentation 2 tárgyalja.
- **FOGALMAK:** *Pretext feladat* = az önfelügyelt segédfeladat, amiből a modell címke nélkül tanul.
- **FIGYELJ:** Ne tarts mélytanulási előadást ezen a funkcionális dián, és ne jelents ki győztest!
- **ÁTVEZETÉS:** „Zárásként nézzük meg a projekt jelenlegi állapotát és a következő lépéseket.”
- **VÁRHATÓ KÉRDÉS:** *Miért nem maradt bent az Isolation Forest baseline-nak?* — A végleges projektirány kizárólagos önfelügyelt összehasonlítást követ (`ADR-003`), két tiszta SSL-irány összevetésével.

---

## 08. dia — Következő lépések

- **FŐ MONDAT:** Az 1. féléves funkcionális alapok és SSL-döntések készen állnak; következő mérföldkő a Presentation 2 (12.02.).
- **MONDD EL:** Foglald össze röviden: a téma és az adathalmaz jóváhagyott, a specifikáció frissült, a technikai terv a 2. prezentációban következik. Az élő projektkövető tábla létrehozása és a Trello kiváltása oktatói egyeztetésre vár.
- **FOGALMAK:** *ADR* = Architecture Decision Record (rögzített döntési napló).
- **FIGYELJ:** Ne állítsd, hogy az élő GitHub Projects tábla már elkészült.
- **ÁTVEZETÉS:** „Köszönöm a figyelmet — a technikai architektúrát és a modellek részleteit a Presentation 2 mutatja be.”
- **VÁRHATÓ KÉRDÉS:** *Miért őriztétek meg az eredeti 1. prezentációt is?* — Történeti átláthatóság miatt: a 2026-10-21-én bemutatott fájl érintetlen, a módosításokat ez a változat és az ADR-ek dokumentálják.
