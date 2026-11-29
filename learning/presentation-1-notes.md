# Presentation 1 (Revised SSL) — Mobilos előadói jegyzetek (AC-21)

Önálló, telefonon könnyen olvasható tartalékjegyzet a [`00-project/03-presentation-1-revised.md`](../00-project/03-presentation-1-revised.md) 8 diájához (100%-ban összehangolva a PowerMD `<!-- @note -->` blokkokkal).

---

### Dia 1 · Cím
- **FŐ MONDAT:** Átdolgozott P1: téma és CIC-IDS2017 jóváhagyva, kizárólag önfelügyelt (SSL) modellek.
- **MONDD EL:** Ez a 2026-10-21-én bemutatott P1 módszertanilag frissített verziója (az eredeti megőrizve). A különbség: kivezettük az Isolation Forestet, tiszta SSL-összehasonlításra álltunk át.
- **FOGALMAK:** *SSL (Self-Supervised Learning)* = címke nélküli adatból önmaga generál tanulófeladatot. *Score* = gyanúszám (nagyobb = gyanúsabb).
- **FIGYELJ:** Ne ígérj blokkolást vagy éles SOC-ot.
- **ÁTVEZETÉS:** „Nézzük meg röviden, milyen gyakorlati problémát oldunk meg ezzel a megközelítéssel.”

---

### Dia 2 · Probléma és cél
- **FŐ MONDAT:** A kérdés a normál szerkezettől való eltérés — támadáscímke nélkül tanulunk.
- **MONDD EL:** Címke csak a végső méréshez kell (`test`), nem a tanítás célváltozója. Anomália ≠ biztos támadás.
- **FOGALMAK:** *Flow* = egy kétirányú hálózati kapcsolat statisztikai jellemzői. *Anomália* = eltérés a megszokott normáltól.
- **FIGYELJ:** Ne ígérj 100%-os zero-day védelmet.
- **ÁTVEZETÉS:** „Ki használja majd ezt a kimenetet, és milyen szerepkörökben?”
- **VÁRHATÓ KÉRDÉS:** *Ha nincs támadáscímke a tanításkor, honnan tudjuk, hogy jó-e a modell?* — A támadáscímkék kizárólag a szeparált `test` és LOAFO kiértékelésben jelennek meg.

---

### Dia 3 · Célfelhasználók
- **FŐ MONDAT:** Elemző listát vizsgál · te két SSL-modellt vetsz össze · témavezető a protokollt ellenőrzi.
- **MONDD EL:** Egyfelhasználós helyi MVP készül a 2. félévben (`Streamlit`). Nincs többfelhasználós portál vagy céges adat.
- **FOGALMAK:** *Streamlit* = tervezett MVP felület; CLI+export csak tartalék.
- **FIGYELJ:** Szereplők tisztán elkülönülnek (`UC-01`–`UC-06`).
- **ÁTVEZETÉS:** „Ezekből a szerepkörökből következik a szigorúan rögzített hatókörünk is.”
- **VÁRHATÓ KÉRDÉS:** *Kell-e jogosultságkezelés (RBAC) vagy bejelentkezés?* — Nem, a 2. féléves prototípus helyi, egyfelhasználós elemzői és kutatói MVP.

---

### Dia 4 · Jóváhagyott hatókör
- **FŐ MONDAT:** Benne: CIC-IDS2017 + 2 tiszta SSL modell + metrika + UI. Kívül: támadás és automatikus blokkolás.
- **MONDD EL:** Hangosan mondd ki a „kívül” oszlopot! Ez kötelező biztonsági határ a briefben is.
- **FOGALMAK:** *Kizárólagos SSL* = nincs Isolation Forest, OCSVM vagy PCA aktív modellként.
- **FIGYELJ:** Semmilyen tűzfalszabály-írás nem készül.
- **ÁTVEZETÉS:** „Mi alapján mérjük majd, hogy ez a hatókör sikeresen teljesült?”
- **VÁRHATÓ KÉRDÉS:** *Miért tiltott az automatikus blokkolás?* — A projektbrief kifejezetten passzív elemzői detekciót enged; aktív tűzfal-beavatkozás és forgalomgenerálás hatókörön kívüli (`ADR-001`).

---

### Dia 5 · Mérhető sikerkritériumok
- **FŐ MONDAT:** Öt objektív sikerfeltétel — a számokat kizárólag a 2. félév mérései adják.
- **MONDD EL:** Tervezett ≠ mért! A CIC-IDS2017 erősen kiegyensúlyozatlan, ezért PR-AUC és TPR@1%FPR a mérvadó, nem az accuracy.
- **FOGALMAK:** *PR-AUC* = Precision–Recall görbe alatti terület. *LOAFO* = Leave-One-Attack-Family-Out (egy támadáscsalád teljesen kimarad a hangolásból).
- **FIGYELJ:** Soha ne mondj kitalált százalékot!
- **ÁTVEZETÉS:** „Nézzük meg, melyik két kizárólagos önfelügyelt modellt hasonlítjuk össze ezen a protokollon.”
- **VÁRHATÓ KÉRDÉS:** *Miért nem accuracy-t használtok?* — Ritka támadáscsaládoknál (<1%) a mindent normálnak jelző dummy modell is ~99% accuracy-t kap, miközben egyetlen támadást sem talál meg.

---

### Dia 6 · Két kizárólagos SSL-irány
- **FŐ MONDAT:** Két független SSL-paradigma: rekonstrukciós Masked DAE és kontrasztív NeuTraL AD.
- **MONDD EL:** Az eredeti P1 óta ez a fő módszertani előrelépés: mindkét modell tiszta önfelügyelt neurális háló PyTorch-ban, nincs előre kikiáltott győztes.
- **FOGALMAK:** *Pretext task* = önfelügyelt segédfeladat (maszk-visszaépítés vs transzformáció-megkülönböztetés). *DCL* = Deterministic Contrastive Loss.
- **FIGYELJ:** Részletek a Presentation 2-n!
- **ÁTVEZETÉS:** „Hogyan jut el a nyers CIC-IDS2017 flow-adat eddig a két modellig és az elemzői listáig?”
- **VÁRHATÓ KÉRDÉS:** *Miért vezettétek ki az Isolation Forestet?* — Nem önfelügyelt reprezentációtanuló módszer; két eltérő SSL-paradigma közös PyTorch protokollon való összevetése módszertanilag tisztább (`ADR-003`).

---

### Dia 7 · Fő felhasználói út és adat
- **FŐ MONDAT:** CIC-IDS2017 jóváhagyva; szigorú szivárgásmentes pipeline `val_normal` küszöbbel.
- **MONDD EL:** Mutasd a Mermaid nyilakat: betöltés → tisztítás → normal-only tanítás → validációs küszöb → lista/összehasonlítás.
- **FOGALMAK:** *Leakage* = teszt- vagy azonosító-információ beszivárgása a tanulásba. *`val_normal`* = külön normál halmaz a küszöb kalibrálására.
- **FIGYELJ:** Nincs automatikus blokkolás a folyamat végén.
- **ÁTVEZETÉS:** „Végül foglaljuk össze, hol tart a projekt most és mi a következő mérföldkő.”
- **VÁRHATÓ KÉRDÉS:** *Hogyan választjátok a küszöböt?* — Kizárólag a `val_normal` pontszámeloszlás előre rögzített FPR-kvantiliséből (alapértelmezett 1% FPR), a `test` halmaz érintése nélkül (`ADR-004`).

---

### Dia 8 · Állapot és következő lépések
- **FŐ MONDAT:** P1 leadva, SSL újratervezés lezárva, következő állomás a P2 (12.02.) és a 2. féléves prototípus.
- **MONDD EL:** A feladatkövetés GitHub Projects-ben történik. Minden módszertani döntés ADR-ben dokumentált.
- **FOGALMAK:** *ADR* = Architecture Decision Record (döntési napló).
- **FIGYELJ:** Ne találj ki nem létező GitHub Projects URL-t.
- **ÁTVEZETÉS:** „Köszönöm a figyelmet — a részletes SSL-architektúrát és protokoll-indoklást a Presentation 2 mutatja be; várom a kérdéseket!”
- **VÁRHATÓ KÉRDÉS:** *Miért maradt meg az eredeti `03-presentation-1.md` is?* — Történeti integritás miatt: a 2026-10-21-én leadott verziót nem írjuk felül, a módszertani frissítés a `03-presentation-1-revised.md`-ben és az ADR-ekben követhető.
