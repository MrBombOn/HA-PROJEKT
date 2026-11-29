# Végső elfogadási audit — Final Audit (`AC-01`–`AC-30`)

**Projekt:** `2026-ST-02` — *Hálózati anomáliák felismerése önfelügyelt gépi tanulással*  
**Repozitórium:** `https://github.com/MrBombOn/HA-PROJEKT`  
**Branch:** `cursor/ha-projekt-presentation-2-master` · **PR:** [#1](https://github.com/MrBombOn/HA-PROJEKT/pull/1) (nyitva, **nincs merge-elve**)  
**Audit dátuma:** 2026-11-29

---

## 1. Elfogadási kritériumok mátrixa (`AC-01`–`AC-30`)

| AC ID | Elfogadási kritérium | Státusz | Ellenőrzött bizonyíték / Blokkoló ok |
| --- | --- | --- | --- |
| **AC-01** | Egyetlen feature branch (`cursor/ha-projekt-presentation-2-master`) a `main`-ről, egyetlen PR, nincs merge | **PASS** | Branch a `main` (`be049de`) commitról nyitva; egyetlen PR [#1](https://github.com/MrBombOn/HA-PROJEKT/pull/1) nyitva, nem merge-elve. |
| **AC-02** | Kiinduló repó teljes auditja dokumentálva | **PASS** | `reports/repository-audit.md` + `docs/audit-and-ssl-redesign.md` (§1). |
| **AC-03** | Történeti `00-project/03-presentation-1.md` érintetlenül megőrizve | **PASS** | `git diff main -- 00-project/03-presentation-1.md` üres. |
| **AC-04** | Történeti `00-project/application/round-2/2026-ST-02.md` érintetlenül megőrizve | **PASS** | `git diff main -- 00-project/application/round-2/2026-ST-02.md` üres. |
| **AC-05** | Téma (`2026-ST-02`) és passzív hatókör jóváhagyottként rögzítve | **PASS** | `docs/decisions/ADR-001-topic-and-scope.md`, `docs/decision-log.md`, `00-project/01-project-outline.md`, `00-project/02-specification.md`. |
| **AC-06** | CIC-IDS2017 jóváhagyott primer adathalmazként rögzítve, Engelen/Liu hibákkal | **PASS** | `docs/decisions/ADR-002-primary-dataset-cicids2017.md`, `docs/research-review.md` (§3), `00-project/02-specification.md`, `04-presentation-2.md` (8. dia). |
| **AC-07** | Kizárólagos SSL-paradigma: nincs Isolation Forest / OCSVM / LOF / PCA aktív detektorként vagy tartalékként | **PASS** | `ADR-003`, `BR-03`, `poc/tests/test_ssl_smoke.py::test_no_forbidden_classical_baselines_in_poc` PASS; repószintű szövegellenőrzés igazolja, hogy csak tiltásként/kivezetésként szerepelnek. |
| **AC-08** | Két eltérő, tudományosan megalapozott SSL-modell előre kihirdetett győztes nélkül | **PASS** | Modell A (**Masked DAE**) + Modell B (**NeuTraL AD**, Qiu et al., ICML 2021) + SSL-only tartalékok (SCARF/SubTab) az `ADR-003`-ban és `04-presentation-2.md` 5–7. diáin. |
| **AC-09** | Ellenőrzött irodalmi áttekintés és forrás-adatlapok (`peer-reviewed` vs `preprint` megkülönböztetéssel, 0 kitalált hivatkozás) | **PASS** | `docs/research-review.md` és `docs/references.md` (15 ellenőrzött forrás: 13 peer-reviewed + 2 egyértelműen jelölt arXiv preprint, DOI/arXiv azonosítókkal). |
| **AC-10** | Szivárgásmentes előfeldolgozási és normal-only split protokoll (`FR-07`, `FR-08`) | **PASS** | `00-project/02-specification.md`, `ADR-004`, `poc/ssl_smoke.py::prepare_splits`, `pytest` szerződéstesztek PASS. |
| **AC-11** | Validáció-alapú FPR küszöbkalibrálás (`val_normal`, nulla `test`-hangolás) | **PASS** | `ADR-004`, `FR-12`, `poc/ssl_smoke.py::calibrate_threshold`, `test_threshold_calibrated_only_on_val_normal` PASS. |
| **AC-12** | Kiegyensúlyozatlan metrikák (PR-AUC, AUROC, TPR@FPR) + LOAFO protokoll, accuracy elutasítása | **PASS** | `ADR-004`, `FR-10`, `FR-14`, `FR-15`, `04-presentation-2.md` 10. dia, `learning/mathematical-foundations.md` (§4). |
| **AC-13** | Egységes PyTorch stack, Parquet, korlátozott `scikit-learn`, Streamlit 4-nézetes MVP UI, GitHub Projects | **PASS** | `ADR-005`, `00-project/02-specification.md` (§6, §9), `00-project/05-project-2-roadmap.md`, `04-presentation-2.md` 11–12. dia. |
| **AC-14** | Hiányzó alapdokumentumok pótlása (`01-project-outline.md`, `05-project-2-roadmap.md`, `ADR-001..005`) | **PASS** | Mind a 7 fájl létrehozva és összekapcsolva a `README.md`-ből. |
| **AC-15** | Követelmény-nyomonkövetési mátrix (döntések → követelmények → architektúra → tesztek → diák) | **PASS** | `docs/requirements-traceability.md`. |
| **AC-16** | Átdolgozott 1. prezentáció (`00-project/03-presentation-1-revised.md`), PowerMD-kompatibilis, SSL-tiszta | **PASS** | 8 dia, validált PowerMD szerkezet (`reports/presentation-validation.md`). |
| **AC-17** | 2. prezentáció (`00-project/04-presentation-2.md`), 2026-12-02 védésre kész, PowerMD-kompatibilis | **PASS** | 13 dia, 5 tematikus blokk, validált PowerMD szerkezet (`reports/presentation-validation.md`). |
| **AC-18** | Minden dián strukturált `@note` előadói jegyzet (`FŐ MONDAT`, `MONDD EL`, `FOGALMAK`, `FIGYELJ`, `ÁTVEZETÉS`, releváns diákon `VÁRHATÓ KÉRDÉS`) | **PASS** | Automatizált szkripttel igazolva: P1-revised 8/8 dia (7/8 `VÁRHATÓ KÉRDÉS`), P2 13/13 dia (12/13 `VÁRHATÓ KÉRDÉS`). |
| **AC-19** | Legalább 40 védési kérdés kidolgozott válaszokkal magyarul | **PASS** | `learning/05-kerdesbank-es-vedesi-trening.md` — **45** témakörönként csoportosított kérdés és válasz. |
| **AC-20** | Teljes magyar hallgatói felkészítő csomag (`study-plan`, `common-mistakes`, `quick-revision`, `mathematical-foundations` numerikus példákkal, `slide-by-slide-speaking-guide`, alapmodulok, fogalomtár) | **PASS** | Mind a 11 tartalmi tananyagfájl + `learning/README.md` elkészült; `mathematical-foundations.md` 4 numerikus mintapéldát tartalmaz. |
| **AC-21** | Önálló mobilos előadói jegyzet tartalékok P1-revised és P2 számára | **PASS** | `learning/presentation-1-notes.md` (8 dia) és `learning/presentation-2-notes.md` (13 dia), 100%-ban szinkronban a diák `@note` blokkjaival. |
| **AC-22** | PowerMD használati, linkelési és offline tartalék útmutató | **PASS** | `learning/powermd-access-guide.md` (`main` + PR branch nyers URL-ek, telefonos mód, offline terv, szintaktikai szabályok). |
| **AC-23** | Központi `README.md` navigáció működő relatív linkekkel minden dokumentumra | **PASS** | `README.md` frissítve; automatizált relatív link-ellenőrző szkript 0 törött linket igazolt az összes `.md` fájlban. |
| **AC-24** | Önálló döntési napló (`docs/decision-log.md`) az aktív és felülírt döntésekkel | **PASS** | `docs/decision-log.md` (`DEC-01`–`DEC-07` + felülírt elemek + ADR-linkek). |
| **AC-25** | Minimális futtatható szintetikus SSL POC + egységtesztek és linter (`ruff`, `pytest`), egyértelműen nem CIC-benchmarkként jelölve | **PASS** | `poc/ssl_smoke.py`, `poc/tests/test_ssl_smoke.py`; `ruff check poc` 0 hiba, `pytest poc/tests -v` 8/8 PASS, `dataset: "SYNTHETIC_SMOKE_ONLY_NOT_CICIDS2017"`. |
| **AC-26** | Teljes `reports/` dokumentáció (`repository-audit`, `presentation-validation`, `project-handoff`, `final-audit`) | **PASS** | Mind a 4 jelentés elkészült a `reports/` könyvtárban. |
| **AC-27** | Repóhigiénia: nincs személyes munkaállomás-hivatkozás, Windows-útvonal, belső agent/kurzusfájl, nyers adat vagy modellbináris | **PASS** | Automatizált higiéniás szkennelés: 0 tiltott találat; `git ls-files` nem tartalmaz nyers CSV/Parquet/`.pt` fájlt. |
| **AC-28** | 20 pontos végleges PR-leírás a PR #1-en | **PASS** | PR [#1](https://github.com/MrBombOn/HA-PROJEKT/pull/1) leírása a 20 pontos végleges szerkezettel frissítve. |
| **AC-29** | Élő böngészős PowerMD és telefonos QR-szinkron vizuális ellenőrzés a hallgató által | **BLOCKED** | **Valós ok:** Az autonóm felhős környezetben a prezentáció élő kivetítőn és Ádám saját telefonján nem próbálható ki; a PowerMD szintaxis automatizáltan validálva (`PASS`), a végső vizuális főpróba Ádám manuális feladata 2026-12-02 előtt (`learning/powermd-access-guide.md`). |
| **AC-30** | Valós CIC-IDS2017 benchmark mérés, PR-AUC/LOAFO eredménytábla és lokális nem-verziókezelt kontextusfájl frissítése | **BLOCKED** | **Valós ok:** (1) A nyers CIC-IDS2017 adathalmaz és a teljes kísérleti futtatás szándékosan a **2. félév (Projekt 2, M1–M4)** hatóköre (`BR-10`: nem találunk ki számokat); (2) a hallgató lokális gépén lévő nem-verziókezelt fájl a felhős futtatókörnyezetből nem elérhető — ehhez elkészült a szanitizált `reports/project-handoff.md`. |

---

## 2. Összesítés

- **PASS:** 28 / 30 (`AC-01`–`AC-28`)
- **FAIL:** 0 / 30
- **BLOCKED (valós, dokumentált okkal — manuális/hallgatói vagy 2. féléves lépés):** 2 / 30 (`AC-29`, `AC-30`)

---

## 3. Futtatott ellenőrzések valós naplóösszefoglalója

- `ruff check poc` → `All checks passed!` (exit code 0)
- `pytest poc/tests -v` → `8 passed` (exit code 0)
- `python3 -m poc.ssl_smoke` → sikeres szintetikus füstteszt futás (`MaskedDAE` + `NeuTraLAD` DCL)
- PowerMD, 6-mezős `@note`, relatív Markdown linkek és repóhigiénia ellenőrző szkript → 0 hiba, 0 törött link, 0 tiltott kifejezés.
