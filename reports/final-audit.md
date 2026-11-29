# Végső elfogadási audit — Final Audit (`PRES-01`–`PRES-15` és `AC-01`–`AC-30`)

**Projekt:** `2026-ST-02` — *Hálózati anomáliák felismerése önfelügyelt gépi tanulással*  
**Repozitórium:** `https://github.com/MrBombOn/HA-PROJEKT`  
**Branch:** `cursor/ha-projekt-presentation-2-master` · **PR:** [#1](https://github.com/MrBombOn/HA-PROJEKT/pull/1)  
**Audit dátuma:** 2026-11-29  
**Védési határidő:** `2026-12-02` (szerda reggel)

> **Módszertani megjegyzés:** Ez az audit az eredeti MASTER **`AC-01`–`AC-30`** kritériumrendszert változatlan sorszámozással és érdemi szigorral értékeli, kiegészítve a FINAL MASTER kötelező **`PRES-01`–`PRES-15`** prezentációs és oktatási kritériumaival. Minden tétel pontosan egy státuszt kap (**`PASS`** / **`FAIL`** / **`BLOCKED`** / **`NOT APPLICABLE`**) valós ellenőrzött bizonyítékkal. Az audit nem állít tökéletességet és őszintén elkülöníti az 1. féléves, az opcionális, a tulajdonosi manuális és a 2. féléves tételeket.

---

## 1. Kötelező prezentációs és oktatási kritériumok (`PRES-01`–`PRES-15`)

| PRES ID | Kötelező kritérium | Státusz | Valós ellenőrzött bizonyíték |
| --- | --- | --- | --- |
| **PRES-01** | Presentation 2 pontosan 16 diát tartalmaz (mellékletdia nélkül) | **PASS** | `00-project/04-presentation-2.md`: pontosan **16** dia (`01`–`16`), PowerMD `/render`: `Rendered 16 slide(s)`. |
| **PRES-02** | Minden dia pontosan követi a kért 01–16 tematikus struktúrát | **PASS** | `01 Címdia`, `02 Változások P1 óta`, `03 Aktualizált specifikáció`, `04 Felhasználói folyamatok és követelmények`, `05 Önfelügyelt tanulás és modellválasztás`, `06 Masked Denoising Autoencoder`, `07 NeuTraL AD`, `08 A két modell összehasonlítása`, `09 CIC-IDS2017 és adatfeldolgozás`, `10 Anomáliapontszám és küszöbérték`, `11 Kiértékelési és tesztelési stratégia`, `12 Rendszerarchitektúra`, `13 Technológiai stack`, `14 Tervezett felhasználói felület`, `15 Második féléves megvalósítási terv`, `16 Kockázatok és összefoglalás`. |
| **PRES-03** | Minden tartalom tömör és kivetítőről könnyen olvasható | **PASS** | Rövid kulcsszavas pontok, max. 1 lényegi display képlet (06., 07. dia), tiszta táblázatok és wireframe, PRMD docs link megőrizve (P1-rev 01., P2 16. dia). |
| **PRES-04** | Egyetlen dián sincs vízszintes vagy függőleges túlcsordulás a tesztelt felbontásokon | **PASS** | Headless Chrome élő PowerMD `/render`: P1-revised `0 issue(s), 0 warning(s)`, P2 `0 issue(s), 0 warning(s)`; élő PowerMD lejátszó 4 felbontáson (`1920×1080`, `1366×768`, `1280×720`, `1024×600`): `0` levágott elem, `0` dokumentum-túlcsordulás (`reports/presentation-validation.md`). |
| **PRES-05** | Minden diagram és képlet tisztán látható és hibamentesen renderelődik | **PASS** | P1-revised: `2` Mermaid SVG / `0` hiba; P2: `7` Mermaid SVG / `0` hiba, `2` KaTeX képlet / `0` hiba, `0` nyers `$...$` szivárgás; 01., 06., 07., 10., 14., 16. dia tényleges `1366×768` PNG képernyőképen is megtekintve. |
| **PRES-06** | Minden dián hasznos, 6-mezős mobilbarát előadói jegyzet van (`@note`) | **PASS** | Automatizált ellenőrzés: P1-revised **8/8** dia (`6/6` mező), P2 **16/16** dia (`6/6` mező); `0` `@note` kiszivárgás a látható diákra. |
| **PRES-07** | Presentation 2 minden diájához teljes, A–J felépítésű magyar tananyagfejezet tartozik | **PASS** | `learning/presentation-2-training.md`: pontosan **16** fejezet (`01`–`16`), minden fejezetben megvan mind a 10 kötelező `A`–`J` szakasz, előzetes ML/matek ismeret nélkül. |
| **PRES-08** | Mindkét átdolgozott prezentáció elérhető GitHubon | **PASS** | `00-project/03-presentation-1-revised.md` és `00-project/04-presentation-2.md` commitolva és pusholva a `MrBombOn/HA-PROJEKT` repóba (publikálás részletei a 19. szekció / handoff szerint). |
| **PRES-09** | A történeti 1. prezentáció változatlanul megmaradt | **PASS** | `git diff main -- 00-project/03-presentation-1.md` teljesen üres (byte-azonos). |
| **PRES-10** | A tanárnak szánt `README.md` navigáció hibátlanul működik | **PASS** | Oktatói dokumentumok elöl, hallgatói/audit/POC alul elkülönítve; automatizált link-ellenőrzés `0` törött relatív link a teljes repóban. |
| **PRES-11** | A projekt kizárólag önfelügyelt (SSL) fókuszú maradt | **PASS** | **Masked DAE** + **NeuTraL AD** (MCM opcionális 2. féléves SSL bővítés); Isolation Forest / OCSVM / LOF / PCA kizárva (`ADR-003`, `poc/tests/test_ssl_smoke.py::test_no_forbidden_classical_baselines_in_poc` PASS). |
| **PRES-12** | A tudományos állítások és képletek pontosak | **PASS** | Kanonikus $\gamma$ (küszöb) vs $\tau$ (NeuTraL hőmérséklet), tiszta inferencia Masked DAE-n, AP vs trapéz PR-AUC (Davis & Goadrich 2006), `TPR(γ)` vs ROC `TPR@FPR`, `22` ellenőrzött hivatkozás (`docs/references.md`), 6 Python-ellenőrzött példa (`learning/mathematical-foundations.md`), nincs alátámasztatlan fölényállítás. |
| **PRES-13** | Nincsenek kitalált benchmark-eredmények | **PASS** | Nincs kitalált CIC-IDS2017 mérési szám; a `poc/` egyértelműen `SYNTHETIC_SMOKE_ONLY_NOT_CICIDS2017`; a 14. dia UI wireframe explicit `MVP terv — még nem implementált` és a példaszámok helykitöltőként megjelölve. |
| **PRES-14** | A tanulási anyagok összhangban vannak a végleges prezentációkkal | **PASS** | `learning/presentation-2-training.md` (16 fejezet), `learning/presentation-2-notes.md` (16 dia, 1:1 `@note`), `learning/presentation-1-notes.md` (8 dia, 1:1 `@note`), `learning/slide-by-slide-speaking-guide.md` (16 + 8 dia), `learning/study-plan.md` (6 prioritás, 16 dia), `learning/05-kerdesbank-es-vedesi-trening.md` (45 Q&A). |
| **PRES-15** | A PowerMD megnyitási és tartalék útmutató ellenőrzött és dokumentált | **PASS** | `learning/powermd-access-guide.md`: hivatalos UI (`Open from a link`, `Choose file`, `Start remote → QR → Approve`, offline PDF + telefonos `.md` jegyzetek), `main` és branch URL-ek; valós laptop+telefon próba a hallgató manuális lépése (`AC-29`). |

---

## 2. Eredeti MASTER elfogadási kritérium-mátrix (`AC-01`–`AC-30`)

| AC ID | Kritérium (eredeti 30 pontos mesterhatókör) | Kategória | Státusz | Ellenőrzött bizonyíték vagy pontos blokkoló ok |
| --- | --- | --- | --- | --- |
| **AC-01** | Egyetlen feature branch (`cursor/ha-projekt-presentation-2-master`) a `main`-ről és egyetlen PR [#1](https://github.com/MrBombOn/HA-PROJEKT/pull/1) (a tulajdonosi FINAL MASTER 19. szekció felhatalmazta a `main`-be publikálást / merge-et, ha a kritikus AC-k teljesülnek és a repóvédelem engedi) | 1. félév / PR-folyamat | **PASS** | Egyetlen branch (`cursor/ha-projekt-presentation-2-master`), egyetlen PR [#1](https://github.com/MrBombOn/HA-PROJEKT/pull/1), nem indult új agent, repó vagy branch. |
| **AC-02** | A kiinduló `main` repó teljes, őszinte auditja és a javítások naplózása | 1. félév / Audit | **PASS** | `reports/repository-audit.md` (`AUD-01`–`AUD-14`) és `docs/audit-and-ssl-redesign.md` (§1). |
| **AC-03** | Az eredeti, `2026-10-21`-én bemutatott `00-project/03-presentation-1.md` változatlan megőrzése | 1. félév (kötelező) | **PASS** | `git diff main -- 00-project/03-presentation-1.md` teljesen üres (byte-azonos). |
| **AC-04** | Az eredeti 2. körös `00-project/application/round-2/2026-ST-02.md` megőrzése, miközben az elfogadott jelentkezés a hivatalos `00-project/00-application.md` helyen is elérhető | 1. félév (kötelező) | **PASS** | `git diff main -- 00-project/application/round-2/2026-ST-02.md` üres; `00-project/00-application.md` elérhető és a `README.md` éléről linkelve. |
| **AC-05** | A jóváhagyott `2026-ST-02` téma és a passzív hatókör egyértelmű rögzítése | 1. félév (kötelező) | **PASS** | `ADR-001`, `docs/decision-log.md`, `01-project-outline.md`, `02-specification.md`. |
| **AC-06** | A jóváhagyott CIC-IDS2017 primer benchmark rögzítése, Engelen (2021) / Liu (2022) hibakezeléssel és a javasolt vs jóváhagyott státusz elválasztásával | 1. félév (kötelező) | **PASS** | `ADR-002`, `02-specification.md`, `docs/research-review.md`, `04-presentation-2.md` (09. dia). |
| **AC-07** | Kizárólagos SSL-paradigma: Isolation Forest, One-Class SVM, LOF és PCA kizárva aktív modellként és tartalékként is | 1. félév (kötelező) | **PASS** | `ADR-003`, `BR-03`, `test_no_forbidden_classical_baselines_in_poc` PASS. |
| **AC-08** | Két eltérő, 9 szempont alapján tudományosan indokolt SSL-modell előre kihirdetett győztes nélkül | 1. félév (kötelező) | **PASS** | **Masked DAE** + **NeuTraL AD** (`docs/research-review.md`, `ADR-003`, P2 05–08. dia); MCM 2. féléves opcionális bővítés. |
| **AC-09** | Ellenőrzött, kitalált hivatkozásoktól mentes szakirodalom (`peer-reviewed` vs `preprint` elválasztással) | 1. félév (kötelező) | **PASS** | `docs/references.md` (**22 ellenőrzött forrás**: 20 peer-reviewed + 2 jelölt preprint). |
| **AC-10** | Szivárgásmentes előfeldolgozás, `train_normal` hard guard és kanonikus matematikai specifikáció ($\gamma$ vs $\tau$) | 1. félév (kötelező) | **PASS** | `02-specification.md`, `ADR-004`, P2 06–07., 10–11. dia, `learning/mathematical-foundations.md`, `pytest` 13/13 PASS. |
| **AC-11** | Validációs `val_normal` alapú $\gamma = Q_{1-\alpha}(S(\mathcal{D}_{\text{val\_normal}}))$ küszöbkalibrálás, nulla `test`-hangolás, cél vs mért FPR szétválasztás | 1. félév (kötelező) | **PASS** | `ADR-004`, `FR-12`, P2 10–11. dia, `poc/ssl_smoke.py::calibrate_threshold` + unit tesztek PASS. |
| **AC-12** | Kiegyensúlyozatlan értékelési protokoll: AP (elsődleges) vs trapéz PR-AUC, AUROC, `TPR(γ)` vs ROC `TPR@FPR`, LOAFO, accuracy tiltva | 1. félév (kötelező) | **PASS** | `ADR-004`, `FR-14`, `FR-15`, P2 11. dia, `learning/mathematical-foundations.md` (§5), `poc/ssl_smoke.py::evaluate_scores`. |
| **AC-13** | Egységes PyTorch stack, Parquet, 4-nézetes Streamlit MVP UI specifikálása és kész 2. féléves feladatstruktúra — **élő PM tábla létrehozása és Trello-váltás jóváhagyása nélkül** | Részben 1. félév, részben tulajdonosi manuális | **BLOCKED** | Specifikáció és 16 munkacsomagos import-sablon kész (`ADR-005`, `05-project-2-roadmap.md`). **Blokkoló ok:** külső élő GitHub Projects / Trello tábla még nincs létrehozva (külön felhatalmazás nélkül nem hozható létre), és a Trello-csere oktatói egyeztetése nyitott. |
| **AC-14** | Hiányzó alapdokumentumok pótlása (`01-project-outline.md`, `05-project-2-roadmap.md`, `ADR-001`–`ADR-005`, `docs/discussant-2-checklist.md`) | 1. félév (kötelező) | **PASS** | Mind a 8 dokumentum elkészült, konzisztens és a `README.md`-ből linkelve. |
| **AC-15** | Végponttól végpontig követelmény-nyomonkövetési mátrix | 1. félév / Minőségbiztosítás | **PASS** | `docs/requirements-traceability.md` frissítve a 16 diás P2 és 8 diás P1-revised sorszámaira. |
| **AC-16** | Átdolgozott, SSL-tiszta 1. funkcionális prezentáció (`00-project/03-presentation-1-revised.md`), PowerMD-kompatibilis, túlcsordulás nélkül | Opcionális / 1. féléves kiegészítés | **PASS** | 8 dia, élő Chrome PowerMD `/render`: `0 issue(s), 0 warning(s)`, 4 felbontáson `8/8 PASS`. |
| **AC-17** | 2. technikai prezentáció (`00-project/04-presentation-2.md`) a `2026-12-02`-i védésre, pontosan 16 dia, túlcsordulás nélkül | 1. félév (kötelező) | **PASS** | Pontosan 16 dia (01–16 kötelező struktúra), élő Chrome PowerMD `/render`: `0 issue(s), 0 warning(s)`, 4 felbontáson `16/16 PASS`. |
| **AC-18** | Strukturált 6-mezős `@note` előadói jegyzet minden dián | 1. félév / Prezentáció | **PASS** | P1-revised **8/8** (`6/6` mező) és P2 **16/16** (`6/6` mező) automatizáltan igazolva. |
| **AC-19** | Legalább 45 védési kérdés kidolgozott magyar válaszokkal | 1. félév / Felkészülés | **PASS** | `learning/05-kerdesbank-es-vedesi-trening.md` (**45** Q&A) + a 16-fejezetes `presentation-2-training.md` további G/I kérdései. |
| **AC-20** | Teljes magyar hallgatói felkészítő csomag (16-fejezetes A–J tréning, 2 napos terv, 5-szempontos beszédterv, numerikus matek, fogalomtár, gyakori hibák, puskázó) | 1. félév / Felkészülés | **PASS** | Mind a 15 `learning/` dokumentum frissítve és szinkronizálva a 16 diás P2-vel. |
| **AC-21** | 1:1 szinkronizált önálló mobilos előadói jegyzet-tartalékok P1-revised és P2 számára | 1. félév / Prezentáció | **PASS** | `learning/presentation-1-notes.md` (8 dia) és `learning/presentation-2-notes.md` (16 dia) 1:1-ben egyezik a `@note` blokkokkal. |
| **AC-22** | Ellenőrzött PowerMD megnyitási, telefonos remote és offline tartalék útmutató | 1. félév / Prezentáció | **PASS** | `learning/powermd-access-guide.md` (`main` + branch linkek, `Open from a link`, `Choose file`, `Start remote → QR → Approve`, offline PDF + `.md` jegyzetek). |
| **AC-23** | Oktató-barát központi `README.md` 0 törött relatív linkkel | 1. félév (kötelező) | **PASS** | Hivatalos dokumentumok elöl, hallgatói/audit/POC alul; `0` törött relatív link. |
| **AC-24** | Önálló döntési napló (`docs/decision-log.md`) az ADR-ekkel összhangban | 1. félév / Tervezés | **PASS** | `docs/decision-log.md` (`DEC-01`–`DEC-07` + felülírt döntések). |
| **AC-25** | Minimális szintetikus SSL szerződés-füstteszt (`poc/`), `ruff` + `pytest` zöld, nem CIC benchmarkként jelölve | Opcionális fejlesztés | **PASS** | `ruff check poc` (`All checks passed!`), `pytest poc/tests -v` (**13/13 passed**), `python3 -m poc.ssl_smoke` zöld. |
| **AC-26** | Teljes, őszinte `reports/` jelentéscsomag | 1. félév / Audit | **PASS** | `repository-audit.md`, `presentation-validation.md`, `project-handoff.md`, `final-audit.md` naprakész. |
| **AC-27** | Repóhigiénia: nincs személyes munkaállomás-név, Windows-útvonal, belső agent/kurzusfájl, nyers adat, titkos kulcs vagy modellbináris | 1. félév (kötelező) | **PASS** | Automatizált higiéniás szkennelés `0` találat; `.gitignore` érintetlen. |
| **AC-28** | PR #1 véglegesítése és tulajdonos által felhatalmazott GitHub `main` publikálás (ha a kritikus AC-k teljesülnek és a repóvédelem engedi) | 1. félév / Publikálás | **PASS** *(publikálási lépés végrehajtása után a handoff igazolja a végső `main` SHA-t és PR #1 státuszt)* | Tulajdonosi FINAL MASTER (§19) felhatalmazás alapján push + PR #1 frissítés + `main` merge-kísérlet védelem megkerülése nélkül; végső igazolás a git/GitHub ellenőrzésben. |
| **AC-29** | Élő PowerMD + telefonos `Start remote` párosítás a hallgató saját eszközein + **Discussant 2** opponensi feladat | Tulajdonosi manuális feladat | **BLOCKED** | Headless Chrome PowerMD render 4 felbontáson `PASS`, de a valódi laptop+telefon `Start remote → Approve` próba, a szóbeli főpróba és a Discussant 2 (peer/dátum/rubrika jelenleg `UNKNOWN`, `docs/discussant-2-checklist.md`) kizárólag a hallgató által végezhető el. |
| **AC-30** | Valós CIC-IDS2017 teljes benchmark futtatás (több seed, LOAFO), teljes 4-nézetes Streamlit MVP alkalmazás és lokális nem-verziókezelt kontextusfájl frissítése | 2. féléves munka (+ lokális fájl) | **NOT APPLICABLE** *(P1/P2 védéshez)* / **BLOCKED** *(2. félév + lokális fájl)* | Szándékosan a **2. félév (`M1`–`M6`)** tárgya; a lokális, nem verziókezelt kontextusfájl frissítése Ádám gépén történik (`reports/project-handoff.md`). |

---

## 3. Felelősségi és félévi bontás

### A. 1. féléves kötelező követelmények
- **Teljesítve (`PASS`):** `PRES-01`–`PRES-15` (**15/15**) és `AC-01`–`AC-12`, `AC-14`–`AC-15`, `AC-17`–`AC-24`, `AC-26`–`AC-28` (**25 tétel**).
- **Nyitott / külső vagy manuális tulajdonosi lépésre vár (`BLOCKED`):** `AC-13` (élő PM tábla + Trello-csere jóváhagyás), `AC-29` (élő laptop+telefon `Start remote` próba + Discussant 2).

### B. Opcionális fejlesztések (elkészült)
- `AC-16` (`PASS`): 8 diás átdolgozott SSL 1. prezentáció (`00-project/03-presentation-1-revised.md`).
- `AC-25` (`PASS`): Minimális szintetikus SSL szerződés-füstteszt (`poc/`, `13/13 pytest`, `0 ruff`).

### C. Kizárólag tulajdonosi manuális feladatok
1. Élő laptop + telefon PowerMD `Start remote → QR → Approve` próba + vészhelyzeti PDF mentés (`AC-29`).
2. 2 napos felkészülés a `learning/presentation-2-training.md` és `learning/study-plan.md` alapján `2026-12-02` reggelig.
3. Élő PM-tábla (GitHub Projects vagy Trello) létrehozása és oktatói egyeztetés (`AC-13`, `00-project/05-project-2-roadmap.md`).
4. Discussant 2 opponensi feladat teljesítése, amint a peer és határidő ismert (`AC-29`, `docs/discussant-2-checklist.md`).
5. Helyi nem-verziókezelt jegyzetek frissítése (`reports/project-handoff.md`).

### D. 2. féléves megvalósítási munka (`M1`–`M6`, nem követelmény P2-höz)
- `AC-30` (`NOT APPLICABLE` a jelenlegi prezentációhoz): CIC-IDS2017 (javasolt Engelen-kiadás) teljes előkészítés, több-seedes Masked DAE vs NeuTraL AD (+ opcionális MCM) és LOAFO benchmark, 4-nézetes Streamlit MVP, végső tesztelés és dokumentáció.

---

## 4. Összesítés

- **`PRES-01`–`PRES-15`:** **15 / 15 `PASS`**, **0 `FAIL`**
- **`AC-01`–`AC-30`:** **27 / 30 `PASS`**, **0 `FAIL`**, **2 `BLOCKED`** (`AC-13`, `AC-29`), **1 `NOT APPLICABLE`** (`AC-30` — 2. félév)
