---
title: "Presentation 1 (Revised SSL) — 2026-ST-02"
text-scale: 82%
h1-scale: 88%
h2-scale: 84%
h3-scale: 84%
quote-scale: 84%
---

<!-- @slide Cím -->
<!-- @slide-theme slate cyan zinc -->
<!-- @set-align center -->
<!-- @set-width 88% -->

<!-- @space -->

# Hálózati anomáliák felismerése önfelügyelt gépi tanulással

<!-- @gap 2 -->

**Horváth Ádám (`DJLZI4`)** · Témavezető: Tamás STORCZ *(brief szerint)*  
Projekt: **2026-ST-02** · *1. prezentáció — átdolgozott, kizárólagos SSL-változat*

<!-- @gap 1 -->

Normál forgalomból tanuló passzív rendszer · pontszám és lista · PowerMD: [prmd.atom-forge.eu/docs](https://prmd.atom-forge.eu/docs)

<!-- @space -->

<!-- @note -->
> **FŐ MONDAT:** Az 1. prezentáció SSL-tiszta, funkcionális változata: téma és CIC-IDS2017 jóváhagyva, csak önfelügyelt modellek.
> **MONDD EL:** Ez a 2026-10-21-én bemutatott 1. prezentáció frissített változata (az eredeti `03-presentation-1.md` változatlanul megmaradt). A legfőbb változás, hogy kivezettük az Isolation Forestet, és két önfelügyelt (SSL) megközelítésre fókuszálunk.
> **FOGALMAK:** *SSL (Self-Supervised Learning)* = címke nélküli adatból önmaga képez tanulófeladatot. *Score* = gyanúszám (nagyobb = gyanúsabb).
> **FIGYELJ:** Ne ígérj aktív blokkolást vagy éles SOC-rendszert, és ne menj mély matematikába ezen a funkcionális decken.
> **ÁTVEZETÉS:** „Nézzük meg röviden, milyen gyakorlati problémát old meg a rendszer.”
> **VÁRHATÓ KÉRDÉS:** *Miért van két 1. prezentáció a repóban?* — Az eredeti 2026-10-21-i beadás történeti megőrzése miatt (`03-presentation-1.md`), míg ez a változat a véglegesített SSL-irányt mutatja.

---

<!-- @slide Probléma és cél -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BC/BC/BC collapse -->
<!-- @set-align left -->

## Probléma és projektcél

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

### A probléma

- A szokatlan hálózati forgalom hibára vagy támadásra utalhat
- Új incidensekhez nincs mindig előre címkézett támadóminta
- A szabályalapú rendszerek nehezen követik az ismeretlen mintázatokat

***

<!-- @bg cyan-950/30 -->
<!-- @set-align left -->

### A projekt célja

- **Normál** forgalomból tanuló **önfelügyelt (SSL)** detektorok
- Minden hálózati flow kap egy **anomáliapontszámot**
- Az elemző rendezett listában látja a leginkább eltérő eseteket

<!-- @note -->
> **FŐ MONDAT:** Támadáscímke nélkül, kizárólag normál forgalomból tanuljuk meg a megszokott viselkedést, és pontszámmal jelezzük az eltérést.
> **MONDD EL:** A lényeg, hogy a tanításhoz nem kell ember által felcímkézett támadás. A címkéket csak a végső kiértékeléshez (`test`) használjuk, és egy magas pontszám gyanút jelent, nem biztos támadást.
> **FOGALMAK:** *Flow* = egy kétirányú hálózati kapcsolat összegzett statisztikai rekordja. *Anomália* = eltérés a megtanult normáltól.
> **FIGYELJ:** Ne ígérj 100%-os zero-day védelmet.
> **ÁTVEZETÉS:** „Nézzük meg, kik használják majd ezt a rendszert.”
> **VÁRHATÓ KÉRDÉS:** *Honnan tudjátok, hogy jó-e a modell, ha tanításkor nincs címke?* — A támadáscímkék kizárólag a szeparált teszthalmazon és a LOAFO vizsgálatban jelennek meg.

---

<!-- @slide Célfelhasználók -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AAA/BCD/BCD/BCD collapse -->
<!-- @set-align center -->

## Célfelhasználók

***

<!-- @bg slate-900/25 -->
<!-- @set-align center -->

### Elemző

Rendezett riasztási listát és top eltérő jellemzőket vizsgál.  
Nem nyúl a hálózathoz.

***

<!-- @bg cyan-950/30 -->
<!-- @set-align center -->

### Kutató / hallgató

Két **SSL** modellt vet össze azonos PyTorch protokollon, reprodukálhatóan.

***

<!-- @bg slate-900/25 -->
<!-- @set-align center -->

### Témavezető

Ellenőrzi a módszertani tisztaságot, a hatókört és a dokumentációt.

<!-- @note -->
> **FŐ MONDAT:** Három szerepkör: az elemző listát vizsgál, a hallgató két SSL-modellt hasonlít össze, a témavezető a módszertant ellenőrzi.
> **MONDD EL:** A 2. félévben helyi, egyfelhasználós MVP felület készül (`Streamlit`). Nincs többfelhasználós céges portál vagy érzékeny éles adat.
> **FOGALMAK:** *MVP* = minimálisan működőképes, bemutatható prototípus. *Streamlit* = Python-alapú webes elemzői felület.
> **FIGYELJ:** Ne ígérj jogosultságkezelést (RBAC) vagy felhős üzemeltetést.
> **ÁTVEZETÉS:** „Ezekből a szerepkörökből fakad a jóváhagyott hatókör és a P1 óta történt frissítés.”
> **VÁRHATÓ KÉRDÉS:** *Szükséges felhasználói bejelentkezés a prototípushoz?* — Nem, a 2. féléves rendszer helyi, egyfelhasználós oktatási és kutatási MVP.

---

<!-- @slide Hatókör és döntések -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BC/BC/BC collapse -->
<!-- @set-align left -->

## Jóváhagyott hatókör és frissített döntések

***

<!-- @bg emerald-950/30 -->
<!-- @set-align left -->

### Hatókörön belül (`ADR-001`–`003`)

- Jóváhagyott **CIC-IDS2017** benchmark
- Kizárólagos **SSL**: Isolation Forest kivezetve
- Szivárgásmentes előfeldolgozás és `val_normal` γ küszöb
- Elemzői anomálialista és modell-összehasonlítás

***

<!-- @bg rose-950/25 -->
<!-- @set-align left -->

### Hatókörön kívül (`UC-06`, `FR-18`)

- Támadásvégrehajtás és exploit
- Aktív forgalomgenerálás
- Automatikus tűzfal-blokkolás (IPS)
- Klasszikus felügyelet nélküli detektorok (IF, OCSVM, LOF, PCA)

<!-- @note -->
> **FŐ MONDAT:** Passzív detekció jóváhagyott CIC-IDS2017 adaton, kizárólag SSL modellekkel; nincs támadás, blokkolás vagy Isolation Forest.
> **MONDD EL:** Emeld ki a P1 óta történt döntést: a témavezetői visszajelzés és a projektirány alapján a CIC-IDS2017 jóváhagyva, az Isolation Forest pedig teljesen kivezetve. A jobb oszlop kötelező biztonsági határ.
> **FOGALMAK:** *Passzív IDS* = csak elemez és jelez, nem blokkol forgalmat. *γ küszöb* = validációs döntési határérték.
> **FIGYELJ:** Különítsd el: a CIC-IDS2017 jóváhagyott, az Engelen-féle javított kiadás szakmailag javasolt.
> **ÁTVEZETÉS:** „Nézzük meg, hogyan használja majd az elemző az alkalmazást lépésről lépésre.”
> **VÁRHATÓ KÉRDÉS:** *Miért tiltott az automatikus tűzfal-blokkolás?* — A projektbrief szigorúan passzív, nem beavatkozó elemzői rendszert ír elő (`ADR-001`).

---

<!-- @slide Felhasználói folyamat -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BB/BB/CC/CC collapse -->
<!-- @set-align left -->

## Felhasználói munkafolyamat és képességek

***

<!-- @contain -->
<!-- @set-align center -->

```mermaid
flowchart LR
  A[1. Adatbetöltés] --> B[2. Előfeldolgozás]
  B --> C[3. SSL futtatás]
  C --> D[4. Anomáliák listája]
```

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

- **Adatbetöltés:** CIC-IDS2017 beolvasás és adatminőségi riport
- **Előfeldolgozás:** `Flow ID` / IP / `Timestamp` tiltása, tisztítás, normal-only split
- **Futtatás és lista:** 2 SSL modell összevetése, validált γ küszöb, szűrhető riasztások

<!-- @note -->
> **FŐ MONDAT:** Négy egyértelmű lépés visz a nyers flow-adattól a rendezett elemzői riasztási listáig.
> **MONDD EL:** Kövesd végig a négy dobozt: betöltés és hibariport → szivárgásmentes előfeldolgozás → két SSL modell futtatása → riasztások és összehasonlítás áttekintése.
> **FOGALMAK:** *Leakage* = azonosító- vagy tesztinformáció beszivárgása a tanításba. *`val_normal`* = külön normál validációs halmaz.
> **FIGYELJ:** Hangsúlyozd, hogy a felület a 2. félévben készül el, most a tervet mutatod be.
> **ÁTVEZETÉS:** „Milyen konkrét funkcionális követelmények és sikerkritériumok tartoznak ehhez?”
> **VÁRHATÓ KÉRDÉS:** *Mi történik, ha az adatban `Inf` vagy `NaN` érték van?* — A 2. lépésben automatikusan dokumentáljuk és szivárgásmentesen kezeljük, a `train_normal` csak tiszta `BENIGN` sorokat kaphat.

---

<!-- @slide Követelmények -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BC/BC/BC collapse -->
<!-- @set-align left -->

## Fő funkcionális követelmények és sikerkritériumok

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

### Kötelező képességek

- Adatminőségi ellenőrzés (`NaN`, `Inf`, duplikáció)
- Hard guard: `train_normal` 0 támadás (`FR-07`)
- Validációs γ küszöb `val_normal`-ról (`FR-12`)
- Szűrhető anomálialista + top-5 eltérő jellemző (`FR-19`)

***

<!-- @bg cyan-950/30 -->
<!-- @set-align left -->

### Mérhető siker (2. félév)

- **2 eltérő SSL modell** azonos PyTorch protokollon
- **Average Precision (AP)**, **AUROC**, **TPR / FPR**
- **LOAFO** általánosítási teszt ismeretlen támadáscsaládra
- *Állapot:* tervezett mérések — nincs még CIC-eredmény

<!-- @note -->
> **FŐ MONDAT:** Szigorú szivárgásvédelem, validációs γ küszöb és kiegyensúlyozatlan metrikák — még nincsenek mért CIC-számok.
> **MONDD EL:** Fontos őszintén kimondani: ezek a 2. féléves megvalósítás objektív mérőszámai. Ritka támadásoknál az accuracy félrevezető, ezért Average Precision-t és alacsony FPR melletti TPR-t használunk.
> **FOGALMAK:** *Average Precision (AP)* = Precision–Recall rangsorolási metrika. *LOAFO* = egy támadáscsalád kizárása a hangolásból.
> **FIGYELJ:** Soha ne mondj kitalált százalékos teljesítményt!
> **ÁTVEZETÉS:** „Röviden nézzük meg, melyik két önfelügyelt irányt hasonlítjuk össze.”
> **VÁRHATÓ KÉRDÉS:** *Miért nem jó az accuracy?* — Ha a támadás 1% alatti, a mindent normálnak jelző modell is 99% accuracy-t kap nulla detekcióval.

---

<!-- @slide Két SSL irány -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BC/BC/BC collapse -->
<!-- @set-align left -->

## Két kizárólagos önfelügyelt (SSL) irány

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

### A · Masked Denoising Autoencoder

- **Elv:** prediktív / maszkolt rekonstrukció
- Kitakart flow-jellemzők visszaállítása normál mintából
- Magas rekonstrukciós hiba → magas anomáliapontszám
- Közvetlen jellemző-szintű magyarázat (top-5 eltérés)

***

<!-- @bg cyan-950/30 -->
<!-- @set-align left -->

### B · NeuTraL AD (ICML 2021)

- **Elv:** tanult transzformációs kontrasztív SSL
- Különböző nézetekbe transzformálja a flow-t, majd összeveti őket
- Kézi augmentáció és negatív batch nélkül ad pontszámot
- **Nincs előre kihirdetett győztes** (`ADR-003`)

<!-- @note -->
> **FŐ MONDAT:** Két eltérő SSL-elv — maszkolt rekonstrukció és kontrasztív transzformáció — győztes hirdetése nélkül.
> **MONDD EL:** Funkcionális szinten ennyi bőven elég: a két modell két különböző szempontból tanulja meg a normál forgalmat. A matematikai és architekturális részleteket a Presentation 2 tárgyalja.
> **FOGALMAK:** *Pretext feladat* = az önfelügyelt segédfeladat, amiből a modell címke nélkül tanul.
> **FIGYELJ:** Ne tarts mélytanulási előadást ezen a funkcionális dián, és ne jelents ki győztest!
> **ÁTVEZETÉS:** „Zárásként nézzük meg a projekt jelenlegi állapotát és a következő lépéseket.”
> **VÁRHATÓ KÉRDÉS:** *Miért nem maradt bent az Isolation Forest baseline-nak?* — A végleges projektirány kizárólagos önfelügyelt összehasonlítást követ (`ADR-003`), két tiszta SSL-irány összevetésével.

---

<!-- @slide Következő lépések -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BB/BB/CC/CC collapse -->
<!-- @set-align left -->

## Állapot és következő lépések

***

<!-- @contain -->
<!-- @set-align center -->

```mermaid
flowchart LR
  P1[P1: 2026-10-21] --> SSL[SSL + ADR]
  SSL --> P2[P2: 2026-12-02]
  P2 --> F2[2. félév MVP]
```

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

- **Jóváhagyva:** téma (`2026-ST-02`) és CIC-IDS2017 (`ADR-001`–`002`)
- **Frissítve:** `02-specification.md`, `ADR-001`–`005`, szakirodalom (`22` forrás)
- **Következő lépés:** **Presentation 2** (`2026-12-02`) — kezdeti technikai javaslat
- **Projektkövetés:** 2. féléves feladatlista kész; élő tábla még nincs *(Trello vs GitHub Projects egyeztetés alatt)*

<!-- @note -->
> **FŐ MONDAT:** Az 1. féléves funkcionális alapok és SSL-döntések készen állnak; következő mérföldkő a Presentation 2 (12.02.).
> **MONDD EL:** Foglald össze röviden: a téma és az adathalmaz jóváhagyott, a specifikáció frissült, a technikai terv a 2. prezentációban következik. Az élő projektkövető tábla létrehozása és a Trello kiváltása oktatói egyeztetésre vár.
> **FOGALMAK:** *ADR* = Architecture Decision Record (rögzített döntési napló).
> **FIGYELJ:** Ne állítsd, hogy az élő GitHub Projects tábla már elkészült.
> **ÁTVEZETÉS:** „Köszönöm a figyelmet — a technikai architektúrát és a modellek részleteit a Presentation 2 mutatja be.”
> **VÁRHATÓ KÉRDÉS:** *Miért őriztétek meg az eredeti 1. prezentációt is?* — Történeti átláthatóság miatt: a 2026-10-21-én bemutatott fájl érintetlen, a módosításokat ez a változat és az ADR-ek dokumentálják.
