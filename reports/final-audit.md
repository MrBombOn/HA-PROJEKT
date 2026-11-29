# Végső elfogadási audit — Final Audit (`AC-01`–`AC-30`)

**Projekt:** `2026-ST-02` — *Hálózati anomáliák felismerése önfelügyelt gépi tanulással*  
**Repozitórium:** `https://github.com/MrBombOn/HA-PROJEKT`  
**Branch:** `cursor/ha-projekt-presentation-2-master` · **PR:** [#1](https://github.com/MrBombOn/HA-PROJEKT/pull/1) (nyitva, **nincs merge-elve**)  
**Audit dátuma:** 2026-11-29  
**Védési határidő:** `2026-12-02` (szerda reggel)

> **Módszertani megjegyzés (`FIX-13`):** Ez az audit visszaállítja az eredeti `AC-01`–`AC-30` sorszámozást és érdemi ellenőrzési szigorát anélkül, hogy bármely kritériumot felpuhítana vagy átfogalmazna a `PASS` arány növelése érdekében. Minden tétel pontosan egy státuszt kap (**`PASS`** / **`FAIL`** / **`BLOCKED`** / **`NOT APPLICABLE`**), és a táblát a 2. fejezet négy élesen elkülönített felelősségi körre bontja (*1. féléves követelmények*, *opcionális fejlesztések*, *kizárólag tulajdonosi manuális feladatok*, *2. féléves munka*). **Fontos:** A valós CIC-IDS2017 benchmark mérés **nem** követelmény a jelenlegi 1. féléves prezentáció elkészüléséhez; a végső tantárgyi elfogadást pedig csak a független emberi review és a tulajdonosi manuális lépések után lehet kimondani.

---

## 1. Teljes elfogadási kritérium-mátrix (`AC-01`–`AC-30`)

| AC ID | Kritérium (eredeti 30 pontos mesterhatókör) | Kategória | Státusz | Ellenőrzött bizonyíték vagy pontos blokkoló ok |
| --- | --- | --- | --- | --- |
| **AC-01** | Egyetlen feature branch (`cursor/ha-projekt-presentation-2-master`) a `main`-ről, egyetlen nyitott PR, nincs automatikus merge és nincs `main` push | 1. félév / PR-folyamat | **PASS** | Branch a `main` (`be049de`) commitról; egyetlen nyitott PR [#1](https://github.com/MrBombOn/HA-PROJEKT/pull/1); `main` érintetlen; nincs merge. |
| **AC-02** | A kiinduló `main` repó teljes, őszinte auditja és a javítások naplózása | 1. félév / Audit | **PASS** | `reports/repository-audit.md` (`AUD-01`–`AUD-14`) és `docs/audit-and-ssl-redesign.md` (§1). |
| **AC-03** | Az eredeti, `2026-10-21`-én bemutatott `00-project/03-presentation-1.md` változatlan megőrzése | 1. félév (kötelező) | **PASS** | `git diff main -- 00-project/03-presentation-1.md` teljesen üres (byte-azonos). |
| **AC-04** | Az eredeti 2. körös `00-project/application/round-2/2026-ST-02.md` megőrzése, miközben az elfogadott jelentkezés a hivatalos `00-project/00-application.md` helyen is elérhető | 1. félév (kötelező) | **PASS** | `git diff main -- 00-project/application/round-2/2026-ST-02.md` üres; `00-project/00-application.md` létrehozva és a `README.md` éléről közvetlenül linkelve (javasolt elhelyezés dokumentálva). |
| **AC-05** | A jóváhagyott `2026-ST-02` téma és a passzív hatókör egyértelmű rögzítése | 1. félév (kötelező) | **PASS** | `docs/decisions/ADR-001-topic-and-scope.md`, `docs/decision-log.md`, `00-project/01-project-outline.md`, `00-project/02-specification.md`. |
| **AC-06** | A jóváhagyott CIC-IDS2017 primer benchmark rögzítése, Engelen et al. (2021/2022) / Liu et al. (2022) hibakezeléssel és a javasolt vs jóváhagyott státusz őszinte elválasztásával | 1. félév (kötelező) | **PASS** | `ADR-002`, `02-specification.md` (§5.1), `docs/research-review.md` (§3), `04-presentation-2.md` (8. dia): CIC-IDS2017 jóváhagyott; Engelen-kiadás **javasolt**, nem külön jóváhagyottként feltüntetve. |
| **AC-07** | Kizárólagos SSL-paradigma: Isolation Forest, One-Class SVM, LOF és PCA kizárva aktív modellként és tartalékként is | 1. félév (kötelező) | **PASS** | `ADR-003`, `BR-03`, `poc/tests/test_ssl_smoke.py::test_no_forbidden_classical_baselines_in_poc` PASS; aktív dokumentumokban kizárólag tiltásként/kivezetésként szerepelnek. |
| **AC-08** | Két eltérő, 9 szempont alapján tudományosan indokolt SSL-modell előre kihirdetett győztes nélkül | 1. félév (kötelező) | **PASS** | **Masked DAE** (Modell A) + **NeuTraL AD** (Modell B, Qiu et al., ICML 2021), 9-kritériumos összevetéssel (`docs/research-review.md`, `ADR-003`), **MCM** (ICLR 2024) 2. féléves opcionális SSL bővítményként, előre kihirdetett győztes nélkül. |
| **AC-09** | Ellenőrzött, kitalált hivatkozásoktól mentes szakirodalom (`peer-reviewed` vs `preprint` elválasztással) | 1. félév (kötelező) | **PASS** | `docs/references.md` (**22 ellenőrzött forrás**: 20 peer-reviewed + 2 egyértelműen jelölt preprint, DOI/venue/URL adatokkal) és `docs/research-review.md`. |
| **AC-10** | Szivárgásmentes adat-előfeldolgozás, `train_normal` hard guard és kanonikus matematikai specifikáció ($\gamma$ vs $\tau$ egyértelműsítéssel) | 1. félév (kötelező) | **PASS** | `02-specification.md` (`FR-07`, `FR-08`, §4.3), `ADR-004`, `04-presentation-2.md` (5–6., 9–10. dia), `learning/mathematical-foundations.md` (6 Python-ellenőrzött példa); `poc/tests/test_ssl_smoke.py` 13/13 PASS. |
| **AC-11** | Validációs `val_normal` alapú $\gamma = Q_{1-\alpha}(S(\mathcal{D}_{\text{val\_normal}}))$ küszöbkalibrálás, nulla `test`-hangolás, célérték vs mért FPR szétválasztás | 1. félév (kötelező) | **PASS** | `ADR-004`, `FR-12`, `04-presentation-2.md` (10. dia), `poc/ssl_smoke.py::calibrate_threshold`, `test_threshold_calibrated_only_on_val_normal` és `test_threshold_boundary_is_inclusive_ge` PASS. |
| **AC-12** | Kiegyensúlyozatlan értékelési protokoll: Average Precision (AP, elsődleges) vs trapéz PR-AUC, AUROC, $\text{TPR}(\gamma)$ vs ROC-alapú TPR@FPR, LOAFO, accuracy elutasítása | 1. félév (kötelező) | **PASS** | `ADR-004`, `FR-14`, `FR-15`, `04-presentation-2.md` (10. dia), `learning/mathematical-foundations.md` (§5, Python-ellenőrzött `AP=0.8333` vs `trapéz=0.7917`), `poc/ssl_smoke.py::evaluate_scores`. |
| **AC-13** | Egységes PyTorch technológiai stack, Parquet, 4-nézetes Streamlit MVP UI specifikálása és kész 2. féléves feladatstruktúra — **élő PM tábla létrehozása és Trello-váltás jóváhagyása nélkül** | Részben 1. félév, részben tulajdonosi manuális | **BLOCKED** | **Specifikáció és feladatstruktúra kész:** `ADR-005`, `02-specification.md` (§6, §9), `05-project-2-roadmap.md` (`M1`–`M6`, `WP-01`–`WP-16`, CSV import sablon, létrehozási útmutató). **Blokkoló ok:** élő GitHub Projects / Trello tábla még **nem létezik**, és a kurzus által említett Trello helyettesítéséhez nincs oktatói/tulajdonosi visszaigazolás (külső tábla létrehozása tulajdonosi felhatalmazás nélkül tiltott). |
| **AC-14** | Hiányzó alapdokumentumok pótlása (`01-project-outline.md`, `05-project-2-roadmap.md`, `ADR-001`–`ADR-005`, `docs/discussant-2-checklist.md`) | 1. félév (kötelező) | **PASS** | Mind a 8 dokumentum elkészült, egymással konzisztens és a `README.md`-ből közvetlenül elérhető. |
| **AC-15** | Végponttól végpontig követelmény-nyomonkövetési mátrix (döntések → követelmények → architektúra → tesztek → diák) | 1. félév / Minőségbiztosítás | **PASS** | `docs/requirements-traceability.md` frissítve a végleges `FR-01..20`, `BR-01..12`, `NFR-01..07`, `ADR-001..05` és 13/13 teszt hivatkozásokkal. |
| **AC-16** | Átdolgozott, SSL-tiszta 1. funkcionális prezentáció (`00-project/03-presentation-1-revised.md`), PowerMD-kompatibilis, nem mélytanulási előadásként | Opcionális / 1. féléves kiegészítés | **PASS** | 8 dia, funkcionális fókusz (probléma, cél, szereplők, funkciók, követelmények, hatókör, P1 óta történt változások), élő headless Chrome PowerMD render: **`No issues found.`**, `0` KaTeX hiba, `2` Mermaid SVG. |
| **AC-17** | 2. technikai prezentáció (`00-project/04-presentation-2.md`) a `2026-12-02`-i védésre, minden kötelező technikai blokkal, túlzsúfoltság nélkül | 1. félév (kötelező) | **PASS** | 13 dia, 5 blokk, minden kötelező téma lefedve, élő headless Chrome PowerMD render: **`No issues found.`**, `0` KaTeX hiba, `2` Mermaid SVG (`reports/presentation-validation.md`). |
| **AC-18** | Strukturált 6-mezős `@note` előadói jegyzet minden dián (`FŐ MONDAT`, `MONDD EL`, `FOGALMAK`, `FIGYELJ`, `ÁTVEZETÉS`, tartalmi diákon `VÁRHATÓ KÉRDÉS`) | 1. félév / Prezentáció | **PASS** | Automatizált szkripttel ellenőrizve: P1-revised 8/8 dia (7/8 `VÁRHATÓ KÉRDÉS`), P2 13/13 dia (12/13 `VÁRHATÓ KÉRDÉS`), frissített kanonikus $\gamma$/$\tau$/AP tartalommal. |
| **AC-19** | Legalább 40 védési kérdés kidolgozott magyar válaszokkal, szinkronban a végleges specifikációval és P2-vel | 1. félév / Felkészülés | **PASS** | `learning/05-kerdesbank-es-vedesi-trening.md` — **45** magyar védési kérdés és mintaválasz, szinkronizálva a $\gamma$/$\tau$, AP vs PR-AUC, MCM és Trello vs GitHub Projects pontokkal. |
| **AC-20** | Teljes magyar hallgatói felkészítő csomag (2 napos terv, modellenként 10 megértési pont, 5-szempontos beszédterv, rövid puskázó, ellenőrzött numerikus matematika, fogalomtár, gyakori hibák) | 1. félév / Felkészülés | **PASS** | Mind a 14 `learning/` fájl frissítve és szinkronizálva (`study-plan.md`, `01`–`05`, `mathematical-foundations.md` 6 Python-ellenőrzött példával, `slide-by-slide-speaking-guide.md` 5 szemponttal/dia, `quick-revision.md`, `common-mistakes.md`). |
| **AC-21** | 1:1 szinkronizált önálló mobilos előadói jegyzet-tartalékok P1-revised és P2 számára | 1. félév / Prezentáció | **PASS** | `learning/presentation-1-notes.md` (8 dia) és `learning/presentation-2-notes.md` (13 dia), automatizált ellenőrzővel igazolva 1:1 szinkronban a prezentációk `@note` blokkjaival. |
| **AC-22** | Hivatalos dokumentáció alapján ellenőrzött PowerMD megnyitási, telefonos remote és offline tartalék útmutató működő GitHub linkekkel (publikus vs privát megkülönböztetéssel) | 1. félév / Prezentáció | **PASS** | `learning/powermd-access-guide.md`: `https://prmd.atom-forge.eu/docs` és élő UI alapján ellenőrizve (`Open from a link`, `Choose file`, `Start remote` → QR / `Copy link` → `Approve`, unencrypted relay figyelmeztetés, branch + `main` URL-ek). |
| **AC-23** | Oktató-barát központi `README.md` (hivatalos beadandók elöl, hallgatói/belső/POC elkülönítve alul) 0 törött relatív linkkel | 1. félév (kötelező) | **PASS** | `README.md` átszervezve (`FIX-10`); automatizált link-ellenőrző szkript `0` törött relatív linket igazolt a teljes repóban. |
| **AC-24** | Önálló döntési napló (`docs/decision-log.md`) az aktív és felülírt döntésekkel, összhangban az ADR-ekkel | 1. félév / Tervezés | **PASS** | `docs/decision-log.md` (`DEC-01`–`DEC-07` + felülírt döntések + MCM / Engelen / PM státusz frissítve). |
| **AC-25** | Minimális szintetikus SSL szerződés-füstteszt (`poc/`) hiba- és szivárgásvédelmi regressziós tesztekkel, `ruff` + `pytest` zöld, nem CIC benchmarkként jelölve | Opcionális fejlesztés | **PASS** | `poc/ssl_smoke.py` + `poc/tests/test_ssl_smoke.py`; `ruff check poc` (`All checks passed!`), `pytest poc/tests -v` (**13/13 passed**), `python3 -m poc.ssl_smoke` zöld, `dataset: "SYNTHETIC_SMOKE_ONLY_NOT_CICIDS2017"`, AP és trapéz PR-AUC elkülönítve. |
| **AC-26** | Teljes, őszinte `reports/` jelentéscsomag (`repository-audit`, `presentation-validation`, `project-handoff`, `final-audit`) | 1. félév / Audit | **PASS** | Mind a 4 jelentés naprakész, valós parancskimenetekkel és élő headless Chrome PowerMD adatokkal. |
| **AC-27** | Repóhigiénia: nincs személyes munkaállomás-név, Windows-útvonal, belső agent/kurzusfájl, nyers adat, titkos kulcs vagy modellbináris | 1. félév (kötelező) | **PASS** | Automatizált higiéniás szkennelés `0` találat; `.gitignore` érintetlen; `git ls-files` nem tartalmaz nyers adathalmazt, titkot vagy `.pt` binárist. |
| **AC-28** | PR #1 frissített végleges leírással és **független emberi review + kézi merge jóváhagyással** | Részben 1. félév, részben tulajdonosi manuális | **BLOCKED** | **PR #1 leírás frissítve** (`ManagePullRequest` útján), minden teszt és validáció csatolva. **Blokkoló ok:** a független emberi átvizsgálás és a `main`-be történő kézi merge a tulajdonos feladata (automatikus merge tiltott). |
| **AC-29** | Élő PowerMD + telefonos `Start remote` párosítás és kivetítős védési főpróba a hallgató saját eszközein + **Discussant 2** opponensi feladat teljesítése | Tulajdonosi manuális feladat | **BLOCKED** | **Élő headless Chrome PowerMD render:** `PASS` (`No issues found.` P1-revised és P2 esetén is). **Blokkoló ok:** (1) a laptop + telefon élő `Start remote` / `Approve` próba és a szóbeli védési főpróba csak Ádám saját eszközein végezhető el; (2) a Discussant 2 (15 pont, min. 6 pont) kijelölt peer-je, dátuma és rubrikája jelenleg `UNKNOWN` (`docs/discussant-2-checklist.md`). |
| **AC-30** | Valós CIC-IDS2017 (Engelen-kiadás) teljes benchmark futtatás (több seed, AP / AUROC / $\text{TPR}(\gamma)$ / mért FPR / LOAFO), teljes 4-nézetes Streamlit MVP alkalmazás és lokális nem-verziókezelt kontextusfájl frissítése | 2. féléves munka (+ 1 lokális tulajdonosi lépés) | **NOT APPLICABLE** *(P1/P2 védéshez)* / **BLOCKED** *(2. félév + lokális fájl)* | **Nem követelmény a `2026-12-02`-i 1. féléves prezentációhoz:** a teljes implementáció és valós CIC-IDS2017 mérés szándékosan a **2. félév (Projekt 2, `M1`–`M6`)** tárgya (`BR-10`: nincs kitalált mérési eredmény). A lokális, nem verziókezelt kontextusfájl frissítése Ádám gépén történik a `reports/project-handoff.md` alapján. |

---

## 2. Felelősségi és félévi bontás (`FIX-13` kötelező csoportosítás)

### A. 1. féléves kötelező követelmények (Projekt 1 / Presentation 2 védési készség)
- **Teljesítve (`PASS` — repószintű technikai és dokumentációs készség):** `AC-01`, `AC-02`, `AC-03`, `AC-04`, `AC-05`, `AC-06`, `AC-07`, `AC-08`, `AC-09`, `AC-10`, `AC-11`, `AC-12`, `AC-14`, `AC-15`, `AC-17`, `AC-18`, `AC-19`, `AC-20`, `AC-21`, `AC-22`, `AC-23`, `AC-24`, `AC-26`, `AC-27` (**24 tétel**).
- **Részben nyitva — tulajdonosi/oktatói lépésre vár (`BLOCKED`):**
  - `AC-13` (élő PM tábla létrehozása és Trello vs GitHub Projects egyeztetése),
  - `AC-28` (PR #1 független review és kézi merge `main`-be),
  - `AC-29` (élő laptop+telefon PowerMD `Start remote` próba + Discussant 2 opponensi feladat, amint peer/dátum érkezik).

### B. Opcionális fejlesztések (elkészült, de nem szigorú kurzus-minimum)
- `AC-16` (`PASS`): Átdolgozott, SSL-tiszta 1. prezentáció (`00-project/03-presentation-1-revised.md`, élő PowerMD `No issues found.`).
- `AC-25` (`PASS`): Minimális szintetikus SSL szerződés-füstteszt (`poc/ssl_smoke.py`, `13/13 pytest`, `0 ruff`) — szándékosan minimális, nem helyettesíti a 2. féléves alkalmazást.
- Opcionális 2. féléves SSL modell-bővítményként dokumentált **MCM** (Yin et al., ICLR 2024) a `docs/research-review.md` és `ADR-003` dokumentumokban.

### C. Kizárólag tulajdonosi manuális feladatok (automatizált agent által nem elvégezhetők)
1. **PR #1 független átnézése és merge-elése `main`-be** (`AC-28`), hogy a `main` nyers PowerMD linkje éljen a védésre.
2. **Élő laptop + telefon PowerMD `Start remote` / `Approve` főpróba** és a 10 perces szóbeli védés begyakorlása (`AC-29`).
3. **2 napos hallgatói tanulás** a `learning/study-plan.md` és `learning/quick-revision.md` alapján `2026-12-02` reggelig.
4. **Projektmenedzsment tábla létrehozása és Trello vs GitHub Projects egyeztetése** az oktatóval/témavezetővel (`AC-13`, `00-project/05-project-2-roadmap.md` §5–§6).
5. **Discussant 2 (technikai opponens)** feladat teljesítése a `docs/discussant-2-checklist.md` segítségével, amint a peer, határidő és rubrika ismertté válik (`AC-29`).
6. **Helyi nem-verziókezelt projekt-kontextus frissítése** a `reports/project-handoff.md` alapján (`AC-30`).

### D. 2. féléves megvalósítási munka (Projekt 2, `M1`–`M6` — NEM követelmény P2-höz)
- `AC-30` (`NOT APPLICABLE` a jelenlegi prezentációhoz):
  - Valós CIC-IDS2017 (javasolt Engelen-kiadás) beszerzése, tisztítása és nap/idő-tudatos Parquet előkészítése (`M1`).
  - Valós, több-seed-es **Masked DAE** vs **NeuTraL AD** (és opcionálisan **MCM**) tanítás, `val_normal` $\gamma$ küszöbkalibrálás, AP / trapéz PR-AUC / AUROC / $\text{TPR}(\gamma)$ / mért teszt FPR és **LOAFO** kísérletek (`M2`–`M4`).
  - Teljes 4-nézetes passzív **Streamlit MVP UI** és JSON/CSV export (`M5`).
  - Teljes teszt- és CI-csomag, végső kiértékelő jelentés és záróvédés (`M6`).

---

## 3. Összesítés (`AC-01`–`AC-30`)

- **`PASS`:** **26 / 30** (`AC-01`–`AC-12`, `AC-14`–`AC-27`)
- **`FAIL`:** **0 / 30**
- **`BLOCKED` (valós tulajdonosi/külső okkal):** **3 / 30** (`AC-13`, `AC-28`, `AC-29`)
- **`NOT APPLICABLE` (1. féléves P2-höz; 2. féléves hatókör + lokális fájl):** **1 / 30** (`AC-30`)

> **Végső őszinteségi megjegyzés:** A repó és a `00-project/04-presentation-2.md` technikai, tudományos, matematikai és PowerMD render szempontból felkészített állapotban áll független review-ra. A teljes tantárgyi elfogadáshoz azonban elengedhetetlen a fenti C pontban felsorolt tulajdonosi manuális lépések elvégzése; tökéletességet vagy végleges elfogadást az audit nem állít.
