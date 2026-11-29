# Prezentáció 2 — Teljes oktató és felkészítő tananyag (16 fejezet, nulláról)

> **Kinek készült?** Olyan hallgatónak, aki **előzetes gépi tanulási (ML), neurális hálózati, autoencoder-, kontrasztív tanulási vagy haladó matematikai háttér nélkül** szeretné magabiztosan, saját szavaival, szakmailag hitelesen és védhetően előadni a **Prezentáció 2** mind a **16 diáját** (`00-project/04-presentation-2.md`).
>
> **Hogyan használd?** Haladj diáról diára (01 → 16). Először olvasd el minden fejezetben az **A–C** és az **E** részt, majd másodjára a **D**, **G**, **H**, **I** részeket. A diák szándékosan szellősek és rövidek; **minden mélyebb képlet, levezetés és háttérmagyarázat itt található meg**, nem a kivetített képernyőn.
>
> **Összhangban lévő fájlok:**
> - Kivetített diácsomag: [`00-project/04-presentation-2.md`](../00-project/04-presentation-2.md) (pontosan 16 dia)
> - Telefonos előadói jegyzetek: [`learning/presentation-2-notes.md`](presentation-2-notes.md)
> - 45+ mély tanári Q&A: [`learning/05-kerdesbank-es-vedesi-trening.md`](05-kerdesbank-es-vedesi-trening.md)
> - Kutatási háttér és források: [`docs/research-review.md`](../docs/research-review.md), [`docs/references.md`](../docs/references.md)

---

## 01. fejezet — Címdia (`01 Címdia`)

### A. MIT LÁT A KÖZÖNSÉG?
A kivetítőn egy letisztult, sötét tónusú nyitódiát látnak: a projekt hivatalos magyar címét (**Hálózati anomáliák felismerése önfelügyelt gépi tanulással**), az alcímet (**Kezdeti technikai javaslat — Presentation 2**), az előadó nevét (**Horváth Ádám (`DJLZI4`)**), a projektkódot (**2026-ST-02**), a témavezetőt (**Tamás STORCZ**, brief szerint) és a prezentáció dátumát (**2026-12-02**). Semmi zsúfolt táblázat, semmi szövegfal.

### B. MIT KELL MEGÉRTENEM?
1. Mi a projekt témája egyetlen érthető mondatban: hálózati forgalomból keresünk gyanús, szokatlan eseményeket olyan módszerekkel, amelyek **nem igényelnek felcímkézett támadáspéldákat** a tanításhoz.
2. Hol tartunk a projektben: ez az **1. félév 2. prezentációja — kezdeti technikai javaslat** (`2026-12-02`), amely bemutatja az 1. prezentáció óta történt változásokat, a frissített specifikációt, a két önfelügyelt (SSL) modellt, az adatelőkészítést, a kiértékelési szabályokat, az architektúrát és a 2. féléves ütemtervet.
3. Ez még **tervezési fázis**, nem a 2. féléves kész, lemért végtermék bemutatása.

### C. MAGYARÁZAT KEZDŐKNEK
Képzeld el, hogy egy ház biztonsági őre vagy. Kétféleképpen tanulhatsz meg betörőket felismerni:
- Megmutatnak neked 100 fotót ismert betörőkről (*ez a felügyelt tanulás*). Baj: ha új maszkban jön valaki, nem ismered fel.
- Vagy hetekig csak azt figyeled, **hogyan viselkednek a lakók normális napokon** (*ez az önfelügyelt anomáliadetektálás*). Ha valaki hajnali 3-kor a kerítésen mászik be, azonnal tudod, hogy szokatlan — akkor is, ha még sosem láttál ilyen betörőt!

A mi projektünk ugyanezt csinálja számítógépes hálózati forgalommal.

### D. SZAKMAI MAGYARÁZAT
A projekt (*2026-ST-02*) táblázatos hálózati flow-adatokon (**CIC-IDS2017**) vizsgál **kizárólag önfelügyelt (self-supervised, SSL) mély anomáliadetektáló** módszereket — konkrétan a **Masked Denoising Autoencoder (Masked DAE)** és a **NeuTraL AD** összehasonlítását. A cél egy reprodukálható, adatszivárgás-mentes (*leakage-free*), passzív elemzői prototípus megtervezése az 1. félévben és megvalósítása a 2. félévben.

### E. MIT MONDJAK EL?
„Sziasztok, jó napot kívánok! Horváth Ádám vagyok, a 2026-ST-02-es projektünk második prezentációját hoztam el, amely a kezdeti technikai javaslatunkat mutatja be. A téma a hálózati anomáliák felismerése önfelügyelt gépi tanulással — röviden arról van szó, hogyan ismerünk fel gyanús hálózati viselkedéseket úgy, hogy a tanításhoz egyáltalán nem adunk támadáscímkéket a modellnek. Ma végigmegyünk az 1. prezentáció óta történt változásokon, a két választott SSL modellen, a szivárgásmentes kiértékelésen, az architektúrán és a 2. féléves terven.”

### F. MIÉRT FONTOS EZ A PROJEKTBEN?
A nyitó 20 másodperc adja meg az előadás tónusát. Ha már az elején tisztán elválasztod a **kezdeti technikai javaslatot** (1. félév) és a **megvalósítást/mérést** (2. félév), a tanár pontosan tudni fogja, mit kérhet számon ma, és elkerülöd a félreértéseket.

### G. VÁRHATÓ TANÁRI KÉRDÉSEK
- **K:** *Ez már egy lefutott, mért rendszer?*
  **V:** Nem, ez az 1. féléves kezdeti technikai javaslat (`2026-12-02`); a teljes CIC-IDS2017 kísérlet (`M1`–`M4`) és a felhasználói felület (`M5`) a 2. félév feladata.
- **K:** *Miért csak önfelügyelt modelleket használtok?*
  **V:** A projektcél kifejezetten az önfelügyelt reprezentációtanulásra fókuszál; a részletes indoklást az 5. dián mutatom be.

### H. MIT NE MONDJAK?
- Ne mondd, hogy „elkészült a rendszer” vagy „lefutott a benchmark”.
- Ne olvass fel a kivetítőről, nézz a hallgatóságra!

### I. ÖNELLENŐRZÉS
1. El tudod mondani 1 magyar mondatban, mit csinál a projekt anélkül, hogy kimondanád a „kontrasztív” vagy „autoencoder” szót?
2. Tudod fejből a projektkódot (`2026-ST-02`), a dátumot (`2026-12-02`) és a fázist (kezdeti technikai javaslat)?

### J. ÁTVEZETÉS
„Kezdjük azzal, mi változott pontosan az 1. prezentáció óta.”

---

## 02. fejezet — Változások az 1. prezentáció óta (`02 Változások P1 óta`)

### A. MIT LÁT A KÖZÖNSÉG?
Két egymás melletti, színnel is megkülönböztetett kártyát:
- Bal oldalon (**Megerősített irány és döntések**, zöld tónussal): a `2026-ST-02` téma és passzív hatókör jóváhagyva; a **CIC-IDS2017** jóváhagyva primer benchmarkként (`ADR-002`); az **Isolation Forest kivezetve** → kizárólagos **SSL** irány (`ADR-003`); az eredeti `03-presentation-1.md` történetileg megőrizve.
- Jobb oldalon (**Saját technikai javaslataink**, cián tónussal): a **Masked DAE + NeuTraL AD** modellpár (előre kihirdetett győztes nélkül); az Engelen et al. (2021/2022) javított CIC-kiadás javaslata; a frissített `02-specification.md` és `ADR-001`–`005`; valamint a **GitHub Projects** javaslata *(Trello-csere egyeztetésre vár)*.

### B. MIT KELL MEGÉRTENEM?
1. Miért kell **kristálytisztán szétválasztani** a már jóváhagyott/megerősített döntéseket és a saját technikai javaslatainkat.
2. Miért vezettük ki az **Isolation Forestet**: klasszikus fa-alapú detektor, nem önfelügyelt (nem SSL), így nem illik a kizárólagos SSL összehasonlításba (`ADR-003`).
3. Miért maradt érintetlen az eredeti `03-presentation-1.md`: történeti átláthatóság miatt; mellette külön elkészült az átdolgozott, SSL-tiszta `03-presentation-1-revised.md`.

### C. MAGYARÁZAT KEZDŐKNEK
Az 1. prezentáció olyan volt, mint egy ház első ceruzarajza: a telek (**CIC-IDS2017**) és a ház típusa (**passzív anomáliadetektálás**) jó volt, de még rajta volt egy oda nem illő fészer (**Isolation Forest**). Mostanra elkészült a tiszta mérnöki tervrajz: minden elem illeszkedik az SSL szabályaihoz, minden döntést leírtunk indoklással (`ADR-001`–`005`), és a bal és jobb oldal szétválasztásával őszintén megmutatjuk, mi az, ami már eldőlt, és mi az, amire most teszünk szakmai javaslatot.

### D. SZAKMAI MAGYARÁZAT
A projekt történeti evolúcióját 5 döntési feljegyzés (`docs/decision-log.md`, `ADR-001`–`ADR-005`) dokumentálja:
- **Jóváhagyott/rögzített:** téma (`2026-ST-02`), passzív hatókör (`ADR-001`), **CIC-IDS2017** benchmark (`ADR-002`), kizárólagos SSL irány és Isolation Forest kivezetése (`ADR-003`).
- **Saját technikai javaslatok (még nyitott/egyeztetendő pontokkal):** **Masked DAE + NeuTraL AD** modellpár, az **Engelen et al. (2021/2022)** javított CIC-IDS2017 kiadás használata (külön jóváhagyás még nincs), valamint **GitHub Projects** a kurzus által említett Trello helyett (egyeztetésre vár; élő PM-tábla még nincs létrehozva).

### E. MIT MONDJAK EL?
„Az első prezentációnk óta tudatosan kitisztítottuk a projekt irányát, és ezen a dián szét is választottuk a már rögzített alapokat a saját technikai javaslatainktól. Bal oldalon látható, hogy a téma, a passzív hatókör és a CIC-IDS2017 benchmark jóváhagyva, az Isolation Forestet pedig kivezettük, hogy tisztán önfelügyelt összehasonlítást végezzünk — az eredeti 1. prezentációt történetileg érintetlenül megőriztük. Jobb oldalon szerepelnek a saját technikai javaslataink: a Masked DAE és NeuTraL AD modellpár, az Engelen-féle javított CIC-kiadás ajánlása, a frissített specifikáció és ADR-ek, illetve a GitHub Projects javaslata a Trello kiváltására.”

### F. MIÉRT FONTOS EZ A PROJEKTBEN?
A tanárok és bírálók azonnal kiszúrják, ha valaki összemossa a jóváhagyott döntéseket a saját javaslataival. Ezzel a kétoszlopos bontással maximális átláthatóságot és mérnöki fegyelmet mutatsz.

### G. VÁRHATÓ TANÁRI KÉRDÉSEK
- **K:** *Miért nem tartottátok meg az Isolation Forestet kontrollként?*
  **V:** A végleges projektirány kizárólagos SSL-összehasonlítást tűz ki (`ADR-003`); két eltérő SSL-paradigma összevetése ad valódi tudományos kontrasztot azonos PyTorch alapon.
- **K:** *Miért javasoljátok a Trello helyett a GitHub Projects-et?*
  **V:** Mert a kód, a PR-ek és a `WP-01`–`WP-16` munkacsomagok így egy rendszerben követhetők. Ez azonban egyelőre javaslat — a `00-project/05-project-2-roadmap.md` (§5–§6) CSV-import sablonja alapján Trellóba is azonnal átvihető, ha a kurzus azt kéri.

### H. MIT NE MONDJAK?
- Ne állítsd, hogy az Engelen-kiadás vagy a GitHub Projects már hivatalosan jóváhagyott!
- Ne állítsd, hogy az élő PM-tábla már létre van hozva!

### I. ÖNELLENŐRZÉS
1. Mi van a bal oldalon (megerősített) és mi van a jobb oldalon (saját javaslat)?
2. Miért őriztük meg érintetlenül az eredeti `03-presentation-1.md` fájlt?

### J. ÁTVEZETÉS
„Nézzük meg, mit mond pontosan a frissített specifikáció: mit csinál az alkalmazás, és mi az, ami szigorúan tilos.”

---

## 03. fejezet — Aktualizált specifikáció (`03 Aktualizált specifikáció`)

### A. MIT LÁT A KÖZÖNSÉG?
Két kártyát:
- Bal oldalon (**Mit csinál az alkalmazás?**): bemenet (hálózati flow-tábla: CIC-IDS2017 CSV / Parquet), feldolgozás (tisztítás, normal-only split, 2 SSL modell futtatása), kimenet (soronkénti anomáliapontszám, szűrhető riasztási lista), és magyarázat (top-5 leginkább eltérő jellemző a Masked DAE-nál).
- Jobb oldalon (**Hatókör-korlátok — `ADR-001`, `FR-18`**, piros figyelmeztető kártyán): passzív elemzés; **tilos** a támadásvégrehajtás, forgalomgenerálás, automatikus tűzfal-blokkolás (IPS) és a klasszikus detektorok (IF, OCSVM, LOF, PCA).

### B. MIT KELL MEGÉRTENEM?
1. Négy szóban, mit csinál a szoftver: **flow be → tisztítás + SSL → pontszám + riasztási lista ki**.
2. Miért **passzív** az alkalmazás (riaszt és rangsorol az elemzőnek, soha nem blokkol automatikusan hálózati forgalmat!).
3. Miben frissült a `00-project/02-specification.md` az 1. prezentációhoz képest: kikerültek a klasszikus baseline-ok, bekerült a CIC-IDS2017 adatminőség-kezelés (`BR-12`), a validációs $\gamma$ küszöb (`FR-12`) és a LOAFO protokoll (`FR-15`).

### C. MAGYARÁZAT KEZDŐKNEK
Gondolj az alkalmazásra úgy, mint egy **okos füstjelzőre és riasztási naplóra**:
- **Mit kap?** Hálózati kapcsolatok táblázatát (*flow-táblát*, nem élő lehallgatott csomagokat).
- **Mit csinál vele?** Megtisztítja, lefuttatja rajta a két SSL modellt, és minden sorhoz odaír egy gyanúszámot.
- **Mit ad vissza?** Egy szűrhető listát a leggyanúsabb kapcsolatokról, és a Masked DAE-nál azt is megmutatja, **melyik 5 oszlop** tért el a legjobban a normálistól.
- **Mit NEM csinál?** Nem indít támadást, nem generál forgalmat, és **nem vágja el magától a hálózatot** (mert egy téves riasztásnál leállítaná a működő gépeket!).

### D. SZAKMAI MAGYARÁZAT
A `00-project/02-specification.md` specifikáció a passzív, nem-invazív (*non-blocking*) anomáliadetektálási hatókört (`ADR-001`, `FR-18`, `UC-06`) köti össze az SSL-specifikus adatfeldolgozási és kiértékelési igényekkel. A frissített változat eltávolította a korábbi klasszikus felügyelet nélküli baseline-okat, bevezette a CICFlowMeter hibáinak auditját (`BR-12`), a szigorú `val_normal` alapú $\gamma$ küszöböt (`FR-12`), a LOAFO kiértékelést (`FR-15`) és a Masked DAE jellemző-szintű top-5 magyarázatát (`FR-19`).

### E. MIT MONDJAK EL?
„A frissített specifikációnk lényege négy lépésben foglalható össze: hálózati flow-táblát kap az alkalmazás, szivárgásmentesen megtisztítja és lefuttatja rajta a két SSL modellt, majd soronkénti anomáliapontszámot, szűrhető riasztási listát, a Masked DAE esetében pedig top-5 eltérő jellemzőt ad vissza az elemzőnek. A jobb oldali piros kártya a kötelező hatókör-korlátainkat rögzíti: a rendszer szigorúan passzív, tehát nem hajt végre támadást, nem generál forgalmat, nem blokkol automatikusan tűzfalon, és nem használ klasszikus, nem-SSL detektorokat.”

### F. MIÉRT FONTOS EZ A PROJEKTBEN?
Az 1. félév egyik fő feladata a pontos specifikáció — ez a dia egyértelműen kijelöli a bemenetet, a kimenetet és a biztonsági határokat.

### G. VÁRHATÓ TANÁRI KÉRDÉSEK
- **K:** *Miben tér el az új specifikáció a P1-ben bemutatottól?*
  **V:** Teljesen kikerültek belőle a klasszikus baseline-ok (IF, OCSVM, LOF, PCA), bekerült a CIC-IDS2017 hibakezelés (`BR-12`), a `val_normal` alapú $\gamma$ küszöb (`FR-12`) és a LOAFO protokoll (`FR-15`).
- **K:** *Miért nem blokkol automatikusan a rendszer?*
  **V:** Már 1%-os tévesriasztási aránynál is több ezer normális kapcsolat blokkolódna (ön-DoS); ezért a rendszer biztonságosan passzív elemzői döntéstámogatásra korlátozódik (`ADR-001`).

### H. MIT NE MONDJAK?
- Ne ígérj valós idejű PCAP-szippantást vagy éles vállalati SOC integrációt!
- Ne mondd, hogy „minden zero-day támadást 100%-ban megfogunk”.

### I. ÖNELLENŐRZÉS
1. El tudod mondani 1 mondatban a bemenetet, a feldolgozást és a kimenetet?
2. Fel tudod sorolni a 4 tiltott dolgot a piros kártyáról?

### J. ÁTVEZETÉS
„Lássuk, milyen lépéseken megy végig a felhasználó, és mely funkcionális és nem-funkcionális követelmények a legfontosabbak.”

---

## 04. fejezet — Felhasználói folyamatok és követelmények (`04 Felhasználói folyamatok és követelmények`)

### A. MIT LÁT A KÖZÖNSÉG?
Felül egy 4 lépéses vízszintes folyamatábrát (**Adatbetöltés → Előfeldolgozás → Modellfuttatás → Anomáliák listája**), alatta két kártyát:
- Bal oldalon a kulcs **funkcionális követelmények** (`FR-07`: `train_normal` 0 támadás; `FR-08`: scaler `fit` csak `train_normal`-on; `FR-12` / `FR-19`: $\gamma$ küszöb és top-5 eltérés).
- Jobb oldalon a kulcs **nem-funkcionális követelmények** (`NFR-01`: rögzített seed, YAML konfig; `NFR-02`: elkülönített modell-artefaktok; `NFR-04`: futtatható hallgatói gépen).

### B. MIT KELL MEGÉRTENEM?
1. Mi a különbség a **funkcionális követelmény (FR)** (*mit csinál a rendszer*) és a **nem-funkcionális követelmény (NFR)** (*hogyan, milyen minőséggel és korlátokkal működik*) között.
2. Miért épp ezek a legfontosabb szabályok: `0 támadás` a tanítóhalmazban (`FR-07`), csak `train_normal`-on tanított skálázó (`FR-08`), reprodukálható futás (`NFR-01`), hibaelkülönítés (`NFR-02`) és hallgatói gépen futtathatóság (`NFR-04`).
3. Nem kell fejből elsorolni mind a 20 FR-t — elég a kiemelt garanciákat ismerni (`00-project/02-specification.md`).

### C. MAGYARÁZAT KEZDŐKNEK
Gondolj egy kávéfőzőre:
- **Funkcionális követelmény (FR):** főzzön kávét, melegítsen vizet, jelezze, ha kifogyott a víz.
- **Nem-funkcionális követelmény (NFR):** ne fogyasszon többet 1500 W-nál, 2 percen belül legyen kész, ne rázzon meg árammal.

A mi projektünkben a legfontosabb „biztonsági biztosíték” a **hard guard** (*szigorú futásidejű őr*): ha véletlenül egyetlen támadásos sor is bekerülne a tanítóadatba (`FR-07`), a program azonnal hibával leáll, hogy soha ne tudjunk hibás kísérletet futtatni!

### D. SZAKMAI MAGYARÁZAT
A teljes specifikáció (`00-project/02-specification.md`) **20 funkcionális (`FR-01`–`FR-20`)** és **8 nem-funkcionális (`NFR-01`–`NFR-08`)** követelményt rögzít, teljes nyomonkövethetőségi mátrixszal (`docs/requirements-traceability.md`):
- **`FR-07`:** `train_normal` és `val_normal` szigorúan csak `BENIGN` mintákat tartalmazhat; ezt futásidejű `assert` (*hard guard*) ellenőrzi.
- **`FR-08`:** minden adatfüggő átalakítás (imputálás, `RobustScaler` `fit`) kizárólag `train_normal`-on futhat.
- **`FR-12` / `FR-19`:** $\gamma$ küszöb kizárólag `val_normal`-ból, és Masked DAE top-5 jellemző-magyarázat a riasztásokhoz.
- **`NFR-01` / `NFR-02` / `NFR-04`:** reprodukálhatóság rögzített seedekkel (`42, 43, 44`) és YAML konfiggal; elkülönített modell-artefaktok; futtathatóság átlagos hallgatói hardveren.

### E. MIT MONDJAK EL?
„A felhasználói munkafolyamat négy egyértelmű lépésből áll: adatbetöltés, előfeldolgozás, modellfuttatás és az anomáliák listájának áttekintése. A teljes specifikáció 20 funkcionális és 8 nem-funkcionális követelményéből itt a legfontosabb garanciákat emeltük ki: a tanítóhalmazba nulla támadás kerülhet (`FR-07`), a skálázó csak a tanító normál adaton tanulhat (`FR-08`), a küszöb validációból jön (`FR-12`), a futások pedig rögzített seeddel reprodukálhatók (`NFR-01`), elkülönített artefaktokba mentenek (`NFR-02`), és átlagos hallgatói gépen is futtathatók (`NFR-04`).”

### F. MIÉRT FONTOS EZ A PROJEKTBEN?
A szoftverfejlesztésben a követelmények jelentik a „szerződést”: a 2. félév végén pontosan ezek alapján lehet ellenőrizni (`pytest` tesztekkel), hogy a rendszer valóban teljesíti-e a szivárgásvédelmi és minőségi garanciákat.

### G. VÁRHATÓ TANÁRI KÉRDÉSEK
- **K:** *Miért olyan kritikus a `NFR-04` erőforrás-korlát?*
  **V:** Mert a CIC-IDS2017 több millió sort tartalmaz; olyan SSL modelleket választottunk, amelyek 2. félévben átlagos hallgatói gépen is megbízhatóan lefuttathatók.
- **K:** *Hogyan biztosítjátok technikailag a szivárgásmentességet, nem csak papíron?*
  **V:** Futásidejű ellenőrzésekkel (*hard guard*), amelyeket automatizált `pytest` szerződéstesztek ellenőriznek — a minimális szintetikus POC-ban már most is 13/13 zöld teszt ellenőrzi ezeket az invariánsokat (`poc/tests/`).

### H. MIT NE MONDJAK?
- Ne olvasd fel mind a 20 FR-t a specifikációból — maradj a kiemelt garanciáknál!
- Ne mondd, hogy a `pytest` tesztek már a teljes CIC-IDS2017-en futottak; mondd ki tisztán, hogy most a szintetikus POC szerződéstesztjei zöldek.

### I. ÖNELLENŐRZÉS
1. Mi a különbség az FR és az NFR között?
2. Mit véd ki az `FR-07`, az `FR-08` és az `NFR-02`?

### J. ÁTVEZETÉS
„Most lépjünk be a módszertan szívébe: mit jelent pontosan az önfelügyelt tanulás, és miért épp a két választott modell mellett döntöttünk?”

---

## 05. fejezet — Önfelügyelt tanulás (SSL) és modellválasztás (`05 Önfelügyelt tanulás és modellválasztás`)

### A. MIT LÁT A KÖZÖNSÉG?
Két kártyát:
- Bal oldalon (**Mi az SSL? — egyszerű példa**): a kitakart szavas mondat hasonlata, majd a fordítás hálózati forgalomra (normál forgalomból tanul rejtett szabályszerűségeket támadáscímke nélkül).
- Jobb oldalon (**Miért ez a két SSL modell?**): két eltérő SSL-elv (rekonstrukció vs kontrasztív transzformáció), a klasszikus nem-SSL detektorok (IF / OCSVM / LOF / PCA) kizárása, és a 9 szempontos kiválasztás (`docs/research-review.md`).

### B. MIT KELL MEGÉRTENEM?
1. Mi a pontos különbség a **felügyelt (supervised)**, a **felügyelet nélküli (unsupervised)** és az **önfelügyelt (self-supervised, SSL)** tanulás között.
2. Mi az a **pretext feladat** (*segédfeladat*, amit a modell magából a normál adatból készít magának).
3. Miért maradt ki az Isolation Forest, az OCSVM, a LOF és a PCA.

### C. MAGYARÁZAT KEZDŐKNEK
Háromféleképpen tanulhat egy program:
1. **Felügyelt tanulás:** valaki ráírja minden példára a helyes választ (*„ez kutya”, „ez macska”*, vagy *„ez normális”, „ez támadás”*).
2. **Klasszikus felügyelet nélküli módszer** (pl. Isolation Forest): egyszerű geometriai vagy fás szabályokkal megpróbálja elkülöníteni a „ritka, elszigetelt pontokat” a tömegtől — de nem tanul mély belső összefüggéseket a változók között.
3. **Önfelügyelt tanulás (SSL):** a gép **saját magának gyárt gyakorlófeladatot** a normál adatból! Például:
   - *„Ha kitakarom ebből a mondatból a ‘kávét’ szót: Reggel ittam egy forró ___ — a szövegkörnyezetből kitalálom!”*
   - Hálózati forgalomnál ugyanígy: *„Ha kitakarom egy normál kapcsolatból a csomagok számát, a kapcsolat hossza és bájtszáma alapján vissza tudom-e tippelni?”*
   - Ha a gép millió normál kapcsolaton begyakorolja ezeket az összefüggéseket, akkor amikor jön egy **támadás**, annak a számai nem illenek a megtanult szabályokhoz — a gép hibázni fog rajta, és pontosan ebből a nagy hibából tudjuk, hogy **anomália**!

### D. SZAKMAI MAGYARÁZAT
Az SSL (*Self-Supervised Learning*) egy címkementes bemeneten definiált **pretext feladat** (pl. maszkolt rekonstrukció vagy nézet-kontrasztív feladat) segítségével tanul szemantikus reprezentációt. A `docs/research-review.md` dokumentumban 9 objektív szempont (SSL-tisztaság, táblázatos alkalmasság, determinisztikus pontozás, kézi augmentáció hiánya, erőforrás-igény, magyarázhatóság, irodalmi beágyazottság, reprodukálhatóság, módszertani kontraszt) alapján 8 jelölt családot értékeltünk.
- **Kizárt klasszikus detektorok:** Isolation Forest (fa-alapú izoláció), One-Class SVM (kernel-hipersík), LOF (lokális sűrűség), PCA (lineáris projekció) — egyik sem tanul nemlineáris SSL reprezentációt pretext feladaton, ezért az `ADR-003` kizárja őket.
- **Választott pár:** **Masked DAE** (rekonstrukciós SSL) + **NeuTraL AD** (kontrasztív, tanult transzformációs SSL) — két teljesen eltérő indukciós torzítás (*inductive bias*).

### E. MIT MONDJAK EL?
„Mit jelent pontosan az önfelügyelt tanulás? Képzeljünk el egy mondatot, amelyből kitakarunk két szót — ha eleget olvastunk, a szövegkörnyezetből ki tudjuk találni a hiányzó szavakat. A hálózati forgalomnál ugyanez történik: a modell kizárólag normál kapcsolatokból, saját magának képzett feladatokon keresztül megtanulja, hogyan függnek össze a hálózati jellemzők. Ha később egy támadás érkezik, amely megsérti ezeket a megtanult szabályokat, a modell magas anomáliapontszámot ad rá. Kilenc szakmai szempont alapján két eltérő elvű SSL modellt választottunk: egy rekonstrukciós és egy kontrasztív megközelítést. A klasszikus módszereket — például az Isolation Forestet — azért zártuk ki, mert módszertanilag nem önfelügyelt tanulási eljárások.”

### F. MIÉRT FONTOS EZ A PROJEKTBEN?
Ez a projekt tudományos gerince: egyértelműen megkülönbözteti a mi SSL-kutatóprojektünket egy tucat „futtassunk Isolation Forestet” típusú házi feladattól.

### G. VÁRHATÓ TANÁRI KÉRDÉSEK
- **K:** *Nem kellett volna azért egy Isolation Forest baseline-t betenni viszonyításként?*
  **V:** Tudatosan döntöttünk ellene (`ADR-003`), mert a témakiírás és az összehasonlítás fókuszában két önfelügyelt megközelítés áll. Az Isolation Forest nem SSL; ha kiegészítő összehasonlításra lenne szükség a 2. félévben, az is kizárólag SSL-családból (pl. MCM, SCARF vagy SubTab) kerülne ki.
- **K:** *Miért pont kettő, miért nem egy vagy négy modell?*
  **V:** A projektbrief legalább két megközelítés összevetését írja elő; kettő eltérő SSL-család tiszta tudományos kontrasztot ad, miközben a 2. félévben mindkettő mélyen, több seeddel és LOAFO-val kiértékelhető marad.

### H. MIT NE MONDJAK?
- Ne mondd, hogy az Isolation Forest „rossz” vagy „gyenge” — mondd pontosan: **nem önfelügyelt (nem SSL)**, ezért nem része a vizsgált modellkörnek.
- Ne keverd össze a „felügyelet nélküli” és az „önfelügyelt” fogalmát!

### I. ÖNELLENŐRZÉS
1. El tudod magyarázni a kitakart szavas példával, mi az a *pretext feladat*?
2. Mi a pontos oka annak, hogy az Isolation Forest nincs a projektben?

### J. ÁTVEZETÉS
„Nézzük meg először közelebbről az A modellt: a Masked Denoising Autoencodert.”

---

## 06. fejezet — Modell A · Masked Denoising Autoencoder (`06 Masked Denoising Autoencoder`)

### A. MIT LÁT A KÖZÖNSÉG?
Felül egy 6 lépéses folyamatábrát (**Bemenet x → Maszk / zaj → Enkóder → Látens tér → Dekóder → Rekonstrukció**).
Alatta bal oldalon 3 rövid pontot (**Hogyan működik?**), jobb oldalon pedig az egyetlen lényegi képletet:
$$\mathcal{L}_{\text{DAE}}(x) = \frac{1}{d}\sum_{j=1}^{d}(x_j - \hat{x}_j)^2$$
és a megjegyzést, hogy teszten ugyanez a determinisztikus $S_{\text{DAE}}(x)$ maszk nélkül.

### B. MIT KELL MEGÉRTENEM?
1. Mi az **enkóder** (összenyomó), a **látens tér** (tömörített összefoglaló) és a **dekóder** (visszaállító).
2. Miért takarunk ki elemeket (**maszkolás**) és adunk **zajt** tanításkor — és miért **nem** tesszük ezt teszteléskor!
3. Hogyan jön ki ebből a **top-5 oszlop-magyarázat** (melyik jellemzők tértek el a legjobban).

### C. MAGYARÁZAT KEZDŐKNEK
Képzelj el egy rajzolót (**Enkóder**), aki lát egy hálózati kapcsolatot leíró 70 számot (*például mennyi ideig tartott, hány csomag ment, hány bájt*). A rajzolónak össze kell foglalnia ezt a 70 számot mindössze **16 rövid jegyzetbe** (*ez a látens tér / szűk keresztmetszet*). Aztán odaadja ezt a 16 jegyzetet a társának (**Dekóder**), akinek a jegyzetek alapján újra meg kell rajzolnia az eredeti 70 számot!

De itt a csavar (**Maszkolás + zaj**): tanítás közben szándékosan **letakarjuk a bemeneti számok kb. 15–20%-át**, és picit el is maszatoljuk őket. Így a rajzoló nem tud egyszerűen „számokat másolni” — muszáj megértenie a mély összefüggéseket (*pl. „ha ennyi csomag ment ennyi másodperc alatt, akkor a bájt/másodperc körülbelül ennyi szokott lenni”*).

Amikor élesben tesztelünk (**maszk nélkül!**):
- Jön egy **normális** kapcsolat → a páros simán, nagyon kis hibával visszaépíti → **kicsi pontszám**.
- Jön egy **támadás** → a számai ellentmondanak a megtanult normális szabályoknak → a visszaépítés rossz lesz → **nagy pontszám**!
- És bónuszként megnézzük, **melyik 5 oszlopnál** volt a legnagyobb az eltérés — így az elemző rögtön látja, *miért* lett gyanús a kapcsolat!

### D. SZAKMAI MAGYARÁZAT
A **Masked Denoising Autoencoder (Masked DAE)** Vincent et al. (2008) zajmentesítő autoencoderének táblázatos, maszkolással kombinált változata:
- **Tanításkori bemenetsérítés (pretext feladat):** egy $x \in \mathbb{R}^d$ skálázott normál (`BENIGN`) vektorból bináris maszkkal $m \in \{0,1\}^d$ (Bernoulli($p_{\text{mask}}$)) és kis Gauss-zajjal $\varepsilon \sim \mathcal{N}(0, \sigma^2 I)$ állítjuk elő a sérített bemenetet:
  $$\tilde{x} = (1 - m) \odot x + \varepsilon$$
  *(A $\odot$ elem-elemenkénti szorzás: ahol $m_j = 1$, ott a $j$-edik oszlop lenullázódik.)*
- **Architektúra:** többrétegű perceptron (MLP) enkóder $z = E(\tilde{x}) \in \mathbb{R}^{d_z}$ ($d_z < d$ szűk keresztmetszettel) és dekóder $\hat{x} = D(z) \in \mathbb{R}^d$.
- **Veszteségfüggvény:** átlagos négyzetes hiba (MSE) az eredeti, tiszta $x$-hez képest:
  $$\mathcal{L}_{\text{DAE}}(x) = \frac{1}{d}\sum_{j=1}^{d}(x_j - \hat{x}_j)^2$$
- **Tesztidejű pontozás (determinisztikus!):** teszteléskor **nincs maszk és nincs zaj** ($\tilde{x} = x$), így $\hat{x} = D(E(x))$, és az anomáliapontszám $S_{\text{DAE}}(x) = \frac{1}{d}\sum_{j=1}^{d}(x_j - \hat{x}_j)^2$. A jellemzőnkénti négyzetes reziduum $r_j(x) = (x_j - \hat{x}_j)^2$ közvetlen top-5 magyarázatot ad az elemzőnek.

### E. MIT MONDJAK EL?
„Az A modellünk a Masked Denoising Autoencoder. Tanítás közben egy tisztán normális hálózati flow néhány oszlopát véletlenszerűen kitakarjuk és enyhe zajjal látjuk el. Az enkóder ezt egy szűkebb látens térbe tömöríti, a dekóder pedig megpróbálja visszaállítani az eredeti, tiszta vektort. Ez a maszkolás kényszeríti rá a hálót, hogy ne egyszerűen átmásolja a számokat, hanem a jellemzők közötti valódi összefüggéseket tanulja meg. Nagyon fontos, hogy tesztidőben már tiszta, maszk nélküli bemenetet adunk a modellnek, így az anomáliapontszám teljesen determinisztikus, ráadásul oszloponként megmutatja a top-5 legnagyobb eltérést.”

### F. MIÉRT FONTOS EZ A PROJEKTBEN?
A Masked DAE gyors, CPU-barát, stabilan tanítható, és **natív jellemző-szintű magyarázhatóságot** ad a felhasználói felület számára (ami egy biztonsági elemzőnek aranyat ér).

### G. VÁRHATÓ TANÁRI KÉRDÉSEK
- **K:** *Miért kell maszkolás? Miért nem elég egy sima autoencoder?*
  **V:** Egy sima autoencoder túl tág látens tér vagy túltanulás esetén közel identikus másolást tanulhat meg, így még a támadásokat is jól rekonstruálhatná. A maszkolás és zaj ezt megakadályozza, mert a hiányzó jellemzőket a többiből kell kikövetkeztetni.
- **K:** *Ha tesztidőben véletlenszerűen maszkolnátok, mi történne?*
  **V:** Nem determinisztikus, futásonként ingadozó anomáliapontszámot kapnánk. A tiszta tesztbemenet garantálja a determinisztikus, reprodukálható kiértékelést.
- **K:** *A top-5 reziduum ok-okozati (kauzális) magyarázat-e?*
  **V:** Nem kauzális magyarázat, hanem azt jelzi, mely bemeneti jellemzők rekonstrukciója hibázott leginkább — elemzői támpontként (*triage*) nagyon hasznos.

### H. MIT NE MONDJAK?
- Ne mondd, hogy teszteléskor is maszkolunk!
- Ne mondd, hogy az autoencoder „megérti a támadásokat” — csak a **normális forgalom** szerkezetét tanulja meg.

### I. ÖNELLENŐRZÉS
1. Mit jelent a képletben a $(x_j - \hat{x}_j)^2$, és miért osztunk $d$-vel?
2. Miért NEM maszkolunk tesztidőben?
3. Honnan jön a „top-5 reziduum”?

### J. ÁTVEZETÉS
„A Masked DAE tehát visszaépítésből tanul. Ezzel szemben a B modellünk, a NeuTraL AD, egy teljesen más, kontrasztív elven működik.”

---

## 07. fejezet — Modell B · NeuTraL AD (`07 NeuTraL AD`)

### A. MIT LÁT A KÖZÖNSÉG?
Felül egy 5 lépéses folyamatábrát (**Eredeti x → K transzformáció → Látens tér → Kontrasztív DCL → Pontszám**).
Alatta bal oldalon 3 rövid pontot (**Hogyan működik?**), jobb oldalon pedig a kontrasztív DCL anomáliapontszám képletét:
$$S_{\text{NeuTraL}}(x) = -\sum_{k=1}^{K}\log\frac{h(x_k, x)}{h(x_k, x) + \sum_{l \neq k} h(x_k, x_l)}$$
és a kiemelést, hogy $h(a,b) = \exp(\text{sim}(f(a), f(b)) / \tau)$, ahol $\tau > 0$ a hőmérséklet — **nem** a $\gamma$ riasztási küszöb!

### B. MIT KELL MEGÉRTENEM?
1. Mi a baj a táblázatos adatokkal a kontrasztív tanulásban (miért nem lehet „képet elforgatni”).
2. Mit csinál a **$K$ tanult transzformáció** ($T_1 \dots T_K$).
3. Mit csinál a **DCL (Deterministic Contrastive Loss)** két erőhatása (vonzás az eredetihez, taszítás egymástól).
4. **Kőbe vésett szabály:** **$\tau$ (tau)** = hőmérséklet-paraméter a NeuTraL AD képletében; **$\gamma$ (gamma)** = a validációs riasztási küszöb! Soha ne keverd össze a kettőt!

### C. MAGYARÁZAT KEZDŐKNEK
Képeknél a kontrasztív tanulás egyszerű: fogsz egy kutyás fotót, elforgatod vagy elszínezed, és azt mondod a gépnek: *„ez még mindig ugyanaz a kutya!”*.
De egy hálózati flow egy táblázatsor (70 szám). Nem tudod „elforgatni a bájtszámot” vagy „tükrözni a TCP flaget” anélkül, hogy értelmetlen szemetet csinálnál!

A **NeuTraL AD** (Qiu et al., ICML 2021) zseniális ötlete: **maga a neurális háló tanul meg $K$ darab „szemüveget”** ($T_1, T_2, \dots, T_K$), amelyek $K$ különböző nézetet készítenek ugyanabból a normál kapcsolatból ($x_1, \dots, x_K$).
A tanulás során két egyszerű szabályt kérünk számon egy közös térben (*látens tér*):
1. **Vonzás:** minden nézet ($x_k$) maradjon **közel** az eredetihez ($x$) — vagyis a szemüveg ne torzítsa felismerhetetlenné az adatot.
2. **Taszítás:** a különböző nézetek ($x_k$ és $x_l$) maradjanak **távol egymástól** — vagyis ne legyen az összes szemüveg egyforma!

Mi történik teszteléskor?
- Ha egy **normális** kapcsolat jön, a szemüvegek pont úgy viselkednek rajta, ahogy megszokták → minden nézet szép rendben van → **kicsi a DCL érték** (*alacsony pontszám*).
- Ha egy **támadás** jön, a szemüvegek „összezavarodnak” rajta, nem illeszkedik a megtanult geometriába → **nagy a DCL érték** (*magas anomáliapontszám*)!

### D. SZAKMAI MAGYARÁZAT
A **NeuTraL AD** (*Neural Transformation Learning for Deep Anomaly Detection*, Qiu et al., ICML 2021) közösen tanít egy enkódert $f_\theta: \mathbb{R}^d \to \mathbb{R}^{d_z}$ és $K$ darab tanulható neurális transzformációt $T_1, \dots, T_K$ (jellemzően multiplikatív maszk vagy additív/residual MLP formában), amelyek $x_k = T_k(x)$ nézeteket hoznak létre.
- **Hasonlósági mag (kernel):**
  $$h(a, b) = \exp\!\left(\frac{\text{sim}(f_\theta(a), f_\theta(b))}{\tau}\right)$$
  ahol $\text{sim}(u, v) = \frac{u^\top v}{\|u\|_2 \|v\|_2}$ a koszinusz-hasonlóság, és **$\tau > 0$** a **hőmérséklet-hiperparaméter** (*temperature*; kisebb $\tau$ élesebb, nagyobb $\tau$ lágyabb eloszlást ad).
- **Deterministic Contrastive Loss (DCL) és anomáliapontszám:**
  $$S_{\text{NeuTraL}}(x) = \mathcal{L}_{\text{DCL}}(x) = -\sum_{k=1}^{K}\log\frac{h(x_k, x)}{h(x_k, x) + \sum_{l \neq k} h(x_k, x_l)}$$
- **Miért különleges a DCL?**
  1. **Nincs szükség negatív batch-mintákra:** minden kontraszt egyetlen minta $x$ eredeti és $K$ transzformált nézete között történik → teljesen független a batch-mérettől!
  2. **Egységes tanítás és pontozás:** ugyanaz a függvény a tanítási veszteség ÉS a tesztidejű determinisztikus anomáliapontszám.
  3. **Összeomlás elkerülése:** a nevező $\sum_{l \neq k} h(x_k, x_l)$ tagja taszítja egymástól a különböző transzformációkat, így nem tudnak mind konstans vagy identikus leképezéssé összeomlani.

### E. MIT MONDJAK EL?
„A B modellünk a NeuTraL AD, egy ICML 2021-es módszer, amely kifejezetten táblázatos és nem-képi adatokra született. Mivel hálózati flow-knál nem tudunk kézi kép-augmentációkat — például elforgatást — használni, a modell maga tanul meg K darab neurális transzformációt. A kontrasztív DCL veszteség azt kényszeríti ki, hogy minden nézet maradjon közel az eredeti mintához, ugyanakkor a különböző nézetek térjenek el egymástól. Nagy előnye, hogy egyetlen mintán belül számol, nem igényel negatív batch-et, és maga a DCL érték közvetlenül adja a determinisztikus anomáliapontszámot. Jelölésbeli pontosságként: a képletben szereplő tau a hőmérséklet-paraméter, a riasztási küszöbünket pedig következetesen gammával jelöljük.”

### F. MIÉRT FONTOS EZ A PROJEKTBEN?
Ez biztosítja a valódi módszertani kontrasztot a Masked DAE-val szemben: rekonstrukciós hiba helyett tanult transzformációs invarianciával detektál.

### G. VÁRHATÓ TANÁRI KÉRDÉSEK
- **K:** *Honnan tudjátok, hogy a K transzformáció nem esik össze egyetlen triviális leképezésbe?*
  **V:** Pontosan a DCL nevezőjében lévő $\sum_{l \neq k} h(x_k, x_l)$ taszító tag akadályozza meg: ha két nézet azonos lenne, a hasonlóságuk nagy lenne, a tört értéke csökkenne, a negatív logaritmus pedig nagy büntetést adna.
- **K:** *Mit csinál a $\tau$ (tau) paraméter?*
  **V:** A $\tau > 0$ hőmérséklet a koszinusz-hasonlóság élességét szabályozza az exponenciális függvényben — ez belső modell-hiperparaméter, nem azonos a $\gamma$ riasztási küszöbbel.
- **K:** *Hány transzformációt ($K$) érdemes használni?*
  **V:** Az eredeti cikk táblázatos adatokon tipikusan $K \in [7, 15]$ körüli értékeket használ; a 2. félévben a validációs stabilitás és CPU-költség alapján rögzítjük (pl. $K = 7$ vagy $11$).

### H. MIT NE MONDJAK?
- **SOHA** ne keverd össze $\tau$-t (hőmérséklet) és $\gamma$-t (riasztási küszöb)!
- Ne mondd, hogy a NeuTraL AD „biztosan pontosabb” lesz, mint a Masked DAE.

### I. ÖNELLENŐRZÉS
1. Mi a két erőhatás a DCL képletben (számláló vs nevező)?
2. Miért nincs szükség negatív batch-mintákra a NeuTraL AD-nál?
3. Mi a különbség $\tau$ és $\gamma$ között?

### J. ÁTVEZETÉS
„Most, hogy mindkét SSL modell működését láttuk, tegyük őket egymás mellé egy áttekinthető összehasonlító táblázatban.”

---

## 08. fejezet — A két SSL-modell összehasonlítása (`08 A két modell összehasonlítása`)

### A. MIT LÁT A KÖZÖNSÉG?
Egy 5 soros, tiszta összehasonlító táblázatot (**Tanulási elv**, **Anomáliapontszám**, **Erősség**, **Korlát**, **Számítási igény**) a Masked DAE és a NeuTraL AD között, alatta egy sárga kiemelő dobozzal (**Tudományos semlegesség:** nincs előre kihirdetett győztes — a rangsort a 2. féléves CIC-IDS2017 mérések döntik el).

### B. MIT KELL MEGÉRTENEM?
1. Mindkét modellnek van egyértelmű **erőssége** ÉS **korlátja**.
2. Miért tilos előre győztest hirdetni (mert még nem mértük meg a CIC-IDS2017-en!).
3. Mely támadástípusoknál lehet érdekes a különbség közöttük (hipotézisként, nem tényként!).

### C. MAGYARÁZAT KEZDŐKNEK
Olyan, mint két különböző stílusú detektív:
- **Masked DAE** = aprólékos könyvelő. Oszlopról oszlopra ellenőrzi, stimmelnek-e a számok, és rögtön rámutat: *„nézd, ez az 5 szám gyanús!”*. Gyors, könnyű elmagyarázni, de érzékeny arra, hogyan skáláztuk a számokat.
- **NeuTraL AD** = összkép-elemző. Saját szűrőkön át nézi az egész kapcsolatot egyszerre, és észreveszi, ha a kapcsolat belső szerkezete „idegen”. Nem ad automatikusan oszlop-listát, és picit többet számol, de nem függ kézi trükköktől.

Hogy melyikük talál több támadást a CIC-IDS2017-en? Nem tippelünk — **a 2. féléves mérés fogja megmutatni!**

### D. SZAKMAI MAGYARÁZAT
A táblázat két eltérő SSL-paradigma (*rekonstrukció* vs *tanult transzformációs kontraszt*) tervezési kompromisszumait (*trade-offs*) állítja szembe:
- **Masked DAE:** alacsony számítási költség ($O(1)$ előrefuttatás mintánként), közvetlen feature-szintű reziduum-magyarázat, de érzékeny a skálázásra és a bottleneck dimenziójára.
- **NeuTraL AD:** közepes költség ($K+1$ enkóder-előrefuttatás mintánként, mini-batch-csel CPU-n is kezelhető), nincs kézi augmentáció, viszont globális skalár pontszámot ad (nincs natív oszlop-reziduum) és figyelni kell a transzformáció-diverzitásra.
- **Tudományos semlegesség:** az irodalomban (pl. ADBench, Han et al., NeurIPS 2022) sincs univerzálisan minden táblázatos adathalmazon győztes AD-modell; ezért csak empirikus mérés dönthet.

### E. MIT MONDJAK EL?
„Itt egymás mellé tettük a két választott SSL modellt öt szempont alapján. A Masked DAE nagy erőssége az egyszerűsége, a kis számítási igénye és az, hogy közvetlenül megadja a top-5 leginkább eltérő oszlopot. A NeuTraL AD ereje, hogy nem igényel kézi augmentációt, és egyetlen mintán belül kontrasztív módon vizsgálja a szerkezetet, viszont globális pontszámot ad és K+1 ágat futtat. Nagyon fontos szakmai alapelvünk, hogy nem hirdetünk előre győztest: a két modell rangsorát — akár támadáscsaládonként eltérő erősségekkel — a 2. féléves CIC-IDS2017 mérések fogják eldönteni.”

### F. MIÉRT FONTOS EZ A PROJEKTBEN?
A tudományos hitelesség egyik legfontosabb jele: elismered mindkét modell korlátait, és nem állítasz olyat, amit még nem mértél le.

### G. VÁRHATÓ TANÁRI KÉRDÉSEK
- **K:** *Miért nem egy 2024-es Transformer modellt (pl. NPT-AD) választottatok?*
  **V:** A `docs/research-review.md`-ben ezt is megvizsgáltuk: az NPT-AD minták közötti figyelemmechanizmusa (*cross-sample attention*) túl nagy memória- és számítási igényű lenne a CIC-IDS2017 millió sorára átlagos hardveren (`NFR-04`). A 2024-es **MCM** (Masked Cell Modeling) modellt viszont dokumentált, opcionális 2. féléves SSL bővítésként tartjuk nyilván.
- **K:** *Hogyan kap majd az elemző magyarázatot a NeuTraL AD riasztásaihoz, ha az csak egy globális számot ad?*
  **V:** Az 1. féléves terv őszintén jelzi, hogy a natív top-5 oszlopmagyarázat a Masked DAE erőssége; a NeuTraL AD riasztásainál az eredeti flow fő jellemzői és a két modell pontszámának összevetése jelenik meg a felületen.

### H. MIT NE MONDJAK?
- Soha ne mondd, hogy „a NeuTraL AD modernebb, ezért jobb lesz” vagy „a Masked DAE csak egyszerű baseline”. Mindkettő egyenrangú SSL-modell!

### I. ÖNELLENŐRZÉS
1. Mondj 1–1 erősséget és 1–1 korlátot mindkét modellhez!
2. Miért nem hirdetünk előre győztest?

### J. ÁTVEZETÉS
„A legjobb modell is csak annyit ér, amennyit a rábízott adat: nézzük meg a CIC-IDS2017 adathalmazt és az adatfeldolgozási lépéseket.”

---

## 09. fejezet — CIC-IDS2017 és adatfeldolgozás (`09 CIC-IDS2017 és adatfeldolgozás`)

### A. MIT LÁT A KÖZÖNSÉG?
Két kártyát:
- Bal oldalon (**Adathalmaz és hálózati flow**): a jóváhagyott CIC-IDS2017 5 napja (~2,83M flow, 80+ oszlop), hétfő tisztán `BENIGN`, kedd–péntek +14 támadáscsalád, és mi az a hálózati flow.
- Jobb oldalon (**Adatminőségi hibák és tisztítás**, sárga figyelmeztető tónussal): Engelen (2021) és Liu (2022) által feltárt >25%-os TCP `FIN` appendix és címkezaj, az Engelen-kiadás javaslata (*még nem külön jóváhagyott*), tiltott azonosítók, `Inf → NaN`, `RobustScaler` csak `train_normal`-on.

### B. MIT KELL MEGÉRTENEM?
1. Mi az a **hálózati flow** (nem egyes csomagok, hanem egy teljes kapcsolat összesített statisztikája).
2. Mi a híres **Engelen (2021) / Liu (2022) probléma** az eredeti CIC-IDS2017 CSV-kben (>25% csonka TCP `FIN` töredék + hibás címkék).
3. Miért **tilos** az IP-címet, `Flow ID`-t és `Timestamp`-et a modellnek odaadni (**adatszivárgás**!).
4. Miért **`RobustScaler`**-t használunk (medián és IQR alapú, nem borítják fel az extrém kiugró értékek).

### C. MAGYARÁZAT KEZDŐKNEK
Mi az a **flow**? Olyan, mint egy **telefonszámla-tétel**: nem hallod a beszélgetés szövegét, csak annyit látsz egy sorban, hogy *meddig tartott (`Duration`), hány mondat ment oda-vissza (`Fwd/Bwd Packets`), milyen gyorsan (`Bytes/s`), és hogyan zárult (`TCP Flags`)*. Egy ilyen sor 1 flow, és a CIC-IDS2017-ben 5 munkanap alatt kb. 2,83 millió ilyen sor van.

Mi a gond az eredeti CIC-IDS2017 fájlokkal? Két független kutatócsoport (Engelen 2021, Liu 2022) kiderítette, hogy az adatot kinyerő program (*CICFlowMeter*) hibásan vágta el a TCP kapcsolatok végét, ezért a sorok több mint negyede csonka, 2 csomagos „farkinca” (*TCP FIN appendix*), és sok címke is elcsúszott! Ezért javasoljuk a javított **Engelen-kiadást**, és minden betöltéskor automatikus minőségjelentést készítünk.

És miért dobjuk ki az IP-címet meg az időpontot? Mert a CIC-IDS2017 laborban készült, ahol **kedden délelőtt 10-kor mindig ugyanarról az egy IP-címről indították a támadást**! Ha bent hagynánk az IP-t vagy az órát, a modell nem hálózati viselkedést tanulna, hanem egyszerűen „puskázna” az óráról!

### D. SZAKMAI MAGYARÁZAT
- **CIC-IDS2017** (Sharafaldin et al., 2018): 5 munkanap, ~2,83M flow rekord, ~78–80+ numerikus flow-statisztika, hétfő 100% `BENIGN`, kedd–péntek 14 támadáscsalád (DoS/DDoS, PortScan, Brute Force, Web Attack, Bot, Infiltration, Heartbleed stb.).
- **Adatminőségi audit (`ADR-002`):** Engelen et al. (2021) és Liu et al. (2022) dokumentálta a CICFlowMeter hibáit (>25% TCP `FIN` appendix töredék, `Infinity`/`NaN` értékek a `Flow Bytes/s` és `Flow Packets/s` oszlopokban, névbeli whitespace-ek, duplikátumok). **Státusz:** a CIC-IDS2017 jóváhagyott; az Engelen-javított kiadás **javasolt** (külön jóváhagyás még nincs).
- **Tisztítási szabályok (`FR-04`–`FR-08`):**
  1. Tiltott oszlopok eltávolítása: `Flow ID`, `Source IP`, `Destination IP`, `Timestamp`, `Label`.
  2. `±Inf → NaN`, konstans/teljesen üres oszlopok szűrése, medián imputálás (`fit` csak `train_normal`-on).
  3. **`RobustScaler`** (medián és interkvartilis terjedelem — IQR — alapján skáláz, ellenáll a hálózati forgalom vastag farkú kiugró értékeinek), szigorúan csak `train_normal`-on illesztve (`fit`), majd `transform` a `val_normal`-on és `test`-en.

### E. MIT MONDJAK EL?
„A jóváhagyott adathalmazunk a CIC-IDS2017, amely öt munkanap alatt körülbelül 2,83 millió hálózati flow-t tartalmaz — egy flow egy teljes kapcsolat statisztikai összefoglalása, például időtartam, csomagszám és bájtráta. A hétfői nap tisztán normális forgalom, keddtől péntekig pedig 14 támadáscsalád is szerepel. Fontos szakmai szempont, hogy Engelen (2021) és Liu (2022) kimutatta: az eredeti CSV-kben a sorok több mint negyede hibás TCP-töredék és címkezaj. Ezért javasoljuk a javított Engelen-kiadás használatát — hangsúlyozva, hogy erre még nincs külön jóváhagyás. Minden futásnál kidobjuk az azonosítókat, például az IP-címet és az időbélyeget, kezeljük a végtelen értékeket, a RobustScalert pedig szigorúan csak a tanító normál halmazon illesztjük.”

### F. MIÉRT FONTOS EZ A PROJEKTBEN?
Sok kutatás és hallgatói projekt ott bukik el, hogy vakon letölti a CIC-IDS2017-et és IP/időbélyeg szivárgással kap 99,9%-ot. Az Engelen/Liu hivatkozás és a szivárgásvédelem azonnal megmutatja a szakmai igényességet.

### G. VÁRHATÓ TANÁRI KÉRDÉSEK
- **K:** *A >25%-os hiba saját mérésetek?*
  **V:** Nem — ez Engelen et al. (2021) és Liu et al. (2022) lektorált szakirodalmi megállapítása; a mi 2. féléves `M1` adatminőségi riportunk fogja a saját letöltött fájljainkon konkrétan megszámolni.
- **K:** *Miért `RobustScaler` és nem `StandardScaler`?*
  **V:** A hálózati flow-jellemzők (pl. `Flow Bytes/s`) erősen ferde eloszlásúak extrém kiugró értékekkel; a `StandardScaler` átlaga és szórása ilyenkor eltorzul, míg a `RobustScaler` mediánnal és IQR-rel stabil marad.
- **K:** *És mi lesz a portszámokkal (`Destination Port`)?*
  **V:** A `Destination Port` kategorikus/szolgáltatás-azonosító jellegű, ezért a 2. féléves előfeldolgozásban explicit dokumentáljuk a kezelését (alapértelmezettként nem nyers folytonos számként kezeljük, elkerülve a hamis numerikus sorrendet).

### H. MIT NE MONDJAK?
- Ne állítsd, hogy a >25% saját mérésed!
- Ne mondd, hogy az Engelen-kiadás már hivatalosan jóváhagyott — mindig mondd: **javasoljuk**.
- Ne mondj kitalált CIC-IDS2017 sor- vagy támadás-eredményeket!

### I. ÖNELLENŐRZÉS
1. Mit nevezünk hálózati flow-nak?
2. Miért tilos a `Timestamp` és az IP-cím a bemeneti jellemzők között?
3. Miért `RobustScaler`-t választottunk?

### J. ÁTVEZETÉS
„Ha a tisztított adaton a modell kiszámolt egy folytonos anomáliapontszámot, hogyan lesz ebből konkrét riasztási döntés?”

---

## 10. fejezet — Anomáliapontszám és validációs $\gamma$ küszöb (`10 Anomáliapontszám és küszöbérték`)

### A. MIT LÁT A KÖZÖNSÉG?
Felül egy 5 lépéses vízszintes folyamatábrát (**Flow x → Pontszám S → val_normal → Küszöb γ → Riasztás**).
Alatta két kártyát:
- Bal oldalon (**Pontszám és döntés**): nagyobb $S(x)$ = erősebb eltérés; riasztás pontosan akkor, ha $S(x) \ge \gamma$; validációs cél-FPR $\alpha \in \{0{,}5\%,\ 1\%,\ 5\%\}$.
- Jobb oldalon (**Miért tilos `test`-en hangolni?**, sárga kártyán): `test`-alapú küszöb = *threshold leakage*; torzítja a mérést; a `train_normal` túlilleszkedhet → ezért kell független `val_normal`.

### B. MIT KELL MEGÉRTENEM?
1. A modell nem „IGEN/NEM”-et ad vissza, hanem egy **folytonos számot** ($S(x)$ — anomáliapontszám).
2. A **$\gamma$ (gamma)** egy választóvonal: minden, ami $\gamma$-nál nagyobb vagy egyenlő, **riasztás**.
3. Hogyan választjuk meg $\gamma$-t: a **`val_normal`** (tiszta, korábban nem látott normál kapcsolatok) $(1-\alpha)$-kvantiliséből!
4. Miért tilos ehhez akár a `test`-et (*threshold leakage*), akár a `train_normal`-t (*túlilleszkedés*) használni.

### C. MAGYARÁZAT KEZDŐKNEK
Képzeld el, hogy egy lázmérő (**a modell**) megméri minden belépő ember testhőmérsékletét (**$S(x)$ pontszám**). A lázmérő csak egy számot ír ki — **neked kell eldöntened**, hány foktól mondod, hogy valaki lázas (**ez a $\gamma$ küszöb**)!

Hogyan állítod be a küszöböt tisztességesen?
- **Rossz 1 (`test`-en hangolni):** megnézed a betegeket a vizsgán, és pont közéjük húzod a vonalat. Ez olyan, mintha a vizsgázó megnézné a javítókulcsot vizsga közben (*threshold leakage*)! Élesben úgysem tudod előre, kik a betegek.
- **Rossz 2 (`train_normal`-on hangolni):** azokon a pontokon húzod meg a vonalat, amiket a modell már kívülről bemagolt — ott mesterségesen túl alacsonyak a pontszámok, így a küszöb túl alacsonyra kerül, és élesben rengeteg téves riasztás lesz.
- **Helyes (`val_normal`-on hangolni):** veszel egy **külön, friss, biztosan egészséges** csoportot (`val_normal`), és úgy állítod be $\gamma$-t, hogy az ő pontszámaiknak pont csak **$\alpha = 1\%$-a** essen a vonal fölé! (Matematikailag ez a 99. percentilis, vagyis a $(1-\alpha)$-kvantilis.)

### D. SZAKMAI MAGYARÁZAT
- **Döntési szabály:**
  $$\hat{y}(x) = \mathbb{I}\!\left[S(x) \ge \gamma\right]$$
- **Kalibráció (`ADR-004`):** adott validációs cél-FPR $\alpha \in \{0{,}005,\ 0{,}01,\ 0{,}05\}$ esetén a küszöb kizárólag a `val_normal` pontszámaiból számított empirikus kvantilis:
  $$\gamma(\alpha) = \text{Quantile}_{1-\alpha}\!\left(\{S(x) : x \in \mathcal{D}_{\text{val\_normal}}\}\right)$$
- **Kanonikus jelölés (egész repóban egységes):**
  - $\gamma$ = validációs riasztási küszöb,
  - $\alpha$ = validációs cél-FPR (*target FPR*),
  - $\tau > 0$ = kizárólag a NeuTraL AD kontrasztív hőmérséklete.
- **Drift-figyelés:** ha a kedd–pénteki normál forgalom eloszlása eltér a hétfőitől (*distribution shift*), akkor a teszten **ténylegesen mért FPR** eltérhet a validációs $\alpha$-tól — ezért mindkettőt (cél-FPR és tényleges teszt FPR) **külön** riportáljuk!

### E. MIT MONDJAK EL?
„Mindkét SSL modell egy folytonos anomáliapontszámot, S(x)-et ad minden hálózati flow-ra: minél nagyobb ez a szám, annál jobban eltér a kapcsolat a tanult normál forgalomtól. Ahhoz, hogy ebből konkrét riasztás legyen, egy gamma küszöbre van szükség: riasztunk, ha S(x) legalább gamma. Ezt a küszöböt kizárólag egy független normál validációs halmazon, a val_normal kvantilisével állítjuk be, például 0,5%, 1% vagy 5%-os cél tévesriasztási arányra. A teszthalmazon tilos küszöböt hangolni, mert az küszöb-szivárgást okozna, és a tanítóhalmazt sem használhatjuk erre, mert ott a modell túlilleszkedhet.”

### F. MIÉRT FONTOS EZ A PROJEKTBEN?
Az anomáliadetektálási tanulmányok egyik leggyakoribb módszertani hibája a teszthalmazon kiválasztott „legjobb F1 küszöb” (ami élesben nem létezik). A `val_normal` alapú $\gamma$ kalibráció garantálja, hogy a mi kísérletünk életszerű és szakmailag védhető marad.

### G. VÁRHATÓ TANÁRI KÉRDÉSEK
- **K:** *Mi van, ha a teszten a tényleges tévesriasztási arány 4% lesz, miközben 1%-ra kalibráltátok?*
  **V:** Ez pontosan a napok közötti eloszláseltolódás (*drift*) fontos jele! Nem csalunk utólagos újrakalibrálással a teszten, hanem őszintén külön riportáljuk a validációs cél-FPR-t ($\alpha$) és a teszten ténylegesen mért FPR-t.
- **K:** *Hogyan választjátok ki, hogy a 0,5%, 1% vagy 5% közül melyiket használja az elemző?*
  **V:** A kísérleti riport mindhárom üzemi pontot bemutatja, a tervezett Streamlit felületen pedig az elemző választhat a validált üzemi pontok közül.

### H. MIT NE MONDJAK?
- Ne találj ki konkrét $\gamma$ küszöbszámot a CIC-IDS2017-re!
- Ne keverd össze $\gamma$-t és $\tau$-t!

### I. ÖNELLENŐRZÉS
1. Miért kell a külön `val_normal` halmaz, miért nem elég a `train_normal` és a `test`?
2. Mit jelent a `threshold leakage` kifejezés?
3. Mit csinálunk, ha a teszt FPR eltér a validációs $\alpha$-tól?

### J. ÁTVEZETÉS
„Lássuk most a teljes adatfelosztási protokollt és azt, milyen metrikákkal mérjük a modellek teljesítményét.”

---

## 11. fejezet — Kiértékelési és tesztelési stratégia (`11 Kiértékelési és tesztelési stratégia`)

### A. MIT LÁT A KÖZÖNSÉG?
Két kártyát:
- Bal oldalon (**Szivárgásmentes felosztás**): `train_normal` (csak hétfői `BENIGN` + scaler fit), `val_normal` (független `BENIGN` csak $\gamma$-hoz), `test` (kedd–péntek `BENIGN` + támadások), és **LOAFO** (*Leave-One-Attack-Family-Out*).
- Jobb oldalon (**Kiegyensúlyozatlan metrikák**): **Average Precision (AP)** *(külön a trapezoid PR-AUC-tól)*, **AUROC**, **Precision / Recall**, **TPR($\gamma$)** vs **ROC TPR@FPR**, **Cél-FPR ($\alpha$)** vs **mért teszt FPR**, és **Accuracy tiltva** fő metrikaként.

### B. MIT KELL MEGÉRTENEM?
1. Miért **tiltott az Accuracy** (*pontosság*) fő metrikaként ritka támadásoknál.
2. Mi a **Precision**, a **Recall (TPR)**, az **AUROC** és az **Average Precision (AP)**.
3. Mi a különbség az **Average Precision (AP)** és a **trapezoid PR-AUC** között (Davis & Goadrich, 2006).
4. Mi a különbség a **`TPR(γ)`** és a **ROC-alapú `TPR@FPR`** között.
5. Mit jelent a **LOAFO** és miért futtatunk több seeddel (`42, 43, 44`).

### C. MAGYARÁZAT KEZDŐKNEK
Miért hazudik az **Accuracy**? Képzelj el 1000 hálózati kapcsolatot, amiből 990 normális és 10 támadás. Ha írok egy „buta” programot, ami **mindenre azt mondja: normális (0 riasztás)**, akkor 1000-ből 990-szer eltalálta → **99% Accuracy**, miközben egyetlen támadást sem fogott meg! Ezért tilos az Accuracy-t fő mutatónak használni.

Helyette két olyan számot nézünk, amit mindenki ért:
- **Recall (visszahívás / TPR):** a valódi támadások hány százalékát kaptuk el? (*10-ből 8-at → 80%*).
- **Precision (precizitás):** a riasztásaink hány százaléka volt tényleg támadás? (*Ha 10 riasztásból 8 valódi támadás és 2 téves riasztás → 80%*).

Ha az összes lehetséges küszöböt végignézzük:
- **AUROC:** mennyire jól teszi a modell a támadásokat a normál forgalom elé a rangsorban (0,5 = pénzfeldobás, 1,0 = tökéletes).
- **Average Precision (AP):** ugyanilyen összesítő mutató, de kifejezetten a ritka támadásokra érzékeny!

És mi az a **LOAFO** (*Leave-One-Attack-Family-Out*)? Ellenőrizzük, hogy minden egyes támadáscsalád teljesen „újoncként” (zero-day) kerüljön a modell elé — a modell a tanítás során egyetlen támadást sem látott, és minden támadáscsaládra külön is megmérjük, hogyan teljesít!

### D. SZAKMAI MAGYARÁZAT
- **Adatfelosztás (`ADR-004`):**
  - `train_normal`: hétfői `BENIGN` (pl. 80%) — modelltanítás + scaler/imputáló `fit`.
  - `val_normal`: hétfői `BENIGN` maradék (pl. 20%, időrendi vagy blokkolt vágással) — kizárólag $\gamma(\alpha)$ kalibrálásra.
  - `test`: kedd–péntek összesített és naponként/támadáscsaládonként bontott `BENIGN` + támadások — kizárólag végső kiértékelésre.
  - **LOAFO:** minden támadáscsalád külön-külön értékelve teljesen ismeretlen (*unseen*) fenyegetésként (zero-day szimuláció), hogy a nagy tömegű DoS ne fedje el a kis mintaszámú Web/Infiltration/Heartbleed eredményeket.
- **AP vs trapezoid PR-AUC (Davis & Goadrich, 2006):** a `scikit-learn` `average_precision_score` lépcsős (*step-function*) összegzést számol:
  $$\text{AP} = \sum_{n} (R_n - R_{n-1}) P_n$$
  míg a lineáris interpolációval számolt trapezoid `auc(recall, precision)` **túlbecsülheti** a teljesítményt ritka pozitív osztályoknál. Ezért nálunk az **AP** az elsődleges PR-metrika, és sosem keverjük össze a trapezoid PR-AUC-val!
- **`TPR(γ)` vs ROC `TPR@FPR`:**
  - `TPR(γ)`: a `val_normal`-ból hozott, éles $\gamma$ küszöbnél a teszten mért valódi találati arány (együtt a tényleges teszt FPR-rel — ez mutatja az üzemi viselkedést drift mellett is!).
  - ROC `TPR@FPR`: utólagos, rögzített teszt-FPR mellett mért ideális rangsorolási mutató (hasznos modell-összevetésre, de **nem** keverendő össze az éles kalibrált teljesítménnyel!).
- **Több-seedes futtatás:** legalább 3 seed (`42, 43, 44`), riportálás `átlag ± szórás` alakban.

### E. MIT MONDJAK EL?
„A kiértékelési stratégiánk alapja a szigorú háromosztatú felosztás: a tanítás és a skálázás kizárólag a hétfői normál forgalom tanító részén zajlik, a gamma küszöböt a független val_normal adja, a kedd–pénteki támadásos napokat pedig csak a végső teszten érintjük. Ezen felül támadáscsaládonkénti és LOAFO bontásban is mérünk, hogy a ritka támadásokat ne fedje el a nagy volumenű DoS. Metrikaként az Average Precisiont, az AUROC-t és a Precision/Recall értékeket használjuk; az Accuracy-t fő metrikaként kizártuk a súlyos osztály-egyensúlytalanság miatt. Tudományos pontosságból külön kezeljük az AP-t és a trapezoid PR-AUC-t, valamint a kalibrált TPR(gamma) értéket és a ROC-alapú TPR@FPR-t, minden futást pedig legalább három seeddel átlag és szórás formájában riportálunk.”

### F. MIÉRT FONTOS EZ A PROJEKTBEN?
Ez a dia védi meg a projektet a legkeményebb szakmai kritikáktól — pontosan ezeket a hibákat (Accuracy, AP vs PR-AUC keverése, threshold leakage, egyetlen seed) szokták a bírálók kiszúrni.

### G. VÁRHATÓ TANÁRI KÉRDÉSEK
- **K:** *Mi a különbség az AP és a PR-AUC között?*
  **V:** Az AP lépcsős súlyozott összeg, míg a trapezoid PR-AUC lineárisan interpolál a PR-görbe pontjai között, ami kiegyensúlyozatlan adatnál optimistán torzíthat (Davis & Goadrich, 2006). Ezért az AP az elsődleges metrikánk.
- **K:** *Ha csak 11 Heartbleed rekord van a CIC-IDS2017-ben, megbízható-e rajta az AP?*
  **V:** Nagyon jó kérdés: kis elemszámú támadáscsaládoknál mindig feltüntetjük a pontos mintaszámot ($N_{\text{attack}}$), hogy a magas szórás átlátható legyen, és az aggregált mellett családonként is riportálunk.
- **K:** *A szintetikus POC-ban már vannak metrikák — bemutatjátok azokat?*
  **V:** A `poc/ssl_smoke.py` csak szintetikus füstteszt a kód-invariánsok ellenőrzésére, semmiképp sem CIC-IDS2017 eredmény, ezért tudatosan nem mutatjuk be benchmark-eredményként.

### H. MIT NE MONDJAK?
- Soha ne mondd, hogy az AP és a PR-AUC „ugyanaz”.
- Soha ne idézd a szintetikus POC számait CIC-eredményként!

### I. ÖNELLENŐRZÉS
1. Miért tilos az Accuracy fő metrikaként?
2. Mi a különbség a `TPR(γ)` és a ROC `TPR@FPR` között?
3. Mit véd ki a LOAFO bontás?

### J. ÁTVEZETÉS
„Lássuk, hogyan épül fel mindez egy letisztult, moduláris szoftver-architektúrában.”

---

## 12. fejezet — Rendszerarchitektúra (`12 Rendszerarchitektúra`)

### A. MIT LÁT A KÖZÖNSÉG?
Felül egy 5 dobozos vízszintes adatáramlási diagramot (**Dataset → Preprocessing → SSL Models → Evaluation → User Interface**).
Alatta egyetlen tiszta összefoglaló kártyát, amely 4 sorban megnevezi az egyes modulok felelősségét.

### B. MIT KELL MEGÉRTENEM?
1. A 5 modul sorrendje és pontos felelőssége (egyirányú adatfolyam, tiszta interfészek).
2. Miért jó a moduláris felépítés: mindkét SSL modell **pontosan ugyanazt** a tisztított adatot és kiértékelést kapja → garantáltan fair az összehasonlítás!
3. A végén **passzív felhasználói felület** van, nem hálózati vezérlő / blokkoló modul.

### C. MAGYARÁZAT KEZDŐKNEK
Képzelj el egy gyári futószalagot 5 külön állomással:
1. **Dataset (Raktár):** beolvassa a nyers adatot és ellenőrzi, nem hiányzik-e belőle valami.
2. **Preprocessing (Mosoda):** megtisztítja a hibáktól, kidobja az IP-t/időbélyeget, egységes skálára hozza, és elmenti gyors formátumba (*Parquet*).
3. **SSL Models (Két műhely):** ugyanazt a tiszta anyagot megkapja a Masked DAE és a NeuTraL AD is, egymástól elkülönítve.
4. **Evaluation (Minőségellenőr):** mindkét modellt ugyanazzal a mércével ($\gamma$, AP, AUROC, LOAFO) méri le.
5. **User Interface (Kijelző):** megmutatja az eredményeket és a gyanús kapcsolatokat az elemzőnek.

Ha bármelyik állomáson javítani kell valamit, nem kell szétszedni a többi négyet!

### D. SZAKMAI MAGYARÁZAT
Az 5 rétegű, rétegenként függetlenül tesztelhető moduláris architektúra:
1. **Dataset réteg (`data/adapter`):** CIC-IDS2017 CSV/Engelen-CSV beolvasás, sémavalidáció, automatikus adatminőségi riport (sorok, `Inf`/`NaN`, duplikátumok, osztályeloszlás).
2. **Preprocessing réteg (`preprocess/`):** tiltott oszlopok eltávolítása, szivárgásmentes `train_normal / val_normal / test` split + `hard guard`, `RobustScaler` csak `train_normal`-on, mentés oszlopos Parquet + JSON metaadat formátumba.
3. **SSL Models réteg (`models/`):** közös PyTorch interfész (`fit(train_normal)`, `score(X)`) a **Masked DAE** és a **NeuTraL AD** számára, seed-rögzítéssel és elkülönített futás-artefaktokkal (`NFR-02`).
4. **Evaluation réteg (`eval/`):** $\gamma(\alpha)$ kalibrálás `val_normal`-on, AP / AUROC / Precision / Recall / `TPR(γ)` / ROC `TPR@FPR` / LOAFO riportgenerálás.
5. **User Interface réteg (`ui/`):** passzív, 4-füles Streamlit MVP (+ CLI és CSV/JSON export fallback).

### E. MIT MONDJAK EL?
„A 2. féléves rendszert öt tisztán elválasztott modulra bontottuk. A Dataset réteg beolvassa és validálja a CIC-IDS2017 adatot, és minőségi jelentést készít. A Preprocessing réteg végzi a szivárgásmentes tisztítást, skálázást és a gyors Parquet mentést. Ezután egy közös PyTorch futtatón keresztül mindkét SSL modell — a Masked DAE és a NeuTraL AD — pontosan ugyanazt a bemenetet kapja meg. Az Evaluation modul egységesen számolja a validációs gamma küszöböt és a metrikákat, végül a passzív elemzői felület jeleníti meg a gyanús flow-kat és az összehasonlítást.”

### F. MIÉRT FONTOS EZ A PROJEKTBEN?
A moduláris csővezeték egyszerre biztosítja a **fair modell-összehasonlítást** (nem fordulhat elő, hogy az egyik modell más skálázást kapjon) és a **hibatűrést** (ha egy modell futása elszáll, a másik artefaktjai sértetlenek maradnak).

### G. VÁRHATÓ TANÁRI KÉRDÉSEK
- **K:** *Mi történik, ha az egyik modell tanítása elakad vagy memóriahibával leáll?*
  **V:** A `NFR-02` hibaelkülönítés miatt minden modell- és seed-futtatás saját külön könyvtárba ment metaadatokat és pontszámokat, így a másik modell eredményei teljesen sértetlenek maradnak.
- **K:** *Hogyan biztosítjátok, hogy a két modell valóban azonos adatfelosztáson fusson?*
  **V:** A Preprocessing réteg egyszer állítja elő és menti le Parquet-be a splitet + skálázott mátrixokat és azok hash/metaadatait; mindkét modell pontosan ugyanazt az artefaktot olvassa be.

### H. MIT NE MONDJAK?
- Ne rajzolj képzeletbeli mikroszolgáltatásokat, Docker Swarmot vagy Kubernetes-t — ez egy tiszta, kutatói Python csővezeték!
- Ne mondd, hogy az UI „valós idejű hálózati forgalmat blokkol”.

### I. ÖNELLENŐRZÉS
1. Fel tudod sorolni fejből az 5 modul nevét sorrendben?
2. Miért mentjük le a tisztított adatot még a modellek futtatása előtt?

### J. ÁTVEZETÉS
„Nézzük meg, milyen konkrét, kipróbált technológiákkal valósítjuk meg ezt az öt modult.”

---

## 13. fejezet — Technológiai stack (`13 Technológiai stack`)

### A. MIT LÁT A KÖZÖNSÉG?
Egy 7 soros, tömör táblázatot (`Technológia` | `Konkrét szerep a projektben`): Python 3.11+, PyTorch, pandas / Parquet, scikit-learn *(kizárólag előfeldolgozás + metrikák, detektor tiltva)*, Streamlit *(CLI + export tartalék)*, pytest (+ ruff), GitHub *(GitHub Projects javasolt, Trello-csere nyitott)*.

### B. MIT KELL MEGÉRTENEM?
1. Minden egyes eszköz pontos szerepe 1 rövid mondatban.
2. **Kritikus részlet:** a `scikit-learn` nálunk **csak** skálázásra (`RobustScaler`) és metrikákra (`average_precision_score`, `roc_auc_score`) szolgál — **NEM** detektorokra (nincs Isolation Forest, nincs OCSVM)!
3. Miért Parquet a CSV helyett a köztes tárolásra, és miért Streamlit a React/Angular helyett.

### C. MAGYARÁZAT KEZDŐKNEK
- **Python 3.11+:** a gépi tanulás első számú nyelve, minden csomag itt érhető el.
- **PyTorch:** a „műhely”, amiben mindkét neurális hálót (Masked DAE és NeuTraL AD) megépítjük és tanítjuk.
- **pandas + Parquet:** a `pandas` kezeli a táblázatokat (mint egy programozható Excel), a **Parquet** pedig egy szupergyors, tömörített tárolási formátum — több millió sort 5–10-szer gyorsabban olvas be, mint a sima CSV!
- **scikit-learn:** nálunk csak a „mérőszalag és mérleg” (skálázás és metrikaszámítás), nem maguk a modellek.
- **Streamlit:** tiszta Pythonból percek alatt készít böngészős adat-alkalmazást, így az időnket az SSL modellekre fordíthatjuk, nem JavaScript-gombokra.
- **pytest + ruff:** automatikus tesztelés és kódtisztaság-ellenőrzés.
- **GitHub:** közös kódkezelés és verziókövetés.

### D. SZAKMAI MAGYARÁZAT
Az `ADR-005` rögzíti a szándékosan minimalista, felesleges komponensektől (adatbázis-szerver, üzenetsor, külön frontend-framework) mentes stacket:
- **Egységes DL-keretrendszer:** a PyTorch közös tensor-, DataLoader-, seed- és eszközkezelést (CPU/GPU) biztosít mindkét SSL modellhez.
- **Oszlopos tárolás (`pyarrow` / Parquet):** megőrzi a pontos adattípusokat (`float32`), jelentősen csökkenti a RAM- és I/O-terhelést a ~2,83M soros CIC-IDS2017 feldolgozásánál.
- **Szerződéstesztek (`pytest`) és statikus ellenőrzés (`ruff`):** már az 1. féléves minimális POC-ban (`poc/`) 13/13 zöld teszt és 0 `ruff` hiba igazolja a keretrendszer alapelveit.

### E. MIT MONDJAK EL?
„A technológiai stackünket szándékosan letisztultan tartottuk, minden felesleges komponens nélkül. Python 3.11-et és PyTorch-ot használunk mindkét SSL modell egységes megvalósításához, a nagy méretű flow-táblákat pedig pandas és oszlopos Parquet formátummal kezeljük, mert ez nagyságrendekkel gyorsabb a CSV-nél. A scikit-learn csomagot szigorúan csak előfeldolgozásra és metrikák számítására használjuk — klasszikus detektorokat nem hívunk belőle. A passzív elemzői MVP-t Streamlitben építjük meg, CLI és CSV/JSON export tartalékkal, a minőséget pedig pytest szerződéstesztek és ruff ellenőrzi.”

### F. MIÉRT FONTOS EZ A PROJEKTBEN?
Egy jól megválasztott, kis bonyolultságú stack minimalizálja a 2. féléves megvalósítási kockázatot: több idő jut a tudományos mérésekre és kevesebb megy el környezet-konfigurációra.

### G. VÁRHATÓ TANÁRI KÉRDÉSEK
- **K:** *Van-e már futó kódotok ezzel a stackkel?*
  **V:** Igen, a `poc/ssl_smoke.py` egy minimális, szintetikus adaton futó füstteszt PyTorch + NumPy + pytest + ruff alapon, amely a szivárgásvédelmi és determinisztikus pontozási szabályokat ellenőrzi (13/13 zöld teszt, 0 linter hiba) — kifejezetten hangsúlyozva, hogy ez nem CIC-IDS2017 benchmark.
- **K:** *Miért PyTorch, miért nem TensorFlow/Keras?*
  **V:** A NeuTraL AD eredeti kutatói implementációja és a modern táblázatos SSL szakirodalom döntő többsége PyTorch alapú, emellett a transzformációs ágak (`T_1...T_K`) és az egyedi DCL veszteség PyTorch-ban a legtisztábban írható le.

### H. MIT NE MONDJAK?
- Soha ne felejtsd el hozzátenni a `scikit-learn`-nél, hogy **detektorokat NEM használunk belőle**!
- Ne mondd, hogy a Streamlit felület már kész van — a következő dián világosan látszik, hogy tervezett MVP.

### I. ÖNELLENŐRZÉS
1. Miért használunk Parquet-et a CSV helyett a feldolgozott adatokhoz?
2. Mire használjuk és mire TILOS használni a `scikit-learn`-t?

### J. ÁTVEZETÉS
„Nézzük meg, hogyan fog kinézni a tervezett Streamlit felhasználói felület az elemző szemszögéből.”

---

## 14. fejezet — Tervezett felhasználói felület (`14 Tervezett felhasználói felület`)

### A. MIT LÁT A KÖZÖNSÉG?
A diacímen azonnal, félreérthetetlenül ott áll: ***(MVP terv — még nem implementált)***.
Felül egy 5 lépéses folyamatábra (**1. Dataset → 2. Preprocess → 3. Compare → 4. Alerts → CSV / JSON**), alatta pedig egy letisztult, kétoszlopos drótváz (*wireframe*), amely megmutatja a bal oldali beállító panelt (modellválasztás, $\gamma$ küszöb `val_normal`-ból, export gomb) és a jobb oldali riasztási listát szemléltető helykitöltő értékekkel (`#1 score: 4.82`, `#2 score: 3.91`, top eltérő oszlopok, metrikák sora).

### B. MIT KELL MEGÉRTENEM?
1. Ez egy **tervezett UI drótváz (mockup)** — még nincs lefejlesztve, a 2. félév `M5` mérföldkövében készül el.
2. A drótvázban látható számok (`4.82`, `3.91`) **kizárólag szemléltető helykitöltők**, nem valós CIC-IDS2017 eredmények!
3. A 4 képernyő logikája: adatbetöltés és minőségriport → előfeldolgozás és szivárgásellenőrzés → két SSL modell összehasonlítása → gyanús flow-k listázása, magyarázata és exportja.

### C. MAGYARÁZAT KEZDŐKNEK
Mielőtt egy programozó elkezdene weboldalt vagy alkalmazást írni, rajzol egy egyszerű vázlatot (*wireframe*), hogy a megrendelő és a csapat lássa, mi hol lesz a képernyőn.
A mi elemzői felületünk 4 egyszerű fülből áll majd:
1. **Dataset:** kiválasztod az adatot, látod hány sor és milyen minőségű.
2. **Preprocess:** megmutatja, hogy biztosan 0 támadás került a tanítóhalmazba.
3. **Compare:** egymás mellett látod a Masked DAE és a NeuTraL AD mérési görbéit és metrikáit.
4. **Alerts:** kilistázza a $\gamma$ fölötti gyanús kapcsolatokat, megmutatja a legfurcsább oszlopokat (Masked DAE top-5), és egy kattintással letöltheted CSV vagy JSON fájlba.

### D. SZAKMAI MAGYARÁZAT
A passzív Streamlit MVP (`ADR-005`, `FR-15`–`FR-20`, `NFR-05`) elkerüli a nehézsúlyú webes backendet, és közvetlenül a mentett Parquet / JSON kiértékelési artefaktokból dolgozik. Tartalmazza az elemzői munkafolyamat minden lépését (adatminőség-áttekintés, szivárgás-ellenőrzés, modell-összehasonlítás, riasztás-triage és export). Kockázatkezelésként (`ADR-005`) a CLI + CSV/JSON export dokumentált tartalék, ha a 2. félévben időnyomás alakulna ki — de a 4-füles Streamlit MVP az elsődleges cél.

### E. MIT MONDJAK EL?
„Ezen a dián a tervezett passzív Streamlit felhasználói felület drótvázát mutatjuk be — fontos hangsúlyozni, hogy ez még tervezési vázlat, a megvalósítása a 2. féléves M5 mérföldkő feladata, a dobozban látható 4,82-es és 3,91-es értékek pedig csak szemléltető helykitöltők. Az elemző négy egyszerű fülön halad végig: adatbetöltés, előfeldolgozás ellenőrzése, a két SSL modell összehasonlítása, majd a riasztások listája, ahol a gamma küszöb fölötti gyanús flow-kat a leginkább eltérő jellemzőkkel együtt vizsgálhatja és exportálhatja CSV vagy JSON formátumba.”

### F. MIÉRT FONTOS EZ A PROJEKTBEN?
Konkrét, kézzelfogható képet ad a tanárnak arról, milyen használható végterméket fog látni a 2. félév végén — miközben maximálisan őszinte marad a jelenlegi tervezési státuszról.

### G. VÁRHATÓ TANÁRI KÉRDÉSEK
- **K:** *Az elemző a felületen szabadon húzogathat egy csúszkát a küszöbön?*
  **V:** A kiértékelés tisztasága miatt a hivatalos összehasonlítás a `val_normal`-on előre kalibrált $\alpha \in \{0{,}5\%,\ 1\%,\ 5\%\}$ üzemi pontokat mutatja — így elkerüljük, hogy a felületen bárki véletlenül `test`-en hangoljon küszöböt.
- **K:** *Mi történik, ha több százezer riasztás lenne — nem fagy le a Streamlit?*
  **V:** A felület a top-$N$ legmagasabb pontszámú riasztást lapozva/szűrve jeleníti meg a Parquet artefaktból, a teljes lista pedig közvetlenül exportálható.

### H. MIT NE MONDJAK?
- Soha ne hagyd szó nélkül a `4.82` / `3.91` számokat — mindig mondd ki, hogy **szemléltető helykitöltők**, nem valós CIC-eredmény!
- Ne mondd, hogy „így néz ki az elkészült alkalmazásunk”.

### I. ÖNELLENŐRZÉS
1. Mi a 4 fül neve és feladata?
2. Miért fontos külön kimondani, hogy ez tervezett wireframe?

### J. ÁTVEZETÉS
„Lássuk, milyen ütemezésben és mérföldkövek mentén építjük meg mindezt a második félévben.”

---

## 15. fejezet — Második féléves megvalósítási terv (`15 Második féléves megvalósítási terv`)

### A. MIT LÁT A KÖZÖNSÉG?
Felül egy 6 lépéses mérföldkő-láncot (**M1 Adat → M2 Preprocess → M3 Modellek → M4 Mérés → M5 UI MVP → M6 Teszt**).
Alatta két kiegyensúlyozott kártyát:
- Bal oldalon (`M1`–`M3`): CIC adapter + minőségjelentés; tisztítás, split, Parquet; Masked DAE + NeuTraL AD tanítás.
- Jobb oldalon (`M4`–`M6`): $\gamma$ küszöb, AP / AUROC / LOAFO; 4-füles Streamlit MVP + export; tesztek és dokumentáció *(nincs kitalált naptári dátum)*.

### B. MIT KELL MEGÉRTENEM?
1. A 6 mérföldkő (`M1`–`M6`) logikai sorrendje és függőségei (nem lehet `M4` mérés `M2` tiszta split nélkül!).
2. A részletes `05-project-2-roadmap.md` fájlban mindez **16 munkacsomagra (`WP-01`–`WP-16`)** van bontva pontos elfogadási feltételekkel.
3. Miért **nincsenek** pontos 2. féléves naptári dátumok a dián: mert a 2. féléves kurzusnaptár még nem ismert, ezért nem találunk ki hamis határidőket!

### C. MAGYARÁZAT KEZDŐKNEK
Egy nagy projektet nem úgy csinálunk meg, hogy „majd a végén összerakjuk”. Felosztottuk **6 világos ellenőrzőpontra** (mérföldkőre):
1. **M1:** szerezzük be az adatot és vizsgáljuk meg a hibáit.
2. **M2:** tisztítsuk meg szivárgásmentesen és mentsük Parquet-be.
3. **M3:** tanítsuk meg a Masked DAE-t és a NeuTraL AD-t.
4. **M4:** mérjük le őket tisztességesen (AP, AUROC, LOAFO, 3 seed).
5. **M5:** építsük meg a 4-füles Streamlit felületet.
6. **M6:** írjuk meg a záró teszteket és a végső dokumentációt.

Minden lépés végén van egy kézzelfogható eredmény, amin ellenőrizni tudjuk, hogy minden rendben van-e, mielőtt továbblépünk.

### D. SZAKMAI MAGYARÁZAT
A `00-project/05-project-2-roadmap.md` hat szekvenciális mérföldkövet (`M1`–`M6`) bont le `WP-01`–`WP-16` munkacsomagokra (*Work Packages*), mindegyikhez definiált bemenettel, kimenettel és ellenőrizhető elfogadási feltétellel (*Definition of Done*):
- `M1` (`WP-01`–`WP-03`): repó-váz, CIC-IDS2017 adapter, automatikus adatminőségi riport.
- `M2` (`WP-04`–`WP-06`): tisztítás, `train_normal`/`val_normal`/`test` split + `hard guard`, Parquet artefaktok.
- `M3` (`WP-07`–`WP-09`): közös PyTorch futtató, Masked DAE, NeuTraL AD implementáció + multi-seed futás.
- `M4` (`WP-10`–`WP-12`): $\gamma(\alpha)$ kalibrálás, AP/AUROC/LOAFO kiértékelés és összehasonlító riport.
- `M5` (`WP-13`–`WP-14`): 4-füles Streamlit MVP + CSV/JSON export.
- `M6` (`WP-15`–`WP-16`): teljes regressziós `pytest` csomag, záródokumentáció és védési anyag.

A feladatlista kész CSV-import sablonként a `00-project/05-project-2-roadmap.md` (§5–§6) dokumentumban is rendelkezésre áll; az élő PM-tábla (GitHub Projects vagy Trello) létrehozása manuális induló lépés.

### E. MIT MONDJAK EL?
„A második féléves megvalósítást hat logikailag egymásra épülő mérföldkőre osztottuk fel, amelyeket a roadmap dokumentumban 16 konkrét munkacsomagra bontottunk. Az első három mérföldkő az adatelőkészítéstől a tiszta Parquet felosztáson át a két SSL modell tanításáig visz el. A negyedik mérföldkőben elvégezzük a több-seedes, LOAFO-val kiegészített kiértékelést, az ötödikben elkészül a négyfüles Streamlit MVP, végül a hatodik mérföldkőben a teljes tesztelés és záródokumentáció. Tudatosan nem találtunk ki előre 2. féléves naptári dátumokat, a mérföldköveket a következő félév hivatalos órarendjéhez illesztjük majd.”

### F. MIÉRT FONTOS EZ A PROJEKTBEN?
Megmutatja, hogy a csapat képes nagy feladatot ellenőrizhető részekre bontani és reálisan megtervezni a következő félévet.

### G. VÁRHATÓ TANÁRI KÉRDÉSEK
- **K:** *Hol van a legmagasabb időcsúszási kockázat az M1–M6 tervben?*
  **V:** Az `M1`–`M2` adatminőségi tisztításnál (különösen, ha a nyers vs Engelen-kiadást is össze kell vetni) és az `M3` NeuTraL AD hiperparaméter-stabilitásánál. Ezért tettük ezeket a félév elejére, és ezért van a UI-ra dokumentált CLI + export tartalék.
- **K:** *Már él a Trello vagy GitHub Projects táblátok?*
  **V:** A teljes 16-elemes backlog és a CSV-importfájl elkészült a repóban; magát az élő online táblát akkor hozzuk létre, amikor véglegesítjük a Trello vs GitHub Projects kérdést.

### H. MIT NE MONDJAK?
- Ne mondj kitalált 2. féléves dátumokat (pl. „március 15-re kész az M3”)!
- Ne állítsd, hogy az élő PM-tábla már létre van hozva, ha még manuális lépés.

### I. ÖNELLENŐRZÉS
1. El tudod mondani fejből mind a 6 mérföldkövet (`M1`–`M6`)?
2. Hány munkacsomagra (`WP`) bontottátok a 2. féléves munkát?

### J. ÁTVEZETÉS
„Zárásként nézzük meg a legfontosabb szakmai és megvalósítási kockázatokat, a fő hivatkozásainkat és a projekt összefoglalását.”

---

## 16. fejezet — Kockázatok, hivatkozások és összefoglalás (`16 Kockázatok és összefoglalás`)

### A. MIT LÁT A KÖZÖNSÉG?
Két kártyát:
- Bal oldalon (**Fő kockázatok és kezelésük**, sárga kártyán): (1) tudományos / napok közti drift → M2 mérés + külön cél/teszt FPR; (2) adatminőség / CICFlowMeter hibák → Engelen-kiadás javaslata + kötelező minőségriport; (3) CPU/RAM erőforrás-korlát → mini-batch / subset, és az esetleges tartalék modell is **csak SSL** (`MCM` / `SCARF` / `SubTab`).
- Jobb oldalon (**Eredmény, következő lépés és források**, zöld kártyán): a 2. féléves eredmény összefoglalása, az induló következő lépés (`M1` + PM-tábla), valamint az 5 legfontosabb szakirodalmi hivatkozás (a teljes 22 forrásos `docs/references.md`-ből) és a PowerMD dokumentáció linkje (`prmd.atom-forge.eu/docs`).

### B. MIT KELL MEGÉRTENEM?
1. A 3 fő kockázati kategória (**tudományos drift**, **adatminőség**, **erőforrás**) és mindegyikhez a konkrét megelőzési terv.
2. Ha bármelyik SSL modellnél megvalósítási akadály adódna, a tartalék modell is **kizárólag SSL** lehet (`MCM`, `SCARF`, `SubTab`) — soha nem lépünk vissza Isolation Forestre!
3. A fő 5 szakirodalmi név jelentése egy-egy kulcsszóval:
   - **Qiu et al. (2021)** → NeuTraL AD (ICML 2021)
   - **Vincent et al. (2008)** → Denoising Autoencoder (ICML 2008)
   - **Engelen et al. (2021)** → CIC-IDS2017 hibák feltárása és javítása
   - **Sharafaldin et al. (2018)** → eredeti CIC-IDS2017 adathalmaz
   - **Davis & Goadrich (2006)** → AP vs PR-AUC és ROC–PR kapcsolat

### C. MAGYARÁZAT KEZDŐKNEK
Minden komoly mérnöki terv végén őszintén megmondjuk: *„mi romolhat el, és mi a B-tervünk?”*.
1. **Ha kedden más a normális forgalom, mint hétfőn (drift):** nem rejtjük el, hanem külön megmérjük és kiírjuk.
2. **Ha hibásak az eredeti fájlok:** már előre tudunk róla, javasoljuk a javított kiadást, és riportot készítünk.
3. **Ha lassú a gép:** mini-batch-ekkel és rétegzett mintavételezéssel kezeljük, és a tartalék modellünk is önfelügyelt marad.

Végül egy magabiztos, tiszta lezárással összefoglaljuk, mit kapunk a 2. félév végén, és átadjuk a szót a kérdéseknek!

### D. SZAKMAI MAGYARÁZAT
A záródia lezárja a tervezési fázist és a kockázatkezelési mátrixot (`00-project/05-project-2-roadmap.md`):
- **Kovariáns eltolódás (*covariate shift / drift*):** a hétfői és a kedd–pénteki `BENIGN` forgalom eloszláseltérése `M2`-ben számszerűsítve lesz, és a kiértékelés külön mutatja a validációs cél-FPR-t ($\alpha$) és a teszt-FPR-t.
- **SSL-tisztaság megtartása tartaléktervben is:** ha egy modell konvergencia- vagy skálázási akadályba ütközne, a dokumentált tartalékok (`MCM` — Yin et al., ICLR 2024; `SCARF` — Bahri et al., ICLR 2022; `SubTab` — Ucar et al., NeurIPS 2021) szintén 100%-ban SSL-módszerek (`docs/research-review.md`).
- **Hivatkozási alap:** összesen 22 ellenőrzött szakirodalmi hivatkozás a `docs/references.md` fájlban.

### E. MIT MONDJAK EL?
„Zárásként összefoglaltuk a három legfontosabb kockázatunkat és azok kezelését. Tudományos oldalon a napok közötti eloszláseltolódást már az M2 fázisban megmérjük, és külön riportáljuk a cél- és a tényleges teszt FPR-t. Az adatminőségi kockázatot az Engelen-kiadás javaslatával és kötelező minőségjelentéssel, az erőforrás-korlátot pedig mini-batch futtatással kezeljük — és még a tartalék modelljeink is kizárólag önfelügyelt eljárások maradnak. Összefoglalva: az első féléves SSL-architektúra, a szivárgásmentes kiértékelési protokoll és a 16 munkacsomagos 2. féléves terv készen áll a megvalósításra. Köszönöm szépen a figyelmet, szívesen válaszolok minden kérdésre!”

### F. MIÉRT FONTOS EZ A PROJEKTBEN?
Egy jó záródia kerek egésszé fogja össze az egész előadást, megmutatja a szakirodalmi tájékozottságot, és nyugodt, magabiztos alapot ad a Q&A blokkhoz.

### G. VÁRHATÓ TANÁRI KÉRDÉSEK
- **K:** *Mi az egész 1. féléves tervezés legfontosabb garanciája?*
  **V:** Három pillér együtt: (1) kizárólagos SSL-tisztaság (`ADR-003`), (2) szivárgásmentes `val_normal` alapú $\gamma$ küszöb és elválasztott metrikák (`ADR-004`), valamint (3) őszinte, reprodukálható összehasonlítás előre kihirdetett győztes nélkül.
- **K:** *Melyik a legfontosabb cikk a 22 hivatkozásból?*
  **V:** Módszertanilag Qiu et al. (ICML 2021, NeuTraL AD) és Vincent et al. (ICML 2008, DAE); adatminőségben Engelen et al. (2021); kiértékelésben pedig Davis & Goadrich (2006).

### H. MIT NE MONDJAK?
- Ne ígérj előre győztest a két modell közül!
- Ne mondj kitalált 2. féléves naptári dátumot vagy nem létező mért eredményt!
- Ha egy mély részletre nem emlékszel, nyugodtan mondd: *„a pontos implementációs/irodalmi részletet a repóban a `docs/research-review.md` és a `docs/references.md` dokumentumban rögzítettük, utána tudok nézni”* — ez sokkal hitelesebb, mint a tippelgetés!

### I. ÖNELLENŐRZÉS
1. Fel tudod sorolni a 3 fő kockázatot és a hozzájuk tartozó védekezést?
2. Tudod mind az 5 kiemelt hivatkozásról (Qiu, Vincent, Engelen, Sharafaldin, Davis & Goadrich), hogy miért fontos?
3. El tudod mondani 2 mondatban a záró üzenetet úgy, hogy magabiztos és őszinte maradjon?

### J. ÁTVEZETÉS
„Köszönöm a figyelmet! Nyitott vagyok minden kérdésre az SSL-modellekkel, az adathalmazzal, a kiértékeléssel vagy a 2. féléves tervvel kapcsolatban.”
