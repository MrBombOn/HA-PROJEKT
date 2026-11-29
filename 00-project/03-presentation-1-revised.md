---
title: "Presentation 1 (Revised SSL) — 2026-ST-02"
---

<!-- @slide Cím -->
<!-- @slide-theme slate cyan zinc -->
<!-- @set-align center -->
<!-- @set-width 88% -->

<!-- @space -->

<!-- @scale 120% -->
# Hálózati anomáliák felismerése önfelügyelt gépi tanulással

<!-- @gap 2 -->

Horváth Ádám · DJLZI4  
Témavezető (projektbrief szerint): Tamás STORCZ  
Projektazonosító: **2026-ST-02** · *P1 átdolgozott, kizárólagos SSL-változat*

<!-- @gap 1 -->

Normál forgalomból tanuló önfelügyelt rendszer · pontszám és lista · nem blokkoló IDS

<!-- @space -->

<!-- @note -->
> **FŐ MONDAT:** Átdolgozott P1: téma és CIC-IDS2017 jóváhagyva, kizárólag önfelügyelt (SSL) modellek.
> **MONDD EL:** Ez a 2026-10-21-én bemutatott P1 módszertanilag frissített verziója (az eredeti megőrizve). A különbség: kivezettük az Isolation Forestet, tiszta SSL-összehasonlításra álltunk át.
> **FOGALMAK:** *SSL (Self-Supervised Learning)* = címke nélküli adatból önmaga generál tanulófeladatot. *Score* = gyanúszám (nagyobb = gyanúsabb).
> **FIGYELJ:** Ne ígérj blokkolást vagy éles SOC-ot.
> **ÁTVEZETÉS:** „Nézzük meg röviden, milyen gyakorlati problémát oldunk meg ezzel a megközelítéssel.”

---

<!-- @slide Probléma -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AB -->
<!-- @set-align left -->
<!-- @set-width 92% -->

## Probléma és cél

<!-- @gap 1 -->

Szokatlan hálózati mintázatok hibára, konfigurációs gondra vagy támadásra utalhatnak.

A cél: olyan **önfelügyelt** rendszer, amely a **normál** forgalomból tanul reprezentációt, és pontszámmal jelzi az eltérést.

***

<!-- @set-align left -->
<!-- @bg slate-900/25 -->

### A kulcskérdés

Nem minden hálózati incidenshez van előre címkézett támadóminta.

Mennyire sérti meg egy új **flow** a normál forgalom megtanult szerkezetét?

<!-- @note -->
> **FŐ MONDAT:** A kérdés a normál szerkezettől való eltérés — támadáscímke nélkül tanulunk.
> **MONDD EL:** Címke csak a végső méréshez kell (`test`), nem a tanítás célváltozója. Anomália ≠ biztos támadás.
> **FOGALMAK:** *Flow* = egy kétirányú hálózati kapcsolat statisztikai jellemzői. *Anomália* = eltérés a megszokott normáltól.
> **FIGYELJ:** Ne ígérj 100%-os zero-day védelmet.
> **ÁTVEZETÉS:** „Ki használja majd ezt a kimenetet, és milyen szerepkörökben?”
> **VÁRHATÓ KÉRDÉS:** *Ha nincs támadáscímke a tanításkor, honnan tudjuk, hogy jó-e a modell?* — A támadáscímkék kizárólag a szeparált `test` és LOAFO kiértékelésben jelennek meg.

---

<!-- @slide Célfelhasználók -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AAA/BCD -->
<!-- @set-align center -->

## Célfelhasználók

***

<!-- @bg slate-900/20 -->
<!-- @set-align center -->

### Elemző

Pontszámos listát és top eltérő jellemzőket néz át.  
Nincs hálózati beavatkozás.

***

<!-- @bg slate-900/20 -->
<!-- @set-align center -->

### Kutató / hallgató

Két **SSL** módszert hasonlít össze  
azonos PyTorch protokollon.

***

<!-- @bg slate-900/20 -->
<!-- @set-align center -->

### Témavezető

Módszertani tisztaság és hatókör  
átláthatóságát ellenőrzi.

<!-- @note -->
> **FŐ MONDAT:** Elemző listát vizsgál · te két SSL-modellt vetsz össze · témavezető a protokollt ellenőrzi.
> **MONDD EL:** Egyfelhasználós helyi MVP készül a 2. félévben (`Streamlit`). Nincs többfelhasználós portál vagy céges adat.
> **FOGALMAK:** *Streamlit* = tervezett MVP felület; CLI+export csak tartalék.
> **FIGYELJ:** Szereplők tisztán elkülönülnek (`UC-01`–`UC-06`).
> **ÁTVEZETÉS:** „Ezekből a szerepkörökből következik a szigorúan rögzített hatókörünk is.”
> **VÁRHATÓ KÉRDÉS:** *Kell-e jogosultságkezelés (RBAC) vagy bejelentkezés?* — Nem, a 2. féléves prototípus helyi, egyfelhasználós elemzői és kutatói MVP.

---

<!-- @slide Hatókör -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BC -->
<!-- @set-align left -->

## Jóváhagyott hatókör

***

<!-- @bg emerald-950/30 -->
<!-- @set-align left -->

### Benne (`ADR-001`, `ADR-003`)

- Jóváhagyott **CIC-IDS2017** benchmark
- Szivárgásmentes normal-only előfeldolgozás
- **2 kizárólagos SSL** modell (klasszikus baseline nélkül)
- Validált küszöb, metrikák és elemzői UI

***

<!-- @bg rose-950/25 -->
<!-- @set-align left -->

### Kívül (`UC-06`, `FR-18`)

- Támadásvégrehajtás / exploit
- Forgalomgenerálás
- Automatikus tűzfal-blokkolás

<!-- @note -->
> **FŐ MONDAT:** Benne: CIC-IDS2017 + 2 tiszta SSL modell + metrika + UI. Kívül: támadás és automatikus blokkolás.
> **MONDD EL:** Hangosan mondd ki a „kívül” oszlopot! Ez kötelező biztonsági határ a briefben is.
> **FOGALMAK:** *Kizárólagos SSL* = nincs Isolation Forest, OCSVM vagy PCA aktív modellként.
> **FIGYELJ:** Semmilyen tűzfalszabály-írás nem készül.
> **ÁTVEZETÉS:** „Mi alapján mérjük majd, hogy ez a hatókör sikeresen teljesült?”
> **VÁRHATÓ KÉRDÉS:** *Miért tiltott az automatikus blokkolás?* — A projektbrief kifejezetten passzív elemzői detekciót enged; aktív tűzfal-beavatkozás és forgalomgenerálás hatókörön kívüli (`ADR-001`).

---

<!-- @slide Sikerkritériumok -->
<!-- @slide-theme slate cyan zinc -->
<!-- @set-align left -->
<!-- @set-width 88% -->

## Mérhető sikerkritériumok

<!-- @gap 1 -->

1. CIC-IDS2017 minőségjelentés és hibakezelés (`NaN`, `Inf`, duplikáció)
2. Tanítás **csak `BENIGN`** forgalmon; szivárgásmentes `val_normal` és `test`
3. **2 eltérő SSL-paradigma** futtatása azonos PyTorch protokollon
4. **PR-AUC**, **AUROC**, **TPR @ rögzített FPR** és **LOAFO** általánosítás
5. Rendezhető anomálialista validált küszöbbel (UI)

<!-- @gap 1 -->

<!-- @callout tip -->
> **Állapot:** tervezett mérföldkövek a 2. félévre — még nincsenek mért CIC-számok

<!-- @note -->
> **FŐ MONDAT:** Öt objektív sikerfeltétel — a számokat kizárólag a 2. félév mérései adják.
> **MONDD EL:** Tervezett ≠ mért! A CIC-IDS2017 erősen kiegyensúlyozatlan, ezért PR-AUC és TPR@1%FPR a mérvadó, nem az accuracy.
> **FOGALMAK:** *PR-AUC* = Precision–Recall görbe alatti terület. *LOAFO* = Leave-One-Attack-Family-Out (egy támadáscsalád teljesen kimarad a hangolásból).
> **FIGYELJ:** Soha ne mondj kitalált százalékot!
> **ÁTVEZETÉS:** „Nézzük meg, melyik két kizárólagos önfelügyelt modellt hasonlítjuk össze ezen a protokollon.”
> **VÁRHATÓ KÉRDÉS:** *Miért nem accuracy-t használtok?* — Ritka támadáscsaládoknál (<1%) a mindent normálnak jelző dummy modell is ~99% accuracy-t kap, miközben egyetlen támadást sem talál meg.

---

<!-- @slide Két SSL módszer -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BC -->
<!-- @set-align left -->

## Két kizárólagos SSL-irány

<!-- @callout info -->
> Nincs Isolation Forest / OCSVM / PCA · Győztes csak mérés után (`ADR-003`)

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

### A · Masked Denoising AE

**Prediktív / rekonstrukciós SSL.**  
Maszkolt flow-jellemzők visszaállítása;  
pontszám = rekonstrukciós hiba.

***

<!-- @bg cyan-950/30 -->
<!-- @set-align left -->

### B · NeuTraL AD (ICML 2021)

**Kontrasztív transzformációs SSL.**  
Tanulható neurális transzformációk + DCL;  
pontszám = közvetlenül a DCL-érték.

<!-- @note -->
> **FŐ MONDAT:** Két független SSL-paradigma: rekonstrukciós Masked DAE és kontrasztív NeuTraL AD.
> **MONDD EL:** Az eredeti P1 óta ez a fő módszertani előrelépés: mindkét modell tiszta önfelügyelt neurális háló PyTorch-ban, nincs előre kikiáltott győztes.
> **FOGALMAK:** *Pretext task* = önfelügyelt segédfeladat (maszk-visszaépítés vs transzformáció-megkülönböztetés). *DCL* = Deterministic Contrastive Loss.
> **FIGYELJ:** Részletek a Presentation 2-n!
> **ÁTVEZETÉS:** „Hogyan jut el a nyers CIC-IDS2017 flow-adat eddig a két modellig és az elemzői listáig?”
> **VÁRHATÓ KÉRDÉS:** *Miért vezettétek ki az Isolation Forestet?* — Nem önfelügyelt reprezentációtanuló módszer; két eltérő SSL-paradigma közös PyTorch protokollon való összevetése módszertanilag tisztább (`ADR-003`).

---

<!-- @slide Felhasználói út -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout A/BC -->
<!-- @set-align left -->

## Fő felhasználói út és adat

***

<!-- @contain -->
<!-- @set-align center -->

```mermaid
flowchart LR
  A[CIC-IDS2017 betöltés] --> B[Minőség + tisztítás]
  B --> C[Normal-only SSL tanítás]
  C --> D[val_normal küszöb]
  D --> E[Lista + SSL összehasonlítás]
```

***

<!-- @set-align left -->
<!-- @bg slate-900/20 -->

- **Adathalmaz:** **CIC-IDS2017** (jóváhagyva, Engelen et al. 2021/2022 hibajavítási tanulságokkal)
- **Szivárgásvédelem:** `Flow ID`, IP, `Timestamp` tiltva; skálázó csak `train_normal`-on
- **Küszöb:** `val_normal` FPR-cél alapján (`ADR-004`)

<!-- @note -->
> **FŐ MONDAT:** CIC-IDS2017 jóváhagyva; szigorú szivárgásmentes pipeline `val_normal` küszöbbel.
> **MONDD EL:** Mutasd a Mermaid nyilakat: betöltés → tisztítás → normal-only tanítás → validációs küszöb → lista/összehasonlítás.
> **FOGALMAK:** *Leakage* = teszt- vagy azonosító-információ beszivárgása a tanulásba. *`val_normal`* = külön normál halmaz a küszöb kalibrálására.
> **FIGYELJ:** Nincs automatikus blokkolás a folyamat végén.
> **ÁTVEZETÉS:** „Végül foglaljuk össze, hol tart a projekt most és mi a következő mérföldkő.”
> **VÁRHATÓ KÉRDÉS:** *Hogyan választjátok a küszöböt?* — Kizárólag a `val_normal` pontszámeloszlás előre rögzített FPR-kvantiliséből (alapértelmezett 1% FPR), a `test` halmaz érintése nélkül (`ADR-004`).

---

<!-- @slide Roadmap -->
<!-- @slide-theme slate cyan zinc -->
<!-- @set-align left -->
<!-- @set-width 88% -->

## Állapot és következő lépések

<!-- @gap 1 -->

```mermaid
flowchart LR
  P1[P1 leadva 10-21] --> SSL[SSL újratervezés + ADR]
  SSL --> P2[P2 technikai javaslat 12-02]
  P2 --> F2[2. félév PyTorch + Streamlit]
```

<!-- @gap 1 -->

- **Téma és CIC-IDS2017:** jóváhagyva (`ADR-001`, `ADR-002`)
- **Specifikáció és P1-revised:** összehangolva a kizárólagos SSL-döntéssel (`ADR-003`)
- **Feladatkövetés:** **GitHub Projects** (nem Trello)
- **Következő mérföldkő:** **Presentation 2** (2026-12-02) és 2. féléves prototípus

<!-- @note -->
> **FŐ MONDAT:** P1 leadva, SSL újratervezés lezárva, következő állomás a P2 (12.02.) és a 2. féléves prototípus.
> **MONDD EL:** A feladatkövetés GitHub Projects-ben történik. Minden módszertani döntés ADR-ben dokumentált.
> **FOGALMAK:** *ADR* = Architecture Decision Record (döntési napló).
> **FIGYELJ:** Ne találj ki nem létező GitHub Projects URL-t.
> **ÁTVEZETÉS:** „Köszönöm a figyelmet — a részletes SSL-architektúrát és protokoll-indoklást a Presentation 2 mutatja be; várom a kérdéseket!”
> **VÁRHATÓ KÉRDÉS:** *Miért maradt meg az eredeti `03-presentation-1.md` is?* — Történeti integritás miatt: a 2026-10-21-én leadott verziót nem írjuk felül, a módszertani frissítés a `03-presentation-1-revised.md`-ben és az ADR-ekben követhető.
