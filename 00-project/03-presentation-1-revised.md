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
> **ELMONDANDÓ SZÖVEG:** Jó napot kívánok. Ez a 2026-10-21-én bemutatott első prezentációm átdolgozott változata. A projektem célja a hálózati anomáliák felismerése önfelügyelt gépi tanulással. Az Isolation Forestet kivettem, és csak önfelügyelt irányt tartok meg.
> **FOGALMAK ÉS RÖVIDÍTÉSEK:** SSL — Self-Supervised Learning — önfelügyelt tanulás
> **ÁTVEZETÉS:** Most a problémát és a célt mutatom meg.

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
> **ELMONDANDÓ SZÖVEG:** A problémám az, hogy a szokatlan forgalom veszélyes lehet, de új esetekhez nem mindig van kész címke. A projektem célja, hogy normál forgalomból tanuljak, és pontszámmal jelezzem a gyanús eseményeket.
> **FOGALMAK ÉS RÖVIDÍTÉSEK:** Flow — hálózati kapcsolat összefoglalója · Anomália — eltérés a megszokottól
> **ÁTVEZETÉS:** Nézzük, kik használják majd a rendszert.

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
> **ELMONDANDÓ SZÖVEG:** Három szerepet különböztetek meg: az elemző a listát nézi, a hallgató a két SSL módszert hasonlítja össze, a témavezető a módszertant ellenőrzi. A tervezett felület helyi, egyfelhasználós prototípus lesz.
> **FOGALMAK ÉS RÖVIDÍTÉSEK:** MVP — Minimum Viable Product — első használható változat · Streamlit — Python webes felületkészítő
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
> **ELMONDANDÓ SZÖVEG:** A rendszerem passzív. A témavezető rögzítette a kizárólagos önfelügyelt irányt és az Isolation Forest eltávolítását. Automatikus blokkolást, támadást és klasszikus detektorokat nem tervezek.
> **FOGALMAK ÉS RÖVIDÍTÉSEK:** SSL — Self-Supervised Learning — önfelügyelt tanulás · Isolation Forest — klasszikus fa-alapú detektor
> **ÁTVEZETÉS:** Most a felhasználói folyamatot mutatom.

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
> **ELMONDANDÓ SZÖVEG:** Négy lépésben dolgozom: betöltöm az adatot, előkészítem, lefuttatom a két SSL modellt, majd átnézem a gyanús listát. A felület a 2. félévben készül el.
> **FOGALMAK ÉS RÖVIDÍTÉSEK:** Előfeldolgozás — tisztítás és felkészítés · Leakage — adatszivárgás
> **ÁTVEZETÉS:** Nézzük a fő követelményeket.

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
> **ELMONDANDÓ SZÖVEG:** A rendszernek ellenőriznie kell az adatot, csak normálból szabad tanulnia, a küszöböt külön validációból kell kapnia, és szűrhető listát kell adnia. A CIC-mérést a 2. félévben végzem el.
> **FOGALMAK ÉS RÖVIDÍTÉSEK:** AP — Average Precision — átlagos precision · FPR — False Positive Rate — téves pozitív arány
> **ÁTVEZETÉS:** Röviden a két SSL irány következik.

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
> **ELMONDANDÓ SZÖVEG:** Két különböző tanulási elvet választottam. A Masked DAE hiányos adatot állít helyre. A NeuTraL AD tanult változatokat hasonlít össze. Győztest nem hirdetek előre.
> **FOGALMAK ÉS RÖVIDÍTÉSEK:** Masked DAE — Masked Denoising Autoencoder — maszkolt zajálló autoencoder · NeuTraL AD — Neural Transformation Learning for Anomaly Detection
> **ÁTVEZETÉS:** Zárásként az állapotot és a következő lépéseket mondom el.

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
> **ELMONDANDÓ SZÖVEG:** Az első féléves funkcionális alapok készen állnak. A technikai részleteket a második prezentációmban mutatom be. A következő nagy lépés a 2. féléves megvalósítás. Köszönöm a figyelmet.
> **FOGALMAK ÉS RÖVIDÍTÉSEK:** ADR — Architecture Decision Record — architektúra-döntési rekord · MVP — Minimum Viable Product — első használható változat
> **ÁTVEZETÉS:** Köszönöm. A technikai részletek a Presentation 2 anyagában vannak.
