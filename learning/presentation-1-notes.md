# Presentation 1 (Revised SSL) — Önálló telefonos előadói jegyzetek

**Forrás:** [`00-project/03-presentation-1-revised.md`](../00-project/03-presentation-1-revised.md)  
**Használat:** Akkor nyisd meg a telefonodon, ha a PowerMD telefonos távirányító (`Start remote → QR → Approve`) helyett önálló szöveges jegyzetet használsz. Minden diánál pontosan megegyezik a beágyazott `<!-- @note -->` blokkal.

---

## 1. dia — Cím (`Cím`)
- **FŐ MONDAT:** Átdolgozott P1: téma és CIC-IDS2017 jóváhagyva, kizárólag önfelügyelt (SSL) modellek.
- **MONDD EL:** Ez a 2026-10-21-én bemutatott P1 módszertanilag frissített funkcionális változata (az eredeti `03-presentation-1.md` változatlanul megőrizve). A fő változás: kivezettük az Isolation Forestet, és tiszta SSL-összehasonlításra álltunk át.
- **FOGALMAK:** *SSL (Self-Supervised Learning)* = címke nélküli adatból önmaga generál tanulófeladatot. *Score* = gyanúszám (nagyobb = gyanúsabb).
- **FIGYELJ:** Ne ígérj blokkolást vagy éles SOC-ot, és ne tarts mélytanulási matek-előadást ezen a funkcionális decken.
- **ÁTVEZETÉS:** „Nézzük meg röviden, milyen gyakorlati problémát oldunk meg ezzel a megközelítéssel.”
- **VÁRHATÓ KÉRDÉS:** *Miért van két P1 fájl a repóban?* — Az eredeti 2026-10-21-i beadás történeti megőrzése miatt (`03-presentation-1.md`), míg ez a változat a jóváhagyott SSL-irányt tükrözi.

## 2. dia — Probléma és cél (`Probléma`)
- **FŐ MONDAT:** A kérdés a normál szerkezettől való eltérés — támadáscímke nélkül tanulunk.
- **MONDD EL:** Címke csak a végső méréshez kell (`test`), nem a tanítás célváltozója. Anomália ≠ biztos támadás.
- **FOGALMAK:** *Flow* = egy kétirányú hálózati kapcsolat statisztikai jellemzői. *Anomália* = eltérés a megszokott normáltól.
- **FIGYELJ:** Ne ígérj 100%-os zero-day védelmet.
- **ÁTVEZETÉS:** „Ki használja majd ezt a kimenetet, és milyen szerepkörökben?”
- **VÁRHATÓ KÉRDÉS:** *Ha nincs támadáscímke a tanításkor, honnan tudjuk, hogy jó-e a modell?* — A támadáscímkék kizárólag a szeparált `test` és LOAFO kiértékelésben jelennek meg.

## 3. dia — Célfelhasználók (`Célfelhasználók`)
- **FŐ MONDAT:** Elemző listát vizsgál · te két SSL-modellt vetsz össze · témavezető a protokollt ellenőrzi.
- **MONDD EL:** Egyfelhasználós helyi MVP készül a 2. félévben (`Streamlit`). Nincs többfelhasználós portál vagy céges adat.
- **FOGALMAK:** *Streamlit* = tervezett MVP felület; CLI+export csak tartalék.
- **FIGYELJ:** Szereplők tisztán elkülönülnek (`UC-01`–`UC-06`).
- **ÁTVEZETÉS:** „Ezekből a szerepkörökből következik a szigorúan rögzített hatókörünk is.”
- **VÁRHATÓ KÉRDÉS:** *Kell-e jogosultságkezelés (RBAC) vagy bejelentkezés?* — Nem, a 2. féléves prototípus helyi, egyfelhasználós elemzői és kutatói MVP.

## 4. dia — Jóváhagyott hatókör (`Hatókör`)
- **FŐ MONDAT:** Benne: CIC-IDS2017 + 2 tiszta SSL modell + metrika + UI. Kívül: támadás és automatikus blokkolás.
- **MONDD EL:** Hangosan mondd ki a „kívül” oszlopot! Ez kötelező biztonsági határ a briefben is.
- **FOGALMAK:** *Kizárólagos SSL* = nincs Isolation Forest, OCSVM vagy PCA aktív modellként. *$\gamma$* = validációs döntési küszöb.
- **FIGYELJ:** Semmilyen tűzfalszabály-írás nem készül.
- **ÁTVEZETÉS:** „Mi alapján mérjük majd, hogy ez a hatókör sikeresen teljesült?”
- **VÁRHATÓ KÉRDÉS:** *Miért tiltott az automatikus blokkolás?* — A projektbrief kifejezetten passzív elemzői detekciót enged; aktív tűzfal-beavatkozás és forgalomgenerálás hatókörön kívüli (`ADR-001`).

## 5. dia — Mérhető sikerkritériumok (`Sikerkritériumok`)
- **FŐ MONDAT:** Öt objektív sikerfeltétel — a valós CIC-számokat kizárólag a 2. félév mérései adják.
- **MONDD EL:** Tervezett ≠ mért! A CIC-IDS2017 erősen kiegyensúlyozatlan, ezért Average Precision (AP) és TPR@1%FPR a mérvadó, nem az accuracy.
- **FOGALMAK:** *Average Precision (AP)* = Precision–Recall teljesítmény szabványos összefoglalója. *LOAFO* = Leave-One-Attack-Family-Out (egy támadáscsalád teljesen kimarad a hangolásból).
- **FIGYELJ:** Soha ne mondj kitalált százalékot!
- **ÁTVEZETÉS:** „Nézzük meg funkcionális szinten, melyik két kizárólagos önfelügyelt irányt hasonlítjuk össze.”
- **VÁRHATÓ KÉRDÉS:** *Miért nem accuracy-t használtok?* — Ritka támadáscsaládoknál (<1%) a mindent normálnak jelző dummy modell is ~99% accuracy-t kap, miközben egyetlen támadást sem talál meg.

## 6. dia — Két kizárólagos SSL-irány (`Két SSL módszer`)
- **FŐ MONDAT:** Két független SSL-paradigma: rekonstrukciós Masked DAE és kontrasztív NeuTraL AD — győztes csak mérés után.
- **MONDD EL:** Funkcionális szinten tartsd röviden: mindkét modell tiszta önfelügyelt neurális háló PyTorch-ban, nincs előre kikiáltott győztes. A matematikai részletek a Presentation 2 témái.
- **FOGALMAK:** *Pretext task* = önfelügyelt segédfeladat (maszk-visszaépítés vs transzformáció-megkülönböztetés). *DCL* = Deterministic Contrastive Loss.
- **FIGYELJ:** Ne keveredj mély matematikai levezetésbe P1-en — az a P2-n következik!
- **ÁTVEZETÉS:** „Hogyan jut el a nyers CIC-IDS2017 flow-adat eddig a két modellig és az elemzői listáig?”
- **VÁRHATÓ KÉRDÉS:** *Miért vezettétek ki az Isolation Forestet?* — Nem önfelügyelt reprezentációtanuló módszer; két eltérő SSL-paradigma közös PyTorch protokollon való összevetése módszertanilag tisztább (`ADR-003`).

## 7. dia — Fő felhasználói út és adat (`Felhasználói út`)
- **FŐ MONDAT:** CIC-IDS2017 jóváhagyva (Engelen-kiadás ajánlott); szigorú szivárgásmentes pipeline `val_normal` $\gamma$ küszöbbel.
- **MONDD EL:** Mutasd a Mermaid nyilakat: betöltés → tisztítás → normal-only tanítás → validációs küszöb → lista/összehasonlítás.
- **FOGALMAK:** *Leakage* = teszt- vagy azonosító-információ beszivárgása a tanulásba. *`val_normal`* = külön normál halmaz a $\gamma$ küszöb kalibrálására.
- **FIGYELJ:** Pontosan fogalmazz: a CIC-IDS2017 jóváhagyott, az Engelen-féle javított kiadás szakmailag ajánlott.
- **ÁTVEZETÉS:** „Végül foglaljuk össze, hol tart a projekt most és mi a következő mérföldkő.”
- **VÁRHATÓ KÉRDÉS:** *Hogyan választjátok a küszöböt?* — Kizárólag a `val_normal` pontszámeloszlás előre rögzített FPR-kvantiliséből ($\gamma = Q_{1-\alpha}$, alapértelmezett 1% validációs cél-FPR), a `test` halmaz érintése nélkül (`ADR-004`).

## 8. dia — Állapot és következő lépések (`Roadmap`)
- **FŐ MONDAT:** P1 leadva, SSL újratervezés lezárva, következő állomás a P2 (12.02.) és a 2. féléves prototípus.
- **MONDD EL:** Minden módszertani döntés ADR-ben dokumentált. A 2. féléves munkacsomagok GitHub Projects-re előkészítve állnak; az élő tábla létrehozása és a Trello kiváltásának egyeztetése manuális lépés.
- **FOGALMAK:** *ADR* = Architecture Decision Record (döntési napló).
- **FIGYELJ:** Ne találj ki nem létező GitHub Projects URL-t, és ne állítsd, hogy a Trello kiváltása már hivatalosan megerősített.
- **ÁTVEZETÉS:** „Köszönöm a figyelmet — a részletes SSL-architektúrát és protokoll-indoklást a Presentation 2 mutatja be; várom a kérdéseket!”
- **VÁRHATÓ KÉRDÉS:** *Miért maradt meg az eredeti `03-presentation-1.md` is?* — Történeti integritás miatt: a 2026-10-21-én leadott verziót nem írjuk felül, a módszertani frissítés a `03-presentation-1-revised.md`-ben és az ADR-ekben követhető.
