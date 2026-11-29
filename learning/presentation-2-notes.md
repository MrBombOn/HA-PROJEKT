# Prezentáció 2 — Mobil előadói jegyzetek (16 dia)

> **Használat telefonon:** Nyisd meg közvetlenül a GitHub mobilnézetben, vagy használd a PowerMD Presenter Mode-ot (`00-project/04-presentation-2.md`). Ez a fájl **1:1-ben szinkronizált** a 16 dia `<!-- @note -->` blokkjaival!
>
> **Mélyebb magyarázat nulláról (A–J felkészítő kézikönyv):** [`learning/presentation-2-training.md`](presentation-2-training.md)  
> **45+ tanári Q&A:** [`learning/05-kerdesbank-es-vedesi-trening.md`](05-kerdesbank-es-vedesi-trening.md)

---

## 01. dia — Címdia

- **FŐ MONDAT:** 2026-ST-02 kezdeti technikai javaslat: két kizárólagos önfelügyelt modell összehasonlítása CIC-IDS2017 adaton.
- **MONDD EL:** Köszönj röviden, mondd el a projekt címét és hogy ma a 2. féléves megvalósítás technikai tervét mutatod be. Nézz a hallgatóságra, ne olvass fel!
- **FOGALMAK:** *Önfelügyelt tanulás (SSL)* = címke nélküli adatból önmaga generál tanulófeladatot.
- **FIGYELJ:** Ne állítsd, hogy már kész vagy lemért a 2. féléves alkalmazás.
- **ÁTVEZETÉS:** „Kezdjük azzal, mi változott pontosan az 1. prezentáció óta.”
- **VÁRHATÓ KÉRDÉS:** *Ez már egy lefutott, mért rendszer?* — Nem, ez az 1. féléves kezdeti technikai javaslat; a teljes CIC-IDS2017 kísérlet és a felhasználói felület a 2. félév feladata.

---

## 02. dia — Változások P1 óta

- **FŐ MONDAT:** P1 óta kivezettük az Isolation Forestet, rögzítettük a CIC-IDS2017-et és tiszta SSL-specifikációra álltunk át.
- **MONDD EL:** Tudatosan válaszd szét a két oldalt: bal oldalon a rögzített/jóváhagyott alapok vannak, jobb oldalon a saját technikai javaslataink (pl. a két konkrét SSL modell és az Engelen-kiadás ajánlása).
- **FOGALMAK:** *ADR* = Architecture Decision Record (indokolt döntési napló). *Isolation Forest* = klasszikus fa-alapú detektor, nem SSL.
- **FIGYELJ:** Ne keverd össze: a CIC-IDS2017 jóváhagyott, az Engelen-kiadás javasolt; élő GitHub Projects tábla még nincs.
- **ÁTVEZETÉS:** „Nézzük meg, mit mond pontosan a frissített specifikáció.”
- **VÁRHATÓ KÉRDÉS:** *Miért nem tartottátok meg az Isolation Forestet kontrollként?* — A végleges projektirány kizárólagos SSL-összehasonlítást tűz ki, így két eltérő SSL-paradigmát vetünk össze azonos PyTorch alapon (`ADR-003`).

---

## 03. dia — Aktualizált specifikáció

- **FŐ MONDAT:** Az alkalmazás hálózati flow-kból számol SSL anomáliapontszámot és riasztási listát, szigorúan passzív hatókörben.
- **MONDD EL:** Foglald össze négy szóban: flow be → tisztítás és SSL → pontszám és lista ki. Hangsúlyozd, hogy semmilyen hálózati beavatkozás vagy blokkolás nincs a rendszerben.
- **FOGALMAK:** *Flow-tábla* = egy-egy hálózati kapcsolat statisztikai jellemzői soronként. *Top-5 jellemző* = mely 5 oszlop tért el leginkább.
- **FIGYELJ:** Ne ígérj valós idejű PCAP-szippantást vagy éles vállalati SOC integrációt.
- **ÁTVEZETÉS:** „Lássuk, milyen lépéseken megy végig a felhasználó, és mely követelmények a legfontosabbak.”
- **VÁRHATÓ KÉRDÉS:** *Miben tér el az új specifikáció a P1-ben bemutatottól?* — Teljesen kikerültek belőle a klasszikus baseline-ok, bekerült a CIC-IDS2017 hibakezelés (`BR-12`), a validációs γ küszöb (`FR-12`) és a LOAFO protokoll (`FR-15`).

---

## 04. dia — Felhasználói folyamatok és követelmények

- **FŐ MONDAT:** Négy lépéses elemzői munkafolyamat, szigorú szivárgásmentes (`FR-07`, `FR-08`) és reprodukálható (`NFR-01`) garanciákkal.
- **MONDD EL:** Mutass rá a 4 dobozra, majd emelj ki 2–2 kulcskövetelményt: ne sorold fel mind a 20 FR-t! A legfontosabb a zéró támadás a tanítóhalmazban és a reprodukálható seed.
- **FOGALMAK:** *Hard guard* = futásidejű ellenőrzés, amely hibával leáll, ha támadás kerül a tanítóhalmazba. *Reprodukálhatóság* = azonos seeddel azonos futás.
- **FIGYELJ:** Ne olvasd fel a teljes specifikációt; maradj a kiemelt garanciáknál.
- **ÁTVEZETÉS:** „Most lépjünk be a módszertan szívébe: mit jelent pontosan az önfelügyelt tanulás?”
- **VÁRHATÓ KÉRDÉS:** *Miért olyan kritikus a `NFR-04` erőforrás-korlát?* — Mert a CIC-IDS2017 több millió sort tartalmaz; olyan SSL modelleket választottunk, amelyek 2. félévben átlagos gépen is megbízhatóan lefuttathatók.

---

## 05. dia — Önfelügyelt tanulás és modellválasztás

- **FŐ MONDAT:** Az SSL címke nélkül, önmagából képzett feladattal tanulja a normál forgalmat; két eltérő SSL-elvet hasonlítunk össze.
- **MONDD EL:** Használd a kitakart szavas hasonlatot — azonnal érthetővé teszi, miben más az SSL! Utána mondd el, hogy azért kell két eltérő SSL-elv, mert így valódi tudományos összevetést kapunk.
- **FOGALMAK:** *Pretext feladat* = a kitakarás vagy transzformáció, amiből a modell tanul. *Indukciós torzítás* = milyen mintázatra érzékeny a modell.
- **FIGYELJ:** Ne mondd, hogy az Isolation Forest „rossz” — módszertanilag nem SSL, ezért marad ki.
- **ÁTVEZETÉS:** „Nézzük meg először az A modellt: a Masked Denoising Autoencodert.”
- **VÁRHATÓ KÉRDÉS:** *Miért nem csak egyetlen SSL modellt implementáltok?* — A projektbrief legalább két megközelítés módszertani összehasonlítását várja el; két eltérő SSL-család ad valódi kontrasztot.

---

## 06. dia — Masked Denoising Autoencoder

- **FŐ MONDAT:** A Masked DAE kitakart normál flow-oszlopok visszaépítéséből tanul; tesztidőben tiszta bemeneten a rekonstrukciós hiba adja a pontszámot.
- **MONDD EL:** Kövesd a felső folyamatábrát! Tanításkor kitakarunk oszlopokat, hogy ne másoljon csak egyszerűen át értékeket. Tesztidőben már nincs maszk és zaj, ezért teljesen determinisztikus a pontszám, ráadásul oszloponként megmutatja, hol volt a legnagyobb eltérés.
- **FOGALMAK:** *Enkóder/Dekóder* = tömörítő és visszaállító háló. *Reziduum* = egy adott jellemző négyzetes hibája `(x_j − x̂_j)²`.
- **FIGYELJ:** Kiemelendő: tesztidőben NEM maszkolunk!
- **ÁTVEZETÉS:** „Ezzel szemben a B modell egy egészen más, kontrasztív elvvel dolgozik.”
- **VÁRHATÓ KÉRDÉS:** *Miért kell a maszkolás, miért nem elég egy sima autoencoder?* — Egy sima autoencoder túl bő szűk keresztmetszettel egyszerűen bemásolhatja a bemenetet; a maszkolás rákényszeríti a jellemzők közti összefüggések megtanulására.

---

## 07. dia — NeuTraL AD

- **FŐ MONDAT:** A NeuTraL AD kézi augmentáció helyett K tanult nézetet hoz létre, és a DCL veszteség közvetlenül adja a determinisztikus anomáliapontszámot.
- **MONDD EL:** Táblázatos flow-adatnál nem lehet „képet elforgatni”, ezért tanulja meg maga a háló a transzformációkat. Ha egy új minta támadás, megsérti ezt a tanult geometriát, így nagy lesz a DCL-értéke. Figyelj: τ a hőmérséklet, a döntési küszöbünk pedig γ!
- **FOGALMAK:** *DCL* = Deterministic Contrastive Loss. *τ > 0* = hőmérséklet-paraméter a koszinusz-hasonlóság élességéhez.
- **FIGYELJ:** Ne keverd össze τ-t (hőmérséklet) és γ-t (riasztási küszöb)! A teljes levezetés a tananyagban van.
- **ÁTVEZETÉS:** „Tegyük egymás mellé a két SSL-modellt egy tömör összehasonlító táblában.”
- **VÁRHATÓ KÉRDÉS:** *Mi akadályozza meg, hogy a K transzformáció ugyanazt adja vissza?* — A nevezőben lévő `l ≠ k` tag bünteti, ha a különböző transzformált nézetek egymásra esnek a látens térben.

---

## 08. dia — A két modell összehasonlítása

- **FŐ MONDAT:** Két eltérő indukciós torzítású, CPU-n is futtatható SSL-modell — előre kihirdetett győztes nélkül.
- **MONDD EL:** Pont az a kísérlet lényege, hogy más támadástípuson (pl. volumetrikus DoS vs finom Web/BruteForce) más lehet az erősebb. A Masked DAE nagy előnye a natív top-5 oszlopmagyarázat, a NeuTraL AD-é a tanult nézet-invariancia.
- **FOGALMAK:** *Bottleneck* = szűk látens réteg. *Transzformáció-összeomlás* = ha a `T_k` nézetek nem válnak el egymástól.
- **FIGYELJ:** Soha ne mondd, hogy a NeuTraL AD „modernebb, ezért jobb lesz”.
- **ÁTVEZETÉS:** „Mindkét modell eredménye az adaton áll vagy bukik — nézzük a CIC-IDS2017-et és az előfeldolgozást.”
- **VÁRHATÓ KÉRDÉS:** *Miért nem egy 2024-es Transformer modellt (pl. NPT-AD) választottatok?* — Az NPT-AD cross-sample figyelemköltsége túl magas CIC-IDS2017 CPU-futtatáshoz; a 2024-es MCM-et opcionális 2. féléves bővítésként tartjuk nyilván (`docs/research-review.md`).

---

## 09. dia — CIC-IDS2017 és adatfeldolgozás

- **FŐ MONDAT:** A CIC-IDS2017 jóváhagyott benchmark, amelynek ismert CICFlowMeter hibáit tudatos tisztítással és az Engelen-kiadás javaslatával kezeljük.
- **MONDD EL:** Ez erős szakmai pont: ismerjük az eredeti adathalmaz >25%-os TCP appendix hibáját (irodalmi adat, nem saját mérés), ezért javasoljuk az Engelen-kiadást, és minden futáshoz minőségjelentést készítünk. Azonosítókat (IP, Timestamp) sosem adunk a modellnek!
- **FOGALMAK:** *TCP appendix* = hibás bontás miatt létrejövő csonka 2-csomagos flow. *`RobustScaler`* = medián és IQR alapú skálázó.
- **FIGYELJ:** A CIC-IDS2017 jóváhagyott, az Engelen-kiadás javasolt — ne mosd össze a kettőt, és ne mondj saját CIC-számot!
- **ÁTVEZETÉS:** „Ha tiszta a bemenet, hogyan lesz a modell kimenetéből konkrét riasztási döntés?”
- **VÁRHATÓ KÉRDÉS:** *Miért tiltjátok ki az IP-címet és az időbélyeget?* — Mert a modell nem viselkedést tanulna, hanem bemagolná, melyik támadó gép melyik órában indult (adatszivárgás).

---

## 10. dia — Anomáliapontszám és küszöbérték

- **FŐ MONDAT:** A folyamatos anomáliapontszámból kizárólag a `val_normal` kvantilise (γ) alapján képzünk riasztást, nulla `test`-hangolással.
- **MONDD EL:** Magyarázd el a felső skálát: a normál pontok balra, a gyanúsak jobbra esnek, a γ határvonalat pedig úgy húzzuk meg a `val_normal`-on, hogy ott pl. csak 1% legyen téves riasztás. A teszthalmazt nem szabad ehhez megnézni!
- **FOGALMAK:** *γ (gamma)* = validációs küszöb. *α (alfa)* = célzott validációs tévesriasztási arány (pl. 1%). *Threshold leakage* = küszöb-szivárgás.
- **FIGYELJ:** Ne találj ki konkrét küszöbszámot CIC-re, és ne keverd össze γ-t a NeuTraL AD τ hőmérsékletével!
- **ÁTVEZETÉS:** „Lássuk a teljes adatfelosztást és a kiértékelési metrikákat.”
- **VÁRHATÓ KÉRDÉS:** *Mi van, ha a teszten a tényleges FPR magasabb lesz, mint a validációs 1%?* — A napok közti eloszláseltolódás (drift) miatt eltérhet; ezért a cél-FPR-t és a ténylegesen mért teszt FPR-t mindig külön riportáljuk.

---

## 11. dia — Kiértékelési és tesztelési stratégia

- **FŐ MONDAT:** Szigorú `train_normal` / `val_normal` / `test` + LOAFO felosztás; AP, AUROC, Precision/Recall és külön cél vs mért FPR.
- **MONDD EL:** Röviden emelj ki két tudományos finomságot: (1) az Average Precision és a trapezoid PR-AUC eltérő képletű (Davis & Goadrich, 2006), ezért nem keverjük; (2) a több-seedes mérés (42, 43, 44) átlag ± szórást ad.
- **FOGALMAK:** *Precision* = a riasztások hány százaléka valódi támadás. *Recall (TPR)* = a valódi támadások hány százalékát találtuk meg. *LOAFO* = Leave-One-Attack-Family-Out.
- **FIGYELJ:** A szintetikus POC füstteszt számait sosem mutatjuk be CIC-IDS2017 eredményként!
- **ÁTVEZETÉS:** „Nézzük meg, hogyan épül fel mindez egy letisztult szoftver-architektúrában.”
- **VÁRHATÓ KÉRDÉS:** *Mi a különbség a `TPR(γ)` és a ROC-alapú `TPR@FPR` között?* — A `TPR(γ)` a validációból hozott éles küszöb teljesítményét méri (drift mellett is), a ROC-alapú érték pedig az ideális rangsorolást mutatja rögzített teszt-FPR mellett.

---

## 12. dia — Rendszerarchitektúra

- **FŐ MONDAT:** Moduláris, 5 rétegű csővezeték — mindkét SSL modell pontosan ugyanazt az adatot, seedet és kiértékelést kapja.
- **MONDD EL:** Kövesd végig az 5 dobozt balról jobbra! A moduláris szétválasztás miatt az adatfeldolgozás, a két modell és a felület külön tesztelhető és cserélhető anélkül, hogy szivárgás csúszna be.
- **FOGALMAK:** *Adapter* = adathalmaz-specifikus beolvasó réteg. *Pipeline* = automatizált, reprodukálható adatfeldolgozó lánc.
- **FIGYELJ:** A csővezeték végén elemzői felület van, NEM tűzfal-vezérlés.
- **ÁTVEZETÉS:** „Milyen konkrét, kipróbált technológiákkal valósítjuk meg ezeket a modulokat?”
- **VÁRHATÓ KÉRDÉS:** *Mi történik, ha az egyik modell futása memóriahibával leáll?* — A két modell elkülönített artefaktokba ment (`NFR-02`), így a másik modell eredményei sértetlenek maradnak.

---

## 13. dia — Technológiai stack

- **FŐ MONDAT:** Letisztult, felesleges komponensektől mentes Python + PyTorch + Parquet + Streamlit stack.
- **MONDD EL:** Minden sorhoz egy mondat elég: PyTorch a két SSL hálóhoz, Parquet a gyors táblázatos tároláshoz, `scikit-learn` szigorúan csak skálázásra és metrikákra, Streamlit pedig azért, hogy kevés UI-kóddal is áttekinthető elemzői MVP-t adjunk.
- **FOGALMAK:** *Parquet* = tömörített oszlopos fájlformátum, többször gyorsabb a CSV-nél. *`ruff`* = gyors Python linter.
- **FIGYELJ:** Mindig mondd hozzá: a `scikit-learn`-ből NEM használunk Isolation Forestet vagy OCSVM-et!
- **ÁTVEZETÉS:** „Nézzük meg, hogyan fog kinézni a tervezett Streamlit felhasználói felület.”
- **VÁRHATÓ KÉRDÉS:** *Van-e már futó kódotok ezzel a stackkel?* — Igen, egy minimális szintetikus füstteszt (`poc/ssl_smoke.py`) 13/13 zöld `pytest` teszttel és 0 `ruff` hibával, ami a szivárgásellenes szabályokat ellenőrzi — hangsúlyozva, hogy ez nem CIC-benchmark.

---

## 14. dia — Tervezett felhasználói felület

- **FŐ MONDAT:** Tervezett, 4 lépéses passzív Streamlit MVP — a wireframe példaszámokkal mutatja, mit lát majd az elemző.
- **MONDD EL:** Emeld ki világosan: ez egy **tervezett felületi drótváz**, nem kész, lemért rendszer! Az elemző 4 fülön megy végig: adatbetöltés → tisztítás ellenőrzése → két SSL modell összevetése → gyanús flow-k listája és top-5 eltérő jellemző exporttal.
- **FOGALMAK:** *Wireframe / mockup* = a tervezett képernyő szerkezeti vázlata.
- **FIGYELJ:** A drótvázban lévő `4.82` és `3.91` csak szemléltető helykitöltő — mondd is ki, hogy nem valós CIC-mérés!
- **ÁTVEZETÉS:** „Lássuk, milyen ütemezésben építjük meg mindezt a 2. félévben.”
- **VÁRHATÓ KÉRDÉS:** *Mi van, ha a Streamlit fejlesztése elvenné az időt a kísérletektől?* — Az `ADR-005` szerint a CLI + CSV/JSON export dokumentált tartalék, de a 4-füles Streamlit MVP kis kódméretű és priorizált.

---

## 15. dia — Második féléves megvalósítási terv

- **FŐ MONDAT:** Hat logikus mérföldkő (M1–M6) visz az adatelőkészítéstől a lemért SSL-összehasonlításig és a tesztelt MVP-ig.
- **MONDD EL:** A `05-project-2-roadmap.md` fájlban mind a 6 mérföldkő 16 konkrét munkacsomagra (`WP-01`–`WP-16`) van bontva elfogadási kritériumokkal. Hivatalos 2. féléves naptári határidőket nem találunk ki előre.
- **FOGALMAK:** *Mérföldkő (M1–M6)* = ellenőrizhető szállítási pont. *WP* = Work Package (munkacsomag).
- **FIGYELJ:** Ne ígérj pontos 2. féléves naptári dátumot, és említsd meg, hogy az élő PM tábla létrehozása még manuális teendő.
- **ÁTVEZETÉS:** „Zárásként foglaljuk össze a legfontosabb kockázatokat, a kulcsforrásokat és a következő lépést.”
- **VÁRHATÓ KÉRDÉS:** *Hogyan követitek a 2. féléves feladatokat?* — Elkészült a teljes `WP-01`–`WP-16` feladatstruktúra és CSV-sablon; a GitHub Projects használata javasolt, de a kurzus által említett Trello kiváltását még egyeztetjük.

---

## 16. dia — Kockázatok és összefoglalás

- **FŐ MONDAT:** Az 1. féléves SSL-architektúra, protokoll és ütemterv tudományosan védhető és készen áll a 2. féléves megvalósításra.
- **MONDD EL:** Zárd magabiztos, tiszta üzenettel: két eltérő, lektorált SSL-modellt fogunk szivárgásmentesen és fair módon összemérni a CIC-IDS2017-en, előítélet nélkül. Köszönd meg a figyelmet, és jelezd, hogy várod a kérdéseket!
- **FOGALMAK:** *MCM* = Masked Cell Modeling (ICLR 2024, dokumentált 2. féléves opcionális SSL bővítés).
- **FIGYELJ:** Ne ígérj előre győztest és ne említs nem létező mért eredményt!
- **ÁTVEZETÉS:** „Köszönöm a figyelmet! Szívesen válaszolok bármely kérdésre az SSL-modellekről, az adatról vagy a kiértékelésről.”
- **VÁRHATÓ KÉRDÉS:** *Mi az egész 1. féléves tervezés legfontosabb garanciája?* — A kizárólagos SSL-tisztaság (`ADR-003`), a szivárgásmentes `val_normal` γ küszöb (`ADR-004`) és az őszinte, reprodukálható összehasonlítás előre kihirdetett győztes nélkül.
