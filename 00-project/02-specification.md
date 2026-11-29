---
project_outline: "[[00-project/01-project-outline]]"
project_id: "2026-ST-02"
status: "approved"
paradigm: "Exclusive Self-Supervised Learning (SSL)"
---
# Hálózati anomáliák felismerése önfelügyelt gépi tanulással

> **Módszertani alapelv:** A projekt újratervezése szerint **kizárólag önfelügyelt tanulási (Self-Supervised Learning, SSL)** modellek alkalmazhatók aktív detektorként (`ADR-003`). Klasszikus felügyelet nélküli vagy lineáris módszerek (Isolation Forest, One-Class SVM, LOF, PCA, k-means) **nem** szerepelnek aktív detektorként vagy teljesítmény-tartalékként (`BR-03`). A primer adathalmaz (**CIC-IDS2017**) témavezető által jóváhagyott (`ADR-002`); az Engelen et al. (2021/2022) javított kiadás szakmailag ajánlott. Az 1. félév fókusza a tervezés, a specifikáció és a technikai prezentáció; a teljes kiértékelt alkalmazás a **2. félév (Projekt 2)** szállítmánya.

## 1. Szereplők és jogosultságok

| Szerep | Igény | Felelősség / hozzáférés |
| --- | --- | --- |
| Elemző | Látni, mely flow-k kaptak magas anomáliapontszámot, és mely jellemzők tértek el üzemeltetői nyelven | Helyi adathalmaz kiválasztása, SSL-pontozás indítása, lista szűrése, export. Nincs hálózati beavatkozás. |
| Kutató / hallgató (Ádám) | Reprodukálható, fair összehasonlítás két eltérő SSL-módszer között azonos PyTorch pipeline-on | Split, config, seed, metrikák, ADR-ek. A normál-only tanítóhalmaz tisztaságáért ő felel. |
| Témavezető (Tamás STORCZ, a brief szerint) | Módszer, kizárólagos SSL-irány és hatókör átláthatósága | Dokumentáció és döntések áttekintése. A téma (`2026-ST-02`) és a **CIC-IDS2017** benchmark jóváhagyva. |

Az MVP helyi, egyfelhasználós. Nincs fiók, RBAC, több bérlő.

## 2. Use case-ek és user storyk

### UC-01 — Adathalmaz betöltése és minőségjelentés

- **User story:** Kutatóként helyi CIC-IDS2017 flow-táblát töltök be, hogy lássam a sémát, a `NaN`/`Inf` értékeket, a duplikációkat és az osztályarányt, mielőtt SSL-modellt tanítok.
- **Szereplő:** Kutató
- **Előfeltétel:** A fájl a gépen van (`data/raw/`, nem a Git-repóban), és a profil (oszlopnevek, címkeoszlop, kiadás típusa: ajánlott javított Engelen et al. vagy eredeti `MachineLearningCSV`) ismert.
- **Fő folyamat:**
  1. A szereplő profilt és elérési utat választ.
  2. A rendszer beolvassa a táblát (vagy dokumentált sorlimittel előnézetet készít nagy fájlnál).
  3. A rendszer kiírja a sorok számát, az oszlopokat (whitespace-normalizálás után), a `NaN`/`Inf` arányt, a duplikált sorok számát, a kiadás hash-azonosítóját és a címkeeloszlást.
  4. A rendszer ellenőrzi a szivárgó metaadat-oszlopok (`Flow ID`, `Source IP`, `Destination IP`, `Timestamp`) és a címkeoszlop elkülönítését.
- **Alternatívák:** Üres fájl, olvashatatlan kódolás, duplikált feature-oszlopnév vagy hiányzó kötelező oszlop → hard fail, modell nem indul. Ismeretlen extra oszlop → a profil szerint elutasítás vagy figyelmen kívül hagyás, naplózva.
- **Utófeltétel:** Minőségjelentés fájlba vagy képernyőre kerül; nyers adat nem módosul.

### UC-02 — Előfeldolgozás és szivárgásmentes normal-only split

- **User story:** Kutatóként úgy készítem elő és darabolom az adatot, hogy az SSL-modellek kizárólag normál (`BENIGN`) forgalmat lássanak tanuláskor, a támadások csak az értékelésben jelenjenek meg, és semmilyen időbeli vagy skálázási szivárgás ne történjen.
- **Szereplő:** Kutató
- **Előfeltétel:** UC-01 jelentés elfogadható; a normál címke értéke rögzített (`BENIGN`).
- **Fő folyamat:**
  1. Szivárgó oszlopok (`Flow ID`, IP-címek, `Timestamp`) és a címkeoszlop eltávolítása a feature-mátrixból (legfeljebb a splithez/naplózáshoz használhatók).
  2. Duplikátum-szabály alkalmazása (jelölés vagy eldobás, naplózva).
  3. `Inf`/`-Inf` konvertálása `NaN`-ná; érvénytelen/negatív értékek kezelése; `NaN`-imputáció (medián) és kvantilis-clipping határainak kiszámítása **kizárólag a `train_normal` halmazon**.
  4. Ismeretlen kategória → `unknown`, soha nem automatikus `BENIGN`.
  5. Idő- és nap-tudatos split (elsősorban a hétfői `BENIGN` és időben elkülönített blokkok → `train_normal` + `val_normal`; későbbi napok/ablakok → `test`). Véletlen sor-split csak dokumentált végső tartalék figyelmeztetéssel.
  6. Skálázó (`RobustScaler` vagy `log1p + StandardScaler`) `fit` kizárólag a `train_normal` halmazon; `val_normal` és `test` csak `transform`.
- **Alternatívák:** A kért `train_normal` vagy `val_normal` halmaz támadócímkét tartalmaz, illetve címkeoszlop szivárog a feature-mátrixba → a futás azonnal megáll (`FR-07`, `BR-02`). Nincs elég normál sor → megáll, nem imputálunk címkét.
- **Utófeltétel:** `train_normal`, `val_normal` (küszöbkalibráláshoz), `test` (kevert, címkézett) halmazok és a skálázó paraméterei elmentve.

### UC-03 — Két eltérő önfelügyelt (SSL) detektor tanítása normál forgalmon

- **User story:** Kutatóként ugyanazon a `train_normal` tenzoron két különböző önfelügyelt modellt tanítok be — egy prediktív/maszkolt rekonstrukciós **Masked Denoising Autoencoder**-t és egy tanulható transzformációs kontrasztív **NeuTraL AD**-t —, hogy valódi módszertani összehasonlítást kapjak klasszikus baseline-ok keverése nélkül.
- **Szereplő:** Kutató
- **Előfeltétel:** UC-02 kész; a YAML-configban seed, pretext-hiperparaméterek és mindkét SSL-modell specifikációja szerepel.
- **Fő folyamat:**
  1. **Masked DAE** tanítása `train_normal`-on: bináris maszk-indikátor $m_j \sim \text{Bernoulli}(p)$ és $\epsilon \sim \mathcal{N}(0,\sigma^2 I)$ zaj alkalmazása ($\tilde{x} = (1-m)\odot x + \epsilon$), tiszta $x$ rekonstrukciója MSE veszteséggel, early stopping `val_normal`-on.
  2. **NeuTraL AD** tanítása ugyanazon a `train_normal`-on: $K$ tanulható neurális transzformáció ($T_1 \dots T_K$) és közös enkóder ($f_\phi$) közös optimalizálása Determinisztikus Kontrasztív Veszteséggel (DCL, hőmérséklet $\tau > 0$), early stopping `val_normal`-on.
  3. Mindkét PyTorch-modell artefaktja, a config, a seed és a futási napló mentése. Ha a második modell elbukik, az első eredménye megmarad, a hiba naplózott (`NFR-02`).
- **Alternatívák:** Memória/idő limit → dokumentált subset, kisebb rejtett réteg, kevesebb epoch vagy batch-méret csökkentése. Ha egy SSL-módszer bővítésre vagy cserére szorulna a 2. félévben, az új megoldás is **kizárólag SSL lehet** (pl. MCM [ICLR 2024], SCARF-InfoNCE vagy SubTab) külön ADR-rel és témavezetői jóváhagyással (`ADR-003`). Isolation Forest / OCSVM / LOF / PCA nem használható helyettesítőként.
- **Utófeltétel:** Mindkét SSL-modell artefaktja mentve, egységes determinisztikus pontozásra készen.

### UC-04 — Anomáliapontszám, validációs $\gamma$ küszöb, lista

- **User story:** Elemzőként egy rendezett listán látom a gyanús flow-kat folytonos pontszámmal és opcionális top feature-eltéréssel, anélkül hogy a rendszer blokkolna bármit a hálózaton.
- **Szereplő:** Elemző
- **Előfeltétel:** Legalább egy betanított SSL-modell.
- **Fő folyamat:**
  1. Determinisztikus pontszám minden kiértékelt sorra (nagyobb = gyanúsabb: Masked DAE esetén tiszta bemeneten mért rekonstrukciós hiba $S_{\text{DAE}}(x)$; NeuTraL AD esetén DCL-érték $S_{\text{NeuTraL}}(x)$).
  2. Döntési küszöb (**$\gamma$**, szándékosan elkülönítve a NeuTraL AD $\tau$ hőmérsékletétől): **kizárólag `val_normal` alapú** kalibrálás ($\gamma = Q_{1-\alpha}(S(\text{val\_normal}))$, `ADR-004`). Előre rögzített validációs cél-FPR rács vizsgálata ($\alpha \in \{0{,}5\%, 1\%, 2\%, 5\%\}$); alapértelmezett szabály: $\alpha = 1\%$. A címkézett `test` halmaz **soha nem** hangolja a küszöböt.
  3. A küszöböt elérő vagy meghaladó ($S(x) \ge \gamma$) sorok listája: azonosító, pontszám, szöveges döntés (`ALERT`/`NORMAL`). Masked DAE esetén a legnagyobb oszloponkénti rekonstrukciós reziduumok (max. 5 feature) megjelenítése (`FR-19`).
- **Alternatívák:** Nincs küszöb feletti sor → üres állapot, nem hiba. Szélsőséges bemenet pontszáma kiszámolható, de külön jelölést kap, ha a preprocess clipelte.
- **Utófeltétel:** Lista, top eltérő jellemzők és a rögzített $\gamma$ küszöb exportálható.

### UC-05 — Összehasonlítás azonos protokollon (nincs előre kihirdetett győztes)

- **User story:** Kutatóként egy egységes táblában látom a Masked DAE és a NeuTraL AD felismerését, téves riasztását, nem látott támadáscsaládra való általánosítását és erőforrásigényét.
- **Szereplő:** Kutató
- **Előfeltétel:** UC-03 és UC-04 mindkét SSL-módszerre, azonos splittel, skálázással és `val_normal` $\gamma$ küszöbkalibrálással.
- **Fő folyamat:**
  1. Külön-külön riportált metrikák számítása a `test` halmazon: **Average Precision (AP)** (`average_precision_score`, elsődleges), **trapezoid PR-AUC** (`auc(recall, precision)`, külön néven), **AUROC**, **validációs cél-FPR ($\alpha$)** vs. **ténylegesen megfigyelt teszt FPR** ($\text{FPR}_{\text{test}}(\gamma)$), **validációs küszöbnél mért TPR** ($\text{TPR}_{\text{test}}(\gamma)$) vs. **ROC-görbéről olvasott $\text{TPR}@\text{FPR}=\alpha$**, valamint wall-clock tanítási/inferencia-idő és csúcsmemória.
  2. **LOAFO általánosítás (`FR-15`):** legalább egy támadáscsalád teljesen kimarad minden fejlesztői hiperparaméter-választásból és küszöb-ellenőrzésből; kizárólag a végső általánosítási riportban jelenik meg.
  3. Ha a teszt részhalmaz csak egy osztályt vagy egy támadáscsaládot tartalmaz: a rangsorolási metrikák / LOAFO „nem alkalmazható” (`NaN` + figyelmeztetés) jelzést kapnak.
- **Utófeltétel:** Reprodukálható összehasonlító riport + config; az eredmények döntenek a két SSL-módszer erősségeiről.

### UC-06 — Hatókörön kívüli kérés elutasítása

- **User story:** Üzemeltetőként nem tudok a prototípussal tűzfalszabályt írni, IP-t blokkolni vagy forgalmat generálni.
- **Szereplő:** Elemző
- **Fő folyamat:** A felületnek nincs „blokkolás”, „izolálás” vagy „támadás indítása” művelete (`ADR-001`).
- **Utófeltétel:** A hálózati eszközök állapota változatlan.

## 3. Funkcionális követelmények

Prioritás: **Kötelező** = az 1. félév specifikációja és a 2. félév MVP-je; **Ajánlott** = fontos, de a kötelező mag nélkül is védhető az első mérési kör; **Lehetséges** = bővítés.

| ID | Követelmény | Elfogadási kritérium | Prioritás |
| --- | --- | --- | --- |
| FR-01 | Támogatott flow-tábla betölthető | Érvényes CIC-IDS2017 profilnál a rendszer kiírja a sorok és oszlopok számát, whitespace-tisztítja a fejléceket, és nem módosítja a nyers fájlt | Kötelező |
| FR-02 | Minőségjelentés | A jelentés tartalmazza a `NaN` arányt, az `Inf` darabszámot, a duplikált sorok számát, a szivárgó oszlopok listáját, a kiadás/fájl-azonosítót és a címkeeloszlást | Kötelező |
| FR-03 | Hibás bemenet megállít | Üres fájl, hibás/duplikált fejléc, nem-egész címke vagy hiányzó címkeoszlop esetén nincs modelltanítás, és a hiba oka egy mondatban látszik | Kötelező |
| FR-04 | Hiányzó érték kezelése | A szabály (medián a `train_normal`-ból vagy dokumentált eldobás) a naplóban szerepel, és soha nem használ `test` adatot | Kötelező |
| FR-05 | `Inf` és extrém érték | Az `Inf`/`-Inf` nem maradhat a tenzorban; kvantilis-clipping határai kizárólag a `train_normal`-ból jönnek | Kötelező |
| FR-06 | Ismeretlen kategória | A tanítóban nem látott kategória `unknown` (vagy elutasított sor), és soha nem kap `BENIGN` címkét | Kötelező |
| FR-07 | Tanítás csak normálon | A `train_normal` és `val_normal` mátrixban a támadó címkéjű sorok száma 0; ha nem, a futás azonnal elutasít | Kötelező |
| FR-08 | Szivárgásmentes split és skálázás | A skálázó `fit` csak `train_normal`-on fut; a `val_normal` és `test` csak `transform`; azonosító/IP/idő és címkeoszlopok nem lehetnek feature-ök | Kötelező |
| FR-09 | Duplikátumok kezelése | A jelentés megmondja, hány sort érint a duplikátumszabály, és a szabály a configban van | Kötelező |
| FR-10 | Osztályarány és metrika-őszinteség | A minőségjelentés mutatja a normál/rendellenes arányt; a kiértékelés nem accuracy-re optimalizál, és külön kezeli AP-t és trapezoid PR-AUC-t | Kötelező |
| FR-11 | SSL anomáliapontszám | Minden kiértékelt sorhoz véges, determinisztikus szám tartozik, nagyobb érték = gyanúsabb (DAE: tiszta MSE; NeuTraL AD: DCL $S(x)$) | Kötelező |
| FR-12 | Validációs $\gamma$ küszöb naplózva | A riport tartalmazza a `val_normal` halmazt, a vizsgált validációs cél-FPR ($\alpha$) opciókat, a választott $\gamma$ küszöböt és a szabályt (`ADR-004`); `test`-en nincs hangolás | Kötelező |
| FR-13 | Két eltérő SSL-módszer | **Masked DAE** és **NeuTraL AD** (kizárólag SSL, nulla klasszikus detektor) ugyanazon a `train_normal` / `val_normal` / `test` felosztáson fut (`ADR-003`) | Kötelező |
| FR-14 | Összehasonlító metrikák | A tábla külön-külön tartalmazza: **Average Precision (AP)**, **trapezoid PR-AUC**, **AUROC**, **validációs cél-FPR ($\alpha$)**, **megfigyelt teszt FPR**, **validációs küszöbnél mért TPR**, **ROC-alapú TPR@FPR**, futásidő és csúcsmemória | Kötelező |
| FR-15 | LOAFO holdout általánosítás | Legalább egy támadáscsalád teljesen kimarad a fejlesztői hangolásból, és csak a végső általánosítási riportban jelenik meg | Ajánlott |
| FR-16 | Anomáliák listája | A felület/export rendezhető azonosító + pontszám + szöveges döntés szerint; üres lista nem hiba | Kötelező |
| FR-17 | Reprodukálhatóság | Seed, PyTorch/csomagverziók és YAML config elmentve; determinisztikus alapbeállítás mellett reprodukálható eredmények | Ajánlott |
| FR-18 | Nincs ellenintézkedés | Nincs API vagy gomb, amely tűzfalszabályt, blokkot vagy forgalmat hoz létre (`ADR-001`) | Kötelező |
| FR-19 | Feature hozzájárulás | Masked DAE esetén a legfeljebb 5 legnagyobb oszlop-reziduum $(x_j-\hat{x}_j)^2$ megjeleníthető; ha egy SSL-módszer alapból globális pontszámot ad (NeuTraL AD), a UI ezt jelzi | Lehetséges |
| FR-20 | Nagy fájl mintavétel | Teljes CIC-korpusz betöltése előtt dokumentált sorlimittel sémaellenőrzés futtatható, amely nem kommunikálható teljes benchmarkként | Ajánlott |

## 4. Üzleti szabályok és korlátok

| ID | Szabály vagy korlát | Indoklás |
| --- | --- | --- |
| BR-01 | A tanulás nem használhat rendellenes címkét célváltozóként | Kizárólagos önfelügyelt paradigma; a címke csak kiértékelésre való |
| BR-02 | A címkeoszlop és az azonosító/IP/idő metaadat nem lehet modell-feature | Közvetlen szivárgás elkerülése |
| BR-03 | Klasszikus felügyelet nélküli modellek (IF, OCSVM, LOF, PCA, k-means) tiltva | Kizárólagos SSL-döntés (`ADR-003`) |
| BR-04 | Idő-/nap-alapú split elsődleges; véletlen sor-split csak végső tartalék explicit figyelmeztetéssel | Valós időbeli eltolódás és flow-szivárgás kezelése |
| BR-05 | Nincs automatikus blokkolás, izolálás, exploit vagy forgalomgenerálás | Brief határa (`ADR-001`) |
| BR-06 | Nyers CIC-adat és modellbináris nem kerül a publikus repóba | Méret, licenc, `.gitignore` |
| BR-07 | Ismeretlen vagy hiányos címke nem számít `BENIGN`-nek | Címkézési bizonytalanság |
| BR-08 | Minden riport rögzíti a $\gamma$ küszöböt és az alkalmazott `val_normal` FPR-szabályt | Reprodukálható FPR/TPR egyensúly (`ADR-004`) |
| BR-09 | A két SSL-módszer azonos előfeldolgozáson és spliten fut | Fair összehasonlítás |
| BR-10 | Mért számot csak lefuttatott kísérletből idézünk; szigorú szétválasztás: szakirodalom vs. szintetikus POC vs. tervezett CIC-IDS2017 kísérlet | Tudományos őszinteség |
| BR-11 | Belső, céges forgalom nem része az adatnak | Publikus benchmark alapú kutatás |
| BR-12 | Primer adathalmaz: **CIC-IDS2017** (témavezető által jóváhagyva); Engelen et al. (2021/2022) javított kiadás szakmailag ajánlott | `ADR-002` |

## 5. Szélsőséges és hibautak

| Eset | Elvárt viselkedés |
| --- | --- |
| Üres vagy csak fejlécet tartalmazó fájl | `FR-03` azonnali leállás |
| Támadó sor a `train_normal` vagy `val_normal` kérésben | `FR-07` azonnali elutasítás |
| Címkeoszlop a feature-mátrixban vagy duplikált oszlopnév | `BR-02` / `FR-03` azonnali elutasítás |
| `NaN` / `Inf` numerikus oszlopban vagy nem-véges pontszám | `FR-04` / `FR-05` / `FR-11` elutasítás vagy `train_normal` alapú kezelés |
| Egyetlen osztály a kiértékelt teszt részhalmazban | Rangsorolási metrikák `NaN` + figyelmeztetés, nem futásidejű összeomlás |
| Új kategória tesztidőben | `FR-06` `unknown` |
| Oszlopnév-eltérés (szóköz, kis/nagybetű) | Whitespace trimmelése a CIC-profilban; egyéb eltérésnél sémahiba |
| Nagyon ritka támadás (arány < 1%, pl. Web/Infiltration/Heartbleed) | Figyelmeztetés; értékelés Average Precision (AP), AUROC és TPR@FPR alapon, nem accuracy |
| Egyetlen támadáscsalád résztesztben | `FR-15` „nem alkalmazható” jelzés |
| SSL tanítás OOM egy nagy CIC-fájlon | Az első modell eredménye megmarad (`NFR-02`); batch/subset/háló csökkentése. Klasszikus IF/PCA-ra való visszalépés **tilos** (`ADR-003`). |
| Felhasználó blokkolást kér | `UC-06` elutasítás |

## 6. Felhasználói felület és munkafolyamat (2. féléves MVP)

A fő út lineáris: **Dataset → Preprocess → Run/Compare → Alerts**.

1. **Dataset.** CIC-IDS2017 útvonal és verzióprofil (ajánlott Engelen-javított vs eredeti CSV), minőségjelentés (`NaN`, `Inf`, duplikátumok, osztályarány).
2. **Preprocess.** Szivárgó oszlopok kizárása, `train_normal` / `val_normal` / `test` split, scaler `fit` ellenőrzés (`0` támadás a trainben és valban).
3. **Run / Compare.** Masked DAE | NeuTraL AD | Mindkettő; egységes AP, trapezoid PR-AUC, AUROC, validációs vs megfigyelt FPR/TPR, futásidő és memória-tábla.
4. **Alerts.** Rendezhető lista (`flow_idx`, `score`, `alert`, opcionális top-5 Masked DAE reziduum-feature), üres állapotkezelés.

A 2. féléves **tervezett MVP felület: Streamlit** (`ADR-005`). CLI + exportált tábla csak tartalék, ha a UI veszélyeztetné a kötelező SSL-kísérletek befejezését.

## 7. Nem funkcionális követelmények

| ID | Követelmény | Ellenőrzés |
| --- | --- | --- |
| NFR-01 | Mindkét SSL-modell (Masked DAE és NeuTraL AD) futtatható marad dokumentált CIC-IDS2017 subseten CPU-n vagy elérhető GPU-n, kontrollált memóriahasználattal | Futási idő és csúcsmemória naplója a 2. félévben (tervezett cél, nem vállalt SLA) |
| NFR-02 | Hibás futás nem írja felül a korábbi modellartefaktot | Negatív teszt: hibás oszlop után a mentett checkpoint érintetlen |
| NFR-03 | Függőségek verziókezelt `requirements.txt` fájlban | Tiszta virtuális környezetben telepíthető |
| NFR-04 | Céges forgalom és nyers CIC CSV-k nem kerülnek a repóba | `.gitignore` + PR-review |
| NFR-05 | A pontszám iránya, a $\gamma$ küszöb és az AP vs trapezoid PR-AUC megkülönböztetés egyértelmű minden riportban | Dokumentum-, teszt- és UI-ellenőrzés |
| NFR-06 | Billentyűzettel elérhető Streamlit vezérlők; a riasztási státusz szöveges oszloppal is jelölve van, nem csak színnel | Kézi UI-ellenőrzés a 2. félévben |
| NFR-07 | Verziókezelt YAML-konfigurációk és ADR-ek (`docs/decisions/`) | Git történet |

## 8. SSL ML munkafolyamat

1. CIC-IDS2017 betöltése és séma-/minőségjelentés (`FR-01`, `FR-02`).
2. Whitespace-tisztítás, duplikátumszabály, `Flow ID` / IP / `Timestamp` és címkeoszlop eltávolítása (`BR-02`).
3. Idő-/nap-tudatos `train_normal` / `val_normal` / `test` + LOAFO holdout felosztás (`FR-07`, `FR-08`, `FR-15`).
4. `Inf` → `NaN`, `train_normal` medián-imputálás, kvantilis-clipping, `RobustScaler` / `StandardScaler` (`fit` csak `train_normal`-on).
5. **Modell A — Masked Denoising Autoencoder (PyTorch):** bináris maszk $m_j \sim \text{Bernoulli}(p)$ + zaj $\epsilon$ ($\tilde{x} = (1-m)\odot x + \epsilon$) `train_normal`-on, MSE rekonstrukciós veszteség; inferencia: determinisztikus tiszta MSE $S_{\text{DAE}}(x)$ + oszlopreziduumok $r_j(x)$.
6. **Modell B — NeuTraL AD (PyTorch, Qiu et al., ICML 2021):** $K$ tanulható neurális transzformáció ($T_1\dots T_K$) + közös enkóder ($f_\phi$) `train_normal`-on, exponenciális koszinusz-hasonlóság $h(x_a,x_b) = \exp(\text{sim}(f_\phi(x_a), f_\phi(x_b))/\tau)$ ($\tau > 0$ hőmérséklet) és Determinisztikus Kontrasztív Veszteség (DCL); inferencia: közvetlen determinisztikus $S_{\text{NeuTraL}}(x)$.
7. **Küszöb (`ADR-004`):** `val_normal` pontszámokon validációs cél-FPR ($\alpha$) alapján kalibrált **$\gamma = Q_{1-\alpha}(S(\text{val\_normal}))$** (alapértelmezés: $\alpha = 1\%$), döntés: $\hat{y} = \mathbb{I}[S(x) \ge \gamma]$.
8. **Kiértékelés:** külön riportált **Average Precision (AP)** és **trapezoid PR-AUC**, **AUROC**, **validációs cél-FPR vs megfigyelt teszt FPR**, **validációs küszöbnél mért TPR vs ROC-alapú TPR@FPR**, wall-clock idő, csúcs-RAM, valamint független **LOAFO** általánosítási riport.

**Módszertani semlegesség:** Nincs előre kijelölt győztes; a két SSL-paradigma eltérő indukciós torzítást mér (maszkolt input-rekonstrukció vs. látens transzformációs invariancia). A 2023–2025-ös szakirodalmi összevetés (MCM, NPT-AD, MS-IDS, RUIDS, DRL, GraphIDS) a [`docs/research-review.md`](../docs/research-review.md) dokumentumban szerepel.

## 9. Technikai javaslat és architektúra

```mermaid
flowchart LR
  U[Elemző vagy kutató] --> UI[Streamlit MVP]
  UI --> P[PyTorch SSL Pipeline]
  P --> A[CIC-IDS2017 Adapter]
  A --> RAW[(Helyi nyers CSV/Parquet)]
  P --> PRE[Szivárgásmentes Preprocess és Split]
  PRE --> DAE[Masked DAE - Prediktív SSL]
  PRE --> NEU[NeuTraL AD - Kontrasztív SSL]
  DAE --> CAL[val_normal gamma Küszöbkalibrálás]
  NEU --> CAL
  CAL --> EV[AP / Trap PR-AUC / AUROC / LOAFO]
  EV --> UI
  P --> LOG[(Config és Artefaktok)]
```

| Terület | Választás | Indoklás |
| --- | --- | --- |
| Nyelv | Python 3.11+ | PyTorch, adatfeldolgozás, Streamlit |
| SSL keretrendszer | **PyTorch** | Egységes tenzor- és edzőkörnyezet mindkét modellhez |
| Segédkönyvtár | `scikit-learn` (csak skálázás + metrikák) | Aktív detektorként IF/OCSVM/LOF/PCA tiltva (`ADR-003`) |
| Adatkezelés | `pandas` + `pyarrow` (Parquet) | Hatékony oszlopos műveletek tisztított CIC-subseteken |
| UI | Streamlit (2. féléves MVP) | Lineáris bemutatófelület; CLI+export tartalék |
| CI / QA | `pytest`, `ruff`, GitHub Actions | Szivárgásellenes és normal-only tesztek |
| Projektkövetés | GitHub Projects *(javasolt; még nincs élő tábla)* | Verziókövetéssel integrált munkaszervezés; Trello-helyettesítés oktatói megerősítésre vár (`ADR-005`) |

## 10. Architektúrai döntési hivatkozások

| ADR | Tárgy | Dokumentum |
| --- | --- | --- |
| **ADR-001** | Jóváhagyott téma és passzív hatókör | [`docs/decisions/ADR-001-topic-and-scope.md`](../docs/decisions/ADR-001-topic-and-scope.md) |
| **ADR-002** | Jóváhagyott CIC-IDS2017 benchmark és ajánlott Engelen-hibakezelés | [`docs/decisions/ADR-002-primary-dataset-cicids2017.md`](../docs/decisions/ADR-002-primary-dataset-cicids2017.md) |
| **ADR-003** | Kizárólagos SSL modellpár (Masked DAE + NeuTraL AD) | [`docs/decisions/ADR-003-exclusive-ssl-model-pair.md`](../docs/decisions/ADR-003-exclusive-ssl-model-pair.md) |
| **ADR-004** | Validáció-alapú $\gamma$ küszöb és kiegyensúlyozatlan metrikák | [`docs/decisions/ADR-004-validation-threshold-and-eval.md`](../docs/decisions/ADR-004-validation-threshold-and-eval.md) |
| **ADR-005** | Technológiai stack, reprodukálhatóság, Streamlit MVP és PM | [`docs/decisions/ADR-005-technology-stack-and-ui.md`](../docs/decisions/ADR-005-technology-stack-and-ui.md) |

## 11. Nyitott kérdések (2. félév előtt/alatt lezárandók)

| Kérdés | Hatás | Felelős | Állapot |
| --- | --- | --- | --- |
| Engelen et al. (2021/2022) ajánlott javított CIC-kiadás vs eredeti CSV egyeztetése és összehasonlítása | Adatminőség és címkehűség | Ádám + témavezető | 2. félév M1 feladat |
| Hétfői (`Monday`) vs kedd–péntek `BENIGN` forgalom közti eloszláseltolódás mértéke | `train_normal` / `val_normal` összetétele | Ádám | 2. félév M2 mérés |
| Számítási költségvetés (CPU vs GPU) és max subset méret CIC-en | Epoch, batch, rejtett dimenzió | Ádám | 2. félév M3 profiling |
| Feladatkövető tábla létrehozása (GitHub Projects jóváhagyása Trello helyett vagy Trello link) | Projektmenedzsment adminisztráció | Ádám + oktató | Manuális lépés (még nincs élő tábla) |
| Discussant 2 kiosztás, dátum és értékelési szempontrendszer | 1. féléves opponensi pont (15 pt) | Ádám | Manuális ellenőrzés (`docs/discussant-2-checklist.md`) |
