---
title: "Presentation 1 (Revised SSL) — 2026-ST-02"
text-scale: 84%
h1-scale: 92%
h2-scale: 86%
h3-scale: 86%
quote-scale: 85%
---

<!-- @slide Cím -->
<!-- @slide-theme slate cyan zinc -->
<!-- @set-align center -->
<!-- @set-width 88% -->

<!-- @space -->

<!-- @scale 115% -->
# Hálózati anomáliák felismerése önfelügyelt gépi tanulással

<!-- @gap 2 -->

Horváth Ádám · DJLZI4  
Témavezető (projektbrief szerint): Tamás STORCZ  
Projektazonosító: **2026-ST-02** · *P1 átdolgozott, kizárólagos SSL-változat*

<!-- @gap 1 -->

Normál forgalomból tanuló önfelügyelt rendszer · pontszám és lista · passzív IDS

<!-- @space -->

<!-- @note -->
> **FŐ MONDAT:** Átdolgozott P1: téma és CIC-IDS2017 jóváhagyva, kizárólag önfelügyelt (SSL) modellek.
> **MONDD EL:** Ez a 2026-10-21-én bemutatott P1 módszertanilag frissített funkcionális változata (az eredeti `03-presentation-1.md` változatlanul megőrizve). A fő változás: kivezettük az Isolation Forestet, és tiszta SSL-összehasonlításra álltunk át.
> **FOGALMAK:** *SSL (Self-Supervised Learning)* = címke nélküli adatból önmaga generál tanulófeladatot. *Score* = gyanúszám (nagyobb = gyanúsabb).
> **FIGYELJ:** Ne ígérj blokkolást vagy éles SOC-ot, és ne tarts mélytanulási matek-előadást ezen a funkcionális decken.
> **ÁTVEZETÉS:** „Nézzük meg röviden, milyen gyakorlati problémát oldunk meg ezzel a megközelítéssel.”
> **VÁRHATÓ KÉRDÉS:** *Miért van két P1 fájl a repóban?* — Az eredeti 2026-10-21-i beadás történeti megőrzése miatt (`03-presentation-1.md`), míg ez a változat a jóváhagyott SSL-irányt tükrözi.

---

<!-- @slide Probléma -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AB collapse -->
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
<!-- @layout AAA/BCD/BCD/BCD collapse -->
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
<!-- @layout AA/BC/BC/BC collapse -->
<!-- @set-align left -->

## Jóváhagyott hatókör

***

<!-- @bg emerald-950/30 -->
<!-- @set-align left -->

### Benne (`ADR-001`, `ADR-003`)

- Jóváhagyott **CIC-IDS2017** benchmark
- Normal-only előfeldolgozás
- **2 kizárólagos SSL** modell (klasszikus nélkül)
- Validált $\gamma$ küszöb, metrikák, UI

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
> **FOGALMAK:** *Kizárólagos SSL* = nincs Isolation Forest, OCSVM vagy PCA aktív modellként. *$\gamma$* = validációs döntési küszöb.
> **FIGYELJ:** Semmilyen tűzfalszabály-írás nem készül.
> **ÁTVEZETÉS:** „Mi alapján mérjük majd, hogy ez a hatókör sikeresen teljesült?”
> **VÁRHATÓ KÉRDÉS:** *Miért tiltott az automatikus blokkolás?* — A projektbrief kifejezetten passzív elemzői detekciót enged; aktív tűzfal-beavatkozás és forgalomgenerálás hatókörön kívüli (`ADR-001`).

---

<!-- @slide Sikerkritériumok -->
<!-- @slide-theme slate cyan zinc -->
<!-- @set-align left -->
<!-- @set-width 92% -->

## Mérhető sikerkritériumok

<!-- @set-scale 92% -->

1. CIC-IDS2017 minőségjelentés és hibakezelés (`NaN`, `Inf`, duplikáció)
2. Tanítás **csak `BENIGN`** forgalmon; szivárgásmentes `val_normal` és `test`
3. **2 eltérő SSL-paradigma** futtatása azonos PyTorch protokollon
4. **Average Precision (AP)**, **AUROC**, **TPR @ rögzített FPR** és **LOAFO**
5. Rendezhető anomálialista validált $\gamma$ küszöbbel (UI)

<!-- @callout tip -->
> **Állapot:** tervezett mérföldkövek a 2. félévre — még nincsenek mért CIC-számok

<!-- @note -->
> **FŐ MONDAT:** Öt objektív sikerfeltétel — a valós CIC-számokat kizárólag a 2. félév mérései adják.
> **MONDD EL:** Tervezett ≠ mért! A CIC-IDS2017 erősen kiegyensúlyozatlan, ezért Average Precision (AP) és TPR@1%FPR a mérvadó, nem az accuracy.
> **FOGALMAK:** *Average Precision (AP)* = Precision–Recall teljesítmény szabványos összefoglalója. *LOAFO* = Leave-One-Attack-Family-Out (egy támadáscsalád teljesen kimarad a hangolásból).
> **FIGYELJ:** Soha ne mondj kitalált százalékot!
> **ÁTVEZETÉS:** „Nézzük meg funkcionális szinten, melyik két kizárólagos önfelügyelt irányt hasonlítjuk össze.”
> **VÁRHATÓ KÉRDÉS:** *Miért nem accuracy-t használtok?* — Ritka támadáscsaládoknál (<1%) a mindent normálnak jelző dummy modell is ~99% accuracy-t kap, miközben egyetlen támadást sem talál meg.

---

<!-- @slide Két SSL módszer -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BC/BC/BC collapse -->
<!-- @set-align left -->

## Két kizárólagos SSL-irány · Nincs IF / OCSVM / PCA (`ADR-003`)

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

Tanult neurális transzformációk + DCL;  
pontszám = közvetlenül a DCL-érték.

<!-- @note -->
> **FŐ MONDAT:** Két független SSL-paradigma: rekonstrukciós Masked DAE és kontrasztív NeuTraL AD — győztes csak mérés után.
> **MONDD EL:** Funkcionális szinten tartsd röviden: mindkét modell tiszta önfelügyelt neurális háló PyTorch-ban, nincs előre kikiáltott győztes. A matematikai részletek a Presentation 2 témái.
> **FOGALMAK:** *Pretext task* = önfelügyelt segédfeladat (maszk-visszaépítés vs transzformáció-megkülönböztetés). *DCL* = Deterministic Contrastive Loss.
> **FIGYELJ:** Ne keveredj mély matematikai levezetésbe P1-en — az a P2-n következik!
> **ÁTVEZETÉS:** „Hogyan jut el a nyers CIC-IDS2017 flow-adat eddig a két modellig és az elemzői listáig?”
> **VÁRHATÓ KÉRDÉS:** *Miért vezettétek ki az Isolation Forestet?* — Nem önfelügyelt reprezentációtanuló módszer; két eltérő SSL-paradigma közös PyTorch protokollon való összevetése módszertanilag tisztább (`ADR-003`).

---

<!-- @slide Felhasználói út -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BB/BB/CC/CC collapse -->
<!-- @set-align left -->

## Fő felhasználói út és adat

***

<!-- @contain -->
<!-- @set-align center -->

```mermaid
flowchart LR
  A[CIC-IDS2017 betöltés] --> B[Minőség + tisztítás]
  B --> C[Normal-only SSL tanítás]
  C --> D[val_normal gamma küszöb]
  D --> E[Lista + SSL összehasonlítás]
```

***

<!-- @set-align left -->
<!-- @bg slate-900/20 -->
<!-- @set-scale 88% -->

- **Adat:** **CIC-IDS2017** (jóváhagyva); Engelen et al. (2021/2022) javított kiadás ajánlott
- **Szivárgásvédelem:** `Flow ID`, IP, `Timestamp` és címke tiltva; scaler `fit` csak `train_normal`-on
- **Küszöb:** `val_normal` FPR-cél ($\alpha$) alapján kalibrált $\gamma$ (`ADR-004`)

<!-- @note -->
> **FŐ MONDAT:** CIC-IDS2017 jóváhagyva (Engelen-kiadás ajánlott); szigorú szivárgásmentes pipeline `val_normal` $\gamma$ küszöbbel.
> **MONDD EL:** Mutasd a Mermaid nyilakat: betöltés → tisztítás → normal-only tanítás → validációs küszöb → lista/összehasonlítás.
> **FOGALMAK:** *Leakage* = teszt- vagy azonosító-információ beszivárgása a tanulásba. *`val_normal`* = külön normál halmaz a $\gamma$ küszöb kalibrálására.
> **FIGYELJ:** Pontosan fogalmazz: a CIC-IDS2017 jóváhagyott, az Engelen-féle javított kiadás szakmailag ajánlott.
> **ÁTVEZETÉS:** „Végül foglaljuk össze, hol tart a projekt most és mi a következő mérföldkő.”
> **VÁRHATÓ KÉRDÉS:** *Hogyan választjátok a küszöböt?* — Kizárólag a `val_normal` pontszámeloszlás előre rögzített FPR-kvantiliséből ($\gamma = Q_{1-\alpha}$, alapértelmezett 1% validációs cél-FPR), a `test` halmaz érintése nélkül (`ADR-004`).

---

<!-- @slide Roadmap -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BB/BB/BB/CC/CC collapse -->
<!-- @set-align left -->

## Állapot és következő lépések

***

<!-- @contain -->
<!-- @set-align center -->

```mermaid
flowchart LR
  P1[P1: 10-21] --> SSL[SSL + ADR] --> P2[P2: 12-02] --> F2[2. félév MVP]
```

***

<!-- @set-align left -->
<!-- @bg slate-900/20 -->
<!-- @set-scale 88% -->

- **Alapok:** téma és CIC-IDS2017 jóváhagyva (`00-application.md`, `ADR-001..002`)
- **Specifikáció + P1-revised:** kizárólagos SSL-irányra frissítve (`ADR-003`)
- **Feladatkövetés:** **GitHub Projects** javasolt *(élő tábla még nincs; Trello-csere egyeztetésre vár)*
- **Következő lépés:** **Presentation 2** (`2026-12-02`) és 2. féléves prototípus

<!-- @note -->
> **FŐ MONDAT:** P1 leadva, SSL újratervezés lezárva, következő állomás a P2 (12.02.) és a 2. féléves prototípus.
> **MONDD EL:** Minden módszertani döntés ADR-ben dokumentált. A 2. féléves munkacsomagok GitHub Projects-re előkészítve állnak; az élő tábla létrehozása és a Trello kiváltásának egyeztetése manuális lépés.
> **FOGALMAK:** *ADR* = Architecture Decision Record (döntési napló).
> **FIGYELJ:** Ne találj ki nem létező GitHub Projects URL-t, és ne állítsd, hogy a Trello kiváltása már hivatalosan megerősített.
> **ÁTVEZETÉS:** „Köszönöm a figyelmet — a részletes SSL-architektúrát és protokoll-indoklást a Presentation 2 mutatja be; várom a kérdéseket!”
> **VÁRHATÓ KÉRDÉS:** *Miért maradt meg az eredeti `03-presentation-1.md` is?* — Történeti integritás miatt: a 2026-10-21-én leadott verziót nem írjuk felül, a módszertani frissítés a `03-presentation-1-revised.md`-ben és az ADR-ekben követhető.
