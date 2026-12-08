# Presentation 2 — 16 fejezetes technikai tananyag

 > P2 a HOGYAN / MIÉRT / HOGYAN ELLENŐRZÖM szint. A diák érthetőek maradnak; a mélység itt van.

> **CIC keretezés a prezentációban:** a CIC-IDS2017-et saját primer benchmark választásként mutatom. A történeti ADR/decision-log rekordok változatlanok.

> Diák: [`../00-project/04-presentation-2.md`](../00-project/04-presentation-2.md) · Script: [`complete-presentation-2-script.md`](complete-presentation-2-script.md) · Matek: [`mathematical-foundations.md`](mathematical-foundations.md)

---

## 01. fejezet — Címdia

### 1. SZINT — Kezdő magyarázat

Ez a Presentation 2 a technikai megvalósítás tervét mutatja be.

### 2. SZINT — Hétköznapi hasonlat

Olyan, mintha a funkcionális ötlet után lerajzolnám a konkrét építési tervet.

### 3. SZINT — Kapcsolat a projektemhez

A projektem: 2026-ST-02. Az 1. prezentáció 2026-10-21-én került leadásra. Ma azt mutatom meg, hogyan készítem el a rendszert.

### 4. SZINT — Szakmai magyarázat

P2 ≠ P1: P1 a mit szeretnék; P2 a hogyan, miért ezt, hogyan ellenőrzöm.

### 5. SZINT — Matek (ha releváns)

Nincs képlet.

### 6. SZINT — Vizsgáztatói kérdések

- **K:** Miről szól ez az előadás?  
  **V:** A technikai megvalósítás tervéről.
- **K:** Kész már a CIC-mérés?  
  **V:** Nem, az a 2. félév feladata.

### 7. SZINT — Önellenőrzés

- [ ] Elmondom egyes szám első személyben a bemutatkozást?
- [ ] Nem állítom, hogy a rendszer kész?

---

## 02. fejezet — Változások az első előadás óta

### 1. SZINT — Kezdő magyarázat

A témavezetői döntések: elfogadott téma, kizárólagos SSL, Isolation Forest eltávolítása. A CIC-IDS2017-et én választottam.

### 2. SZINT — Hétköznapi hasonlat

Olyan, mintha a keretszabályokat rögzítenék, a konkrét eszköztárat pedig én állítanám össze.

### 3. SZINT — Kapcsolat a projektemhez

Saját döntéseim: CIC-IDS2017 primer benchmark, Masked DAE + NeuTraL AD, technikai terv. A prezentációban nem állítom, hogy a témavezető külön jóváhagyta a CIC-t.

### 4. SZINT — Szakmai magyarázat

Történeti ADR/decision-log rekordok változatlanok; a prezentációs keretezés követi a tulajdonosi pontosítást.

### 5. SZINT — Matek (ha releváns)

Nincs képlet.

### 6. SZINT — Vizsgáztatói kérdések

- **K:** Mi a három témavezetői döntés?  
  **V:** Téma, kizárólagos SSL, IF eltávolítása.
- **K:** Ki választotta a CIC-IDS2017-et?  
  **V:** Én, primer benchmarknak.

### 7. SZINT — Önellenőrzés

- [ ] Elválasztom a témavezetői és saját döntéseket?
- [ ] Nem mondom a dián, hogy a CIC témavezetőileg jóváhagyott?

---

## 03. fejezet — Aktualizált specifikáció

### 1. SZINT — Kezdő magyarázat

Bemenet: CSV/Parquet. Feldolgozás: tisztítás + két modell. Kimenet: pontszám, lista, metrikák, export.

### 2. SZINT — Hétköznapi hasonlat

Olyan, mint egy mérőlabor: minta be, vizsgálat, jegyzőkönyv ki.

### 3. SZINT — Kapcsolat a projektemhez

Passzív hatókör. Nem ismétlem a P1 felhasználó/scope vitáját.

### 4. SZINT — Szakmai magyarázat

FR/NFR a specifikációban; itt a technikai I/O a lényeg.

### 5. SZINT — Matek (ha releváns)

Nincs képlet.

### 6. SZINT — Vizsgáztatói kérdések

- **K:** Mi a kimenet?  
  **V:** Pontszám, megjelölt események, metrikák, export.
- **K:** Blokkol a rendszer?  
  **V:** Nem.

### 7. SZINT — Önellenőrzés

- [ ] Elmondom a bemenet–feldolgozás–kimenet hármast?
- [ ] Nem ígérek IPS-t?

---

## 04. fejezet — Technikai adatfeldolgozási folyamat

### 1. SZINT — Kezdő magyarázat

Nyers adatok → oszlopellenőrzés → tisztítás → felosztás → skálázás → modellbemenet.

### 2. SZINT — Hétköznapi hasonlat

Olyan, mint egy ellenőrzőpontos futószalag.

### 3. SZINT — Kapcsolat a projektemhez

Kizárom a címkét és az azonosítókat a modellbemenetből. A skálázó fit csak train_normal-on fut.

### 4. SZINT — Szakmai magyarázat

Leakage-ellenálló előfeldolgozás: hiányzó/érvénytelen érték, duplikátum, numerikus jellemzők.

### 5. SZINT — Matek (ha releváns)

RobustScaler medián/IQR; paraméterek csak normál tanítóadatból.

### 6. SZINT — Vizsgáztatói kérdések

- **K:** Miért kell oszlopellenőrzés?  
  **V:** Hogy a várt jellemzők és típusok meglegyenek.
- **K:** Hol illeszted a skálázót?  
  **V:** Csak a normál tanítóhalmazon.

### 7. SZINT — Önellenőrzés

- [ ] Felsorolom a hat lépést?
- [ ] Indokolom a leakage elleni lépéseket?

---

## 05. fejezet — Önfelügyelt tanulás

### 1. SZINT — Kezdő magyarázat

A tanulójel az adatból keletkezik. Hálózati példa: flow jellemzők összefüggése.

### 2. SZINT — Hétköznapi hasonlat

Nem a hiányzó szavas hasonlat ismétlése, hanem forgalmi jellemzők.

### 3. SZINT — Kapcsolat a projektemhez

A címke a normal minták kiválasztásához és a teszt kiértékeléséhez kell; nem SSL célváltozó.

### 4. SZINT — Szakmai magyarázat

Felügyelt vs klasszikus unsupervised vs SSL megkülönböztetése.

### 5. SZINT — Matek (ha releváns)

Nincs képlet a dián.

### 6. SZINT — Vizsgáztatói kérdések

- **K:** Használsz címkét?  
  **V:** Felosztáshoz és kiértékeléshez igen; SSL célként nem.
- **K:** Miért SSL?  
  **V:** Mert a tanítási cél a forgalomból jön.

### 7. SZINT — Önellenőrzés

- [ ] Nem állítom, hogy sehol nincs címke?
- [ ] Tudok egy flow-példát mondani?

---

## 06. fejezet — Masked Denoising Autoencoder

### 1. SZINT — Kezdő magyarázat

Eredeti → maszk/zaj → enkóder → belső reprezentáció → dekóder → helyreállítás.

### 2. SZINT — Hétköznapi hasonlat

Illusztratív: [12,80,34] → [12,0,34] → [13,78,33].

### 3. SZINT — Kapcsolat a projektemhez

Tanítás: rontott bemenet, tiszta cél. Következtetés: tiszta bemenet, rekonstrukciós hiba = pontszám. Teljes vektor visszaállítása.

### 4. SZINT — Szakmai magyarázat

MSE a notesban/matek guide-ban. Nem csak maszkolt cellák célja.

### 5. SZINT — Matek (ha releváns)

MSE példa: ha eltérések kicsik, alacsony pontszám; ha nagyok, magas.

### 6. SZINT — Vizsgáztatói kérdések

- **K:** Mi a különbség tanítás és következtetés között?  
  **V:** Tanításkor rontok, következtetéskor tiszta bemenetet adok.
- **K:** Mit mér a pontszám?  
  **V:** Helyreállítási hibát.

### 7. SZINT — Önellenőrzés

- [ ] Elmondom az enkóder–dekóder láncot?
- [ ] Jelölöm, hogy a példa illusztratív?

---

## 07. fejezet — NeuTraL AD

### 1. SZINT — Kezdő magyarázat

Eredeti → tanult átalakítások → közös enkóder → reprezentációk → hasonlóság → pontszám.

### 2. SZINT — Hétköznapi hasonlat

Illusztratív 2D nézetvektorok a dián.

### 3. SZINT — Kapcsolat a projektemhez

Nem felügyelt osztályozó, nem autoencoder. DCL csak rövidítésként.

### 4. SZINT — Szakmai magyarázat

Koszinusz-hasonlóság hétköznapi nyelven: irányok egyezése.

### 5. SZINT — Matek (ha releváns)

Teljes DCL képlet a matek guide-ban.

### 6. SZINT — Vizsgáztatói kérdések

- **K:** Ez osztályozó?  
  **V:** Nem.
- **K:** Mi a DCL?  
  **V:** Determinisztikus kontrasztív veszteség.

### 7. SZINT — Önellenőrzés

- [ ] Elválasztom a NeuTraL AD-t a DAE-tól?
- [ ] Nem írom fel a teljes DCL-t?

---

## 08. fejezet — Modellválasztás

### 1. SZINT — Kezdő magyarázat

Összehasonlító tábla: cél, pontszám, magyarázhatóság, költség, korlát.

### 2. SZINT — Hétköznapi hasonlat

Két út, azonos pálya.

### 3. SZINT — Kapcsolat a projektemhez

Nincs előre győztes; várható tulajdonság ≠ mért eredmény.

### 4. SZINT — Szakmai magyarázat

Alternatívák röviden a research-review alapján.

### 5. SZINT — Matek (ha releváns)

Nincs képlet.

### 6. SZINT — Vizsgáztatói kérdések

- **K:** Miért két modell?  
  **V:** Két eltérő SSL-elv összehasonlításához.
- **K:** Van győztes?  
  **V:** Nincs előre.

### 7. SZINT — Önellenőrzés

- [ ] Táblázattal indokolok?
- [ ] Nem hirdetek győztest?

---

## 09. fejezet — CIC-IDS2017 és konkrét adatok

### 1. SZINT — Kezdő magyarázat

Illusztratív flow-tábla + RobustScaler csak train_normal-on.

### 2. SZINT — Hétköznapi hasonlat

Egy sor = kapcsolat-összefoglaló.

### 3. SZINT — Kapcsolat a projektemhez

Én választottam primer benchmarknak. Javított kiadás szakmai javaslat.

### 4. SZINT — Szakmai magyarázat

Címke felosztáshoz/értékeléshez; azonosítók kizárva.

### 5. SZINT — Matek (ha releváns)

Skálázási intuíció: különböző mértékegységek összevethetővé tétele.

### 6. SZINT — Vizsgáztatói kérdések

- **K:** Mi megy a modellbe?  
  **V:** Numerikus jellemzők.
- **K:** Hol tanul a scaler?  
  **V:** Csak train_normal-on.

### 7. SZINT — Önellenőrzés

- [ ] Nem állítom a CIC témavezetői jóváhagyását a prezentációban?
- [ ] Jelölöm az illusztratív sorokat?

---

## 10. fejezet — Anomáliapontszám és küszöb

### 1. SZINT — Kezdő magyarázat

Illusztratív A/B/C és 0.50 küszöb; C megjelölve.

### 2. SZINT — Hétköznapi hasonlat

Külön skála → külön küszöb modelleként.

### 3. SZINT — Kapcsolat a projektemhez

Cél-FPR validáción, mért FPR teszten. Nem valószínűség.

### 4. SZINT — Szakmai magyarázat

DAE rekonstrukciós vs NeuTraL kontrasztív pontszám.

### 5. SZINT — Matek (ha releváns)

Kvantilis-küszöb részlete a matek guide-ban.

### 6. SZINT — Vizsgáztatói kérdések

- **K:** Miért külön küszöb?  
  **V:** Mert a pontszámok skálája különbözik.
- **K:** A pontszám valószínűség?  
  **V:** Nem.

### 7. SZINT — Önellenőrzés

- [ ] Elmondom melyik esemény kerül megjelölésre?
- [ ] Elválasztom a cél- és mért FPR-t?

---

## 11. fejezet — Tudományos kiértékelés

### 1. SZINT — Kezdő magyarázat

Tanítás / küszöbkalibrálás / független teszt.

### 2. SZINT — Hétköznapi hasonlat

Példa: 100 támadásból 80 találat → 80% recall.

### 3. SZINT — Kapcsolat a projektemhez

AP, TPR, FPR, AUROC; accuracy kevés. AP ≠ trapéz PR-AUC.

### 4. SZINT — Szakmai magyarázat

Tervezett időalapú felosztás, ha dokumentált.

### 5. SZINT — Matek (ha releváns)

Numerikus példák a matek guide-ban.

### 6. SZINT — Vizsgáztatói kérdések

- **K:** Miért kell külön teszt?  
  **V:** Hogy a hangolás ne lássa a vizsgát.
- **K:** Mi a recall példa?  
  **V:** 80/100 = 80%.

### 7. SZINT — Önellenőrzés

- [ ] Felsorolom a metrikákat magyarul?
- [ ] Nem kezelem a tesztet hangolásra?

---

## 12. fejezet — Moduláris rendszerarchitektúra

### 1. SZINT — Kezdő magyarázat

CSV/Parquet → validáció → preprocessing → két PyTorch modell → kiértékelés → Streamlit → export.

### 2. SZINT — Hétköznapi hasonlat

TERVEZETT modulok, mentett artefaktok.

### 3. SZINT — Kapcsolat a projektemhez

Tanítás és következtetés felelőssége szétválasztva. Nem a 4. dia munkafolyamat ismétlése.

### 4. SZINT — Szakmai magyarázat

Mentés: preprocessing config, model weights, thresholds.

### 5. SZINT — Matek (ha releváns)

Nincs képlet.

### 6. SZINT — Vizsgáztatói kérdések

- **K:** Mit mentesz el?  
  **V:** Konfigot, modellparamétereket, küszöböket.
- **K:** Kész a UI?  
  **V:** Nem, tervezett.

### 7. SZINT — Önellenőrzés

- [ ] Elmondom a modulokat?
- [ ] Nem ismétlem a 4. dia lépéseit?

---

## 13. fejezet — Technológiák

### 1. SZINT — Kezdő magyarázat

Minden eszközre: cél + miért alkalmas.

### 2. SZINT — Hétköznapi hasonlat

scikit-learn csak skálázás/metrika, nem klasszikus detektor.

### 3. SZINT — Kapcsolat a projektemhez

Egységes Python/PyTorch stack.

### 4. SZINT — Szakmai magyarázat

Streamlit, pytest, GitHub a felülethez és minőséghez.

### 5. SZINT — Matek (ha releváns)

Nincs képlet.

### 6. SZINT — Vizsgáztatói kérdések

- **K:** Miért PyTorch?  
  **V:** Mindkét SSL modellhez.
- **K:** Miért nem IF a sklearn-ben?  
  **V:** Mert klasszikus detektor, ki van zárva.

### 7. SZINT — Önellenőrzés

- [ ] Indokolok eszközönként?
- [ ] Nem mondom, hogy a Streamlit app kész?

---

## 14. fejezet — Tényleges felületi vázlat

### 1. SZINT — Kezdő magyarázat

Oldalsáv + fő nézet: adat, tábla, illusztratív metrikák.

### 2. SZINT — Hétköznapi hasonlat

Ez képernyővázlat, nem flowchart.

### 3. SZINT — Kapcsolat a projektemhez

TERVEZETT FELHASZNÁLÓI FELÜLET; minden szám illusztratív.

### 4. SZINT — Szakmai magyarázat

Nem azt jelenti, hogy a Streamlit app létezik.

### 5. SZINT — Matek (ha releváns)

Nincs képlet.

### 6. SZINT — Vizsgáztatói kérdések

- **K:** Ez kész alkalmazás?  
  **V:** Nem, tervezett vázlat.
- **K:** Mit látok a fő nézeten?  
  **V:** Pontszámtáblát és összefoglaló metrikákat.

### 7. SZINT — Önellenőrzés

- [ ] Kimondom, hogy tervezett?
- [ ] Nem mutatok kész screenshotnak?

---

## 15. fejezet — Második féléves terv

### 1. SZINT — Kezdő magyarázat

M1–M6 függőségekkel és elvárt deliverable-ekkel.

### 2. SZINT — Hétköznapi hasonlat

Nincs kitalált dátum.

### 3. SZINT — Kapcsolat a projektemhez

M2←M1 … M6←M5.

### 4. SZINT — Szakmai magyarázat

Részletek a roadmapben.

### 5. SZINT — Matek (ha releváns)

Nincs képlet.

### 6. SZINT — Vizsgáztatói kérdések

- **K:** Mi az M1?  
  **V:** Adatbeszerzés és audit.
- **K:** Van pontos határidő?  
  **V:** Nem találok ki most.

### 7. SZINT — Önellenőrzés

- [ ] Elmondom a függéseket?
- [ ] Nem ígérek kitalált dátumot?

---

## 16. fejezet — Kockázatok és összefoglalás

### 1. SZINT — Kezdő magyarázat

Kockázat→válasz párok + állapot: kész terv, POC igazolt, CIC/UI hátra.

### 2. SZINT — Hétköznapi hasonlat

Első személyű zárás.

### 3. SZINT — Kapcsolat a projektemhez

Források: docs/references.md.

### 4. SZINT — Szakmai magyarázat

Megkülönböztetem a kész / POC / 2. félév kategóriákat.

### 5. SZINT — Matek (ha releváns)

Nincs új képlet.

### 6. SZINT — Vizsgáztatói kérdések

- **K:** Mi készült el?  
  **V:** Spec és technikai terv.
- **K:** Mi igazolt?  
  **V:** Szintetikus POC.

### 7. SZINT — Önellenőrzés

- [ ] Természetesen zárok?
- [ ] Nem állítom, hogy a CIC-kísérlet kész?
