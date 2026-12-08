# Presentation 2 — 16 fejezetes tananyag (nulláról)

> **Cél:** A 16 diát úgy megérteni, hogy előzetes ML-tudás nélkül is el tudd magyarázni.  
> **Szintek minden fejezetben:** 1 kezdő · 2 hasonlat · 3 projektkapcsolat · 4 szakmai · 5 matek · 6 vizsgáztatói kérdések · 7 önellenőrzés.  
> **Diák:** [`../00-project/04-presentation-2.md`](../00-project/04-presentation-2.md) · **Teljes szöveg:** [`complete-presentation-2-script.md`](complete-presentation-2-script.md) · **Matek:** [`mathematical-foundations.md`](mathematical-foundations.md)

## Alapok a modellek előtt

Mielőtt autoencoderre vagy kontrasztív tanulásra térnél, értsd ezeket:

| Fogalom | Egyszerű jelentés |
| --- | --- |
| **Adat** | Számok és jellemzők táblázata (nálunk: hálózati flow sorok). |
| **Modell** | Szabályrendszer, amely bemenetből kimenetet számol. |
| **Tanulás** | A modell paramétereinek igazítása példák alapján. |
| **Neurális háló** | Egymásra épülő számolórétegek. |
| **Paraméter** | A háló állítható számai. |
| **Előrejelzés** | A modell által adott kimenet. |
| **Hiba** | Mennyire tér el a kimenet a kívánttól. |
| **Tanítás** | A hiba csökkentése sok példán. |
| **Anomália** | A megszokottól eltérő esemény. |

---

## 01. fejezet — Címdia

### 1. SZINT — Kezdő magyarázat

Ez a prezentáció a 2026-ST-02 projekt kezdeti technikai javaslatát mutatja be.

### 2. SZINT — Hétköznapi hasonlat

Olyan ez, mintha egy ház építése előtt lerajzolnánk a tervet: még nincs kész a ház, de tudjuk, mit akarunk építeni.

### 3. SZINT — Kapcsolat ehhez a projekthez

Horváth Ádám (DJLZI4) a hálózati anomáliák felismerését tervezi önfelügyelt gépi tanulással. A témavezető a brief szerint Tamás STORCZ. Az 1. prezentáció 2026-10-21-én került leadásra.

### 4. SZINT — Szakmai magyarázat

A Presentation 2 a kurzus szerinti kezdeti technikai javaslat: specifikáció, modellek, architektúra, értékelés és 2. féléves terv. Nem állítjuk, hogy a teljes CIC-IDS2017 kísérlet már lefutott.

### 5. SZINT — Matek (ha releváns)

Nincs képlet ezen a dián. A későbbi fejezetekben jelenik meg a pontszám, a küszöb és a metrikák matematikája.

### 6. SZINT — Vizsgáztatói kérdések

- **K:** Miről szól a projekt?  
  **V:** Hálózati anomáliák felismerése önfelügyelt gépi tanulással.
- **K:** Ez már kész rendszer?  
  **V:** Nem. Ez az 1. féléves technikai terv.

### 7. SZINT — Önellenőrzés

- [ ] El tudom mondani a címet, a nevemet és a projektkódot 2–3 mondatban?
- [ ] Tudom, hogy ez terv, nem kész mérés?

---

## 02. fejezet — Mi változott az első előadás óta?

### 1. SZINT — Kezdő magyarázat

Az első előadás óta a projekt iránya tisztább lett: jóváhagyott adathalmaz, kizárólagos önfelügyelt modellek.

### 2. SZINT — Hétköznapi hasonlat

Olyan, mintha egy receptből kivennénk egy nem illő hozzávalót, és rögzítenénk a végleges alapanyagokat.

### 3. SZINT — Kapcsolat ehhez a projekthez

Jóváhagyott: CIC-IDS2017 és passzív hatókör. Kivezetve: Isolation Forest. Saját javaslat: Masked DAE + NeuTraL AD, frissített specifikáció.

### 4. SZINT — Szakmai magyarázat

A döntéseket ADR-ekben és a decision-logban dokumentáljuk. A jóváhagyott döntést elválasztjuk a saját technikai javaslatainktól. Az Engelen-féle javított kiadás javasolt, külön jóváhagyása nem igazolt.

### 5. SZINT — Matek (ha releváns)

Nincs képlet. A döntési elv: Isolation Forest nem SSL, ezért nem része a kizárólagos SSL összehasonlításnak.

### 6. SZINT — Vizsgáztatói kérdések

- **K:** Mi a legfontosabb változás?  
  **V:** Isolation Forest kikerült, csak SSL maradt, CIC-IDS2017 jóváhagyva.
- **K:** Mi a saját javaslat?  
  **V:** A két SSL modell és a frissített technikai terv.

### 7. SZINT — Önellenőrzés

- [ ] Elválasztom a jóváhagyott döntést a saját javaslattól?
- [ ] Nem mondom, hogy az Isolation Forest rossz, csak hogy nem SSL?

---

## 03. fejezet — Mit fog tudni az alkalmazás?

### 1. SZINT — Kezdő magyarázat

Az alkalmazás adatot dolgoz fel, megtanulja a normál forgalmat, megjelöli a gyanús eseteket, és két modellt hasonlít össze.

### 2. SZINT — Hétköznapi hasonlat

Olyan, mint egy figyelő kamera, amely jelzi a furcsa mozgást, de nem zárja be az ajtót helyetted.

### 3. SZINT — Kapcsolat ehhez a projekthez

Funkcionálisan: flow-adat be → tisztítás → SSL modellek → pontszám és lista. Passzív hatókör: nincs automatikus blokkolás, nincs támadásvégrehajtás.

### 4. SZINT — Szakmai magyarázat

A specifikáció FR/NFR/UC követelményei ezt rögzítik. A rendszer elemzői döntéstámogató eszköz, nem IPS.

### 5. SZINT — Matek (ha releváns)

Nincs képlet. A kimenet anomáliapontszám és rangsorolt lista.

### 6. SZINT — Vizsgáztatói kérdések

- **K:** Blokkol a rendszer?  
  **V:** Nem, csak jelez.
- **K:** Mit hasonlít össze?  
  **V:** Két SSL modellt azonos szabályokkal.

### 7. SZINT — Önellenőrzés

- [ ] Tudom felsorolni, mit tud és mit nem?
- [ ] Nem ígérek SOC-integrációt?

---

## 04. fejezet — Hogyan használjuk majd?

### 1. SZINT — Kezdő magyarázat

Négy lépés: adatok betöltése, előkészítése, modellek futtatása, gyanús események áttekintése.

### 2. SZINT — Hétköznapi hasonlat

Olyan, mint egy laboratóriumi mérés: előkészíted a mintát, lefuttatod a vizsgálatot, majd megnézed az eredményt.

### 3. SZINT — Kapcsolat ehhez a projekthez

A funkcionális elvárás a mit: tanuljon csak normálból, adjon listát. A nem-funkcionális a hogyan: reprodukálhatóan, ellenőrizhetően, hallgatói gépen is.

### 4. SZINT — Szakmai magyarázat

Kulcs FR: normal-only train, külön validációs küszöb, top eltérő jellemzők. Kulcs NFR: seed, menthető artefaktok, erőforrás-korlát.

### 5. SZINT — Matek (ha releváns)

Nincs képlet a dián. A reprodukálhatóság rögzített seeddel és konfigurációval jár.

### 6. SZINT — Vizsgáztatói kérdések

- **K:** Mi a négy lépés?  
  **V:** Betöltés → előkészítés → futtatás → lista.
- **K:** Mi a különbség FR és NFR között?  
  **V:** FR = mit csinál; NFR = milyen minőségben.

### 7. SZINT — Önellenőrzés

- [ ] Elmondom a négy lépést szabadon?
- [ ] Nem sorolok fel minden FR-kódot feleslegesen?

---

## 05. fejezet — Mi az önfelügyelt tanulás?

### 1. SZINT — Kezdő magyarázat

Az önfelügyelt tanulásnál a modell a saját adatából készít tanulófeladatot.

### 2. SZINT — Hétköznapi hasonlat

Ha egy mondatból hiányzik egy szó, a szövegkörnyezetből kitalálhatod. A modell is hasonló feladatot kap az adatból.

### 3. SZINT — Kapcsolat ehhez a projekthez

Hálózati flow-nál a jellemzőkből tanul. Tanításkor nincs szükség támadáscímkére. A címkéket a későbbi ellenőrzéshez használjuk.

### 4. SZINT — Szakmai magyarázat

SSL (Self-Supervised Learning): a célváltozót az inputból generáljuk (pretext task). Ez nem azonos a felügyelt osztályozással, és nem is azt jelenti, hogy a projektben sehol sincs címke.

### 5. SZINT — Matek (ha releváns)

Nincs képlet. A lényeg: tanítási jel a bemenetből jön.

### 6. SZINT — Vizsgáztatói kérdések

- **K:** Mi az SSL magyarul?  
  **V:** Önfelügyelt tanulás.
- **K:** Használtok egyáltalán címkét?  
  **V:** Tanításkor nem; teszten igen, ellenőrzéshez.

### 7. SZINT — Önellenőrzés

- [ ] Tudok egy egyszerű példát mondani?
- [ ] Nem állítom, hogy sehol nincs címke?

---

## 06. fejezet — Első modell: Masked DAE

### 1. SZINT — Kezdő magyarázat

Az első modell hiányos adat helyreállításából tanul.

### 2. SZINT — Hétköznapi hasonlat

Olyan, mintha egy hiányzó számot kellene kitalálni egy sorban: 12, ?, 34 → a modell 78-at tippel.

### 3. SZINT — Kapcsolat ehhez a projekthez

Masked Denoising Autoencoder: tanításkor maszkolunk/zajlunk, csak normál forgalomból. Ellenőrzéskor tiszta bemeneten nézzük a helyreállítási eltérést.

### 4. SZINT — Szakmai magyarázat

Tanítás: korrupt bemenet → rekonstrukció. Inferencia: tiszta x → S_DAE(x) rekonstrukciós hiba. Nagyobb hiba → nagyobb gyanú. Top-k oszlopeltérés magyarázatot ad.

### 5. SZINT — Matek (ha releváns)

Egyszerű példa: eredeti 80, helyreállított 78. Az eltérés 2. Ha sok jellemzőn nagy az eltérés, nő a pontszám. A teljes négyzetes hiba képlete a mathematical-foundations.md-ben van.

### 6. SZINT — Vizsgáztatói kérdések

- **K:** Mit tanul a Masked DAE?  
  **V:** Hiányos normál adat helyreállítását.
- **K:** A nagy eltérés támadás?  
  **V:** Nem bizonyíték, csak gyanú.

### 7. SZINT — Önellenőrzés

- [ ] Elmondom a 12 / ? / 78 példát?
- [ ] Különválasztom a tanítást és az ellenőrzést?

---

## 07. fejezet — Második modell: NeuTraL AD

### 1. SZINT — Kezdő magyarázat

A második modell tanult módosításokat hasonlít össze.

### 2. SZINT — Hétköznapi hasonlat

Olyan, mintha ugyanarról a tárgyról több szögből készítenél képet, és azt néznéd, mennyire illeszkednek egymáshoz.

### 3. SZINT — Kapcsolat ehhez a projekthez

NeuTraL AD: Neural Transformation Learning for Anomaly Detection. Nem felügyelt osztályozó. A pontszám a tanult összehasonlításból jön.

### 4. SZINT — Szakmai magyarázat

K tanult transzformáció, DCL-alapú determinisztikus pontszám. A teljes DCL képlet csak a tananyagban van, a dián nem.

### 5. SZINT — Matek (ha releváns)

Nincs teljes DCL a dián. Intuíció: ha az új minta megsérti a tanult viszonyokat, nő a pontszám. A τ hőmérséklet a tanulás élességét állítja, nem a riasztási küszöb.

### 6. SZINT — Vizsgáztatói kérdések

- **K:** Felügyelt osztályozó a NeuTraL AD?  
  **V:** Nem.
- **K:** Hol van a DCL képlet?  
  **V:** A learning anyagban, nem a dián.

### 7. SZINT — Önellenőrzés

- [ ] Elmondom a négy lépéses folyamatot?
- [ ] Nem keverem a τ-t a küszöbbel?

---

## 08. fejezet — Miért két modell?

### 1. SZINT — Kezdő magyarázat

Két különböző tanulási elvet hasonlítunk össze ugyanazon az adaton és szabályokon.

### 2. SZINT — Hétköznapi hasonlat

Olyan, mintha két különböző edzésmódszert próbálnál ki ugyanazon a pályán, ugyanazzal a stopperezzel.

### 3. SZINT — Kapcsolat ehhez a projekthez

Masked DAE = helyreállítás. NeuTraL AD = összehasonlítás. Nincs előre győztes. A 2. féléves mérések döntenek.

### 4. SZINT — Szakmai magyarázat

A projektbrief legalább két megközelítés összevetését várja. Klasszikus baseline-ok kizárva. Egy szintetikus POC nem dönti el a rangsort.

### 5. SZINT — Matek (ha releváns)

Nincs képlet. A döntési szabály: azonos adat, azonos split, azonos metrikák.

### 6. SZINT — Vizsgáztatói kérdések

- **K:** Melyik a jobb?  
  **V:** Még nem tudjuk.
- **K:** Miért nem elég egy modell?  
  **V:** Mert a cél az összehasonlítás.

### 7. SZINT — Önellenőrzés

- [ ] Kimondom, hogy nincs előre győztes?
- [ ] Nem adok POC-ot teljes CIC-eredménynek?

---

## 09. fejezet — Milyen adatokkal dolgozunk?

### 1. SZINT — Kezdő magyarázat

A CIC-IDS2017 nyilvános hálózati forgalmi adathalmaz.

### 2. SZINT — Hétköznapi hasonlat

Egy sor olyan, mint egy útlevél-összefoglaló egy kapcsolatról: mennyi ideig tartott, mennyi adat ment át.

### 3. SZINT — Kapcsolat ehhez a projekthez

Jellemzők: időtartam, bájtok, csomagok, csomagközi idők. Kell tisztítás. Korlátokat dokumentálunk. Nincs kitalált eredmény.

### 4. SZINT — Szakmai magyarázat

A CIC-IDS2017 jóváhagyott primer benchmark. Az Engelen et al. által feltárt hibák miatt a javított kiadás szakmailag javasolt. Azonosítók (Flow ID, IP, Timestamp) kikerülnek a tanulójelekből.

### 5. SZINT — Matek (ha releváns)

Nincs képlet. A fontos elv: a tanítójelek ne tartalmazzanak azonosító szivárgást.

### 6. SZINT — Vizsgáztatói kérdések

- **K:** Mi a CIC-IDS2017?  
  **V:** Nyilvános hálózati forgalmi benchmark.
- **K:** Miért kell tisztítás?  
  **V:** Hibák, zaj és gondos címkekezelés miatt.

### 7. SZINT — Önellenőrzés

- [ ] Nem mondok kitalált pontosságot?
- [ ] Tudom, hogy a CIC jóváhagyott, az Engelen-javítás javasolt?

---

## 10. fejezet — Hogyan ismerünk fel egy anomáliát?

### 1. SZINT — Kezdő magyarázat

Minden esemény kap egy pontszámot; a küszöb feletti eseteket megjelöljük.

### 2. SZINT — Hétköznapi hasonlat

Olyan, mint egy lázmérő: a magasabb érték figyelmeztet, de önmagában nem diagnózis.

### 3. SZINT — Kapcsolat ehhez a projekthez

A küszöb külön normál validációs adatból jön. A pontszám nem támadásbizonyíték és nem támadási valószínűség. A dián szereplő ábra illusztratív.

### 4. SZINT — Szakmai magyarázat

γ = a val_normal pontszámok felső kvantilise a cél-FPR szerint. Riasztás, ha S(x) ≥ γ. A test nem vesz részt a küszöbállításban.

### 5. SZINT — Matek (ha releváns)

Egyszerű példa: ha a validációs normál pontszámok 0.1, 0.2, 0.3, 0.8, és a legfelső 25%-ot vágjuk, a küszöb 0.8 körül alakul. A pontos kvantilis-számítás a matek guide-ban van.

### 6. SZINT — Vizsgáztatói kérdések

- **K:** Mi a pontszám?  
  **V:** A gyanú mértéke.
- **K:** Mi a küszöb?  
  **V:** A vonal, ami felett riasztunk.

### 7. SZINT — Önellenőrzés

- [ ] Nem mondom, hogy ez valószínűség?
- [ ] A küszöb forrása a val_normal?

---

## 11. fejezet — Honnan tudjuk, hogy jól működik?

### 1. SZINT — Kezdő magyarázat

Külön tanító-, validációs és teszthalmazon ellenőrizzük a rendszert.

### 2. SZINT — Hétköznapi hasonlat

Olyan, mintha külön gyakorolnál, külön beállítanád a határt, és külön vizsgáznál.

### 3. SZINT — Kapcsolat ehhez a projekthez

Nézzük: megtalált támadások, téves riasztások, két modell összehasonlítása. A képletek a tananyagban vannak.

### 4. SZINT — Szakmai magyarázat

Metrikák: AP (elsődleges), AUROC, TPR, FPR. Elválasztjuk a cél-FPR-t a mért FPR-től. LOAFO az ismeretlen támadáscsalád vizsgálatára tervezett.

### 5. SZINT — Matek (ha releváns)

AP és trapéz PR-AUC nem ugyanaz. Kis példa a mathematical-foundations.md-ben: AP = 5/6 ≈ 0.833, trapéz PR-AUC = 19/24 ≈ 0.792.

### 6. SZINT — Vizsgáztatói kérdések

- **K:** Miért kell teszthalmaz?  
  **V:** Hogy függetlenül ellenőrizzünk.
- **K:** Mi a téves riasztás?  
  **V:** Normál esemény gyanúsként jelölése.

### 7. SZINT — Önellenőrzés

- [ ] Elválasztom train/val/test szerepét?
- [ ] Nem keverem az AP-t a trapéz PR-AUC-val?

---

## 12. fejezet — Hogyan épül fel a rendszer?

### 1. SZINT — Kezdő magyarázat

Adathalmaz → adatfeldolgozás → két modell → kiértékelés → felhasználói felület.

### 2. SZINT — Hétköznapi hasonlat

Olyan, mint egy futószalag: minden állomásnak egy feladata van.

### 3. SZINT — Kapcsolat ehhez a projekthez

Az adatmodul tisztít, a modellek pontszámot adnak, a kiértékelés küszöböl és mér, a felület megjeleníti az eredményt.

### 4. SZINT — Szakmai magyarázat

Ez a logikai architektúra. A felület 2. féléves Streamlit MVP. A POC csak szintetikus szerződés-füstteszt.

### 5. SZINT — Matek (ha releváns)

Nincs képlet. A modulhatárok csökkentik a keveredést és a hibázást.

### 6. SZINT — Vizsgáztatói kérdések

- **K:** Mik a fő modulok?  
  **V:** Adat, modellek, kiértékelés, felület.
- **K:** Hol dönt a rendszer?  
  **V:** A kiértékelésben, pontszám és küszöb alapján.

### 7. SZINT — Önellenőrzés

- [ ] Elmondom az öt lépést?
- [ ] Nem állítom, hogy a UI kész?

---

## 13. fejezet — Milyen technológiákat használunk?

### 1. SZINT — Kezdő magyarázat

Python, PyTorch, pandas, Parquet, scikit-learn segédek, Streamlit, pytest, GitHub.

### 2. SZINT — Hétköznapi hasonlat

Olyan, mint egy műhely szerszámkészlete: minden eszköznek megvan a szerepe.

### 3. SZINT — Kapcsolat ehhez a projekthez

PyTorch a két SSL modellhez, pandas/Parquet az adatokhoz, Streamlit a tervezett felülethez, pytest a tesztekhez, GitHub a verziókezeléshez.

### 4. SZINT — Szakmai magyarázat

A stack ADR-005 szerint egységes. A scikit-learn nem Isolation Forest baseline-hoz kell, hanem segédműveletekhez.

### 5. SZINT — Matek (ha releváns)

Nincs képlet.

### 6. SZINT — Vizsgáztatói kérdések

- **K:** Miért PyTorch?  
  **V:** Mindkét SSL modell ugyanazon a kereten megvalósítható.
- **K:** Mi a Streamlit szerepe?  
  **V:** Tervezett elemzői felület.

### 7. SZINT — Önellenőrzés

- [ ] Tudok egy mondatot mondani minden eszközről?
- [ ] Nem mondom, hogy a Streamlit MVP kész?

---

## 14. fejezet — Milyen lesz az alkalmazás?

### 1. SZINT — Kezdő magyarázat

Négy nézetes tervezett felület: betöltés, előkészítés, futtatás, eredmények.

### 2. SZINT — Hétköznapi hasonlat

Olyan, mint egy alkalmazás vázlatrajza a végleges design előtt.

### 3. SZINT — Kapcsolat ehhez a projekthez

Ez TERVEZETT FELÜLET / wireframe. A 2. félévben készül Streamlit MVP-ként.

### 4. SZINT — Szakmai magyarázat

A felhasználó látja az állapotot, lefuttatja a modelleket, és átnézi a gyanús eseményeket. Nem éles SOC konzol.

### 5. SZINT — Matek (ha releváns)

Nincs képlet.

### 6. SZINT — Vizsgáztatói kérdések

- **K:** Ez kész képernyő?  
  **V:** Nem, tervezett wireframe.
- **K:** Mik a nézetek?  
  **V:** Betöltés, előkészítés, futtatás, eredmények.

### 7. SZINT — Önellenőrzés

- [ ] Kimondom, hogy tervezett?
- [ ] Nem mutatom kész terméknek?

---

## 15. fejezet — Mi a következő félév terve?

### 1. SZINT — Kezdő magyarázat

Hat lépés: adat, megvalósítás, tanítás, mérés, alkalmazás, dokumentáció.

### 2. SZINT — Hétköznapi hasonlat

Olyan, mint egy félévnyi projektterv ellenőrzőlistával.

### 3. SZINT — Kapcsolat ehhez a projekthez

A részletes WP-k a 05-project-2-roadmap.md-ben vannak. Nincs kitalált naptári dátum.

### 4. SZINT — Szakmai magyarázat

M1–M6: adat-előkészítés, modellek, tanítás, mérések/LOAFO, Streamlit MVP, CI/dokumentáció/védés.

### 5. SZINT — Matek (ha releváns)

Nincs képlet.

### 6. SZINT — Vizsgáztatói kérdések

- **K:** Mi az első lépés?  
  **V:** Adatok előkészítése.
- **K:** Van már pontos dátum?  
  **V:** Nem találunk ki jóváhagyatlan dátumokat.

### 7. SZINT — Önellenőrzés

- [ ] Elmondom a hat lépést?
- [ ] Nem ígérek kitalált határidőt?

---

## 16. fejezet — Összefoglalás és kockázatok

### 1. SZINT — Kezdő magyarázat

Cél: gyanús események jelzése két SSL megközelítéssel; utána jön a 2. féléves megvalósítás.

### 2. SZINT — Hétköznapi hasonlat

Olyan, mint a terv záró oldala: cél, kockázatok, következő lépés.

### 3. SZINT — Kapcsolat ehhez a projekthez

Kockázatok: hibás adat, téves riasztás, nem látott események, számítási korlát. Források: docs/references.md.

### 4. SZINT — Szakmai magyarázat

A tudományos minőség megmarad, a prezentáció viszont egyszerűbb lett. A részletek a learning anyagban vannak.

### 5. SZINT — Matek (ha releváns)

Nincs új képlet. A kockázatkezelés a tisztításban, a küszöbölésben, a metrikákban és a reális erőforrástervben jelenik meg.

### 6. SZINT — Vizsgáztatói kérdések

- **K:** Mi a cél?  
  **V:** Gyanús hálózati események jelzése SSL modellekkel.
- **K:** Mi a következő lépés?  
  **V:** 2. féléves megvalósítás.

### 7. SZINT — Önellenőrzés

- [ ] Természetesen zárok?
- [ ] Nem állítom, hogy a kockázatokat már megoldottuk?
