# Döntési napló — Decision Log (`2026-ST-02`)

**Projekt:** `2026-ST-02` — *Hálózati anomáliák felismerése önfelügyelt gépi tanulással*  
**Hallgató:** Horváth Ádám (DJLZI4) · **Témavezető (projektbrief szerint):** Tamás STORCZ  
**Utolsó frissítés:** 2026-11-29

Ez az önálló döntési napló rögzíti a projekt összes mérvadó szakmai, témavezetői és architektúrai döntését, a javasolt (megerősítésre váró) elrendezéseket, a felülírt korai megoldásokat és a kapcsolódó ADR-fájlokat (`docs/decisions/`).

---

## 1. Aktív döntések és státuszuk

| Döntés ID | Dátum | Döntés tárgya | Álláspont és jóváhagyási státusz | Forrás / ADR | Érintett artefaktok |
| --- | --- | --- | --- | --- | --- |
| **DEC-01** | 2026-10 / 2026-11 | Téma és passzív hatókör | **Jóváhagyva:** A `2026-ST-02` téma elfogadva. A rendszer kizárólag passzív anomáliapontszámot és elemzői listát készít; támadásvégrehajtás, forgalomgenerálás és automatikus tűzfal-blokkolás szigorúan hatókörön kívüli (`BR-05`, `FR-18`, `UC-06`). | Témavezetői jóváhagyás · [`ADR-001`](decisions/ADR-001-topic-and-scope.md) | `00-project/01-project-outline.md`, `00-project/02-specification.md`, `03-presentation-1-revised.md`, `04-presentation-2.md` |
| **DEC-02** | 2026-11 | Primer adathalmaz és kiadás | **Jóváhagyva:** A **CIC-IDS2017** a primer benchmark. **Szakmailag ajánlott (nem külön előzetesen jóváhagyott):** az Engelen et al. (2021) / Liu et al. (2022) által feltárt hibák (>25% TCP appendix, RST/címkezaj) miatt a javított kiadás vizsgálata; minden kiadáson kötelező a verzió-, hash- és minőségjelentés. | Témavezetői jóváhagyás (CIC-IDS2017) · [`ADR-002`](decisions/ADR-002-primary-dataset-cicids2017.md) | `00-project/02-specification.md`, `04-presentation-2.md`, `docs/research-review.md` |
| **DEC-03** | 2026-11-29 | Kizárólagos SSL-paradigma és aktív modellpár | **Aktív (megerősítve 2023–2025-ös szakirodalmi összevetéssel):** Klasszikus felügyelet nélküli modellek (IF, OCSVM, LOF, PCA, k-means) tiltva (`BR-03`). Megtartott pár: **Modell A — Masked DAE** (maszkolt rekonstrukciós SSL) és **Modell B — NeuTraL AD** (tanulható transzformációs kontrasztív SSL, DCL, hőmérséklet $\tau$). **Nincs előre kihirdetett győztes.** Bővítés/tartalék: MCM (ICLR 2024), SCARF, SubTab (kizárólag SSL + ADR + témavezetői jóváhagyás). | Irányadó szakmai döntés · [`ADR-003`](decisions/ADR-003-exclusive-ssl-model-pair.md) | `00-project/02-specification.md`, `03-presentation-1-revised.md`, `04-presentation-2.md`, `docs/research-review.md`, `poc/ssl_smoke.py` |
| **DEC-04** | 2026-11-29 | Szivárgásmentes split, `val_normal` $\gamma$ küszöb és metrikák | Nap/idő-tudatos felosztás; `train_normal` és `val_normal` szigorúan 0 támadás (`FR-07`); `Flow ID`/IP/`Timestamp`/címke kizárva (`BR-02`); skálázó `fit` kizárólag `train_normal`-on (`FR-08`); döntési küszöb **$\gamma$** (elkülönítve a NeuTraL AD $\tau$ hőmérsékletétől) kizárólag `val_normal`-on ($\gamma = Q_{1-\alpha}(S(\text{val\_normal}))$, alapértelmezett $\alpha = 1\%$); külön riportált **Average Precision (AP)** (elsődleges) vs **trapezoid PR-AUC**, **AUROC**, **validációs cél-FPR vs megfigyelt teszt FPR**, **validációs küszöbnél mért TPR vs ROC-alapú TPR@FPR**, valamint **LOAFO** (`FR-15`). | Módszertani rigor · [`ADR-004`](decisions/ADR-004-validation-threshold-and-eval.md) | `00-project/02-specification.md`, `04-presentation-2.md`, `learning/mathematical-foundations.md`, `poc/ssl_smoke.py` |
| **DEC-05** | 2026-11-29 | Technológiai stack, Streamlit MVP UI és projektkövetés | Python 3.11+ és **PyTorch** mindkét SSL-modellhez; `pandas` + `pyarrow` (Parquet); `scikit-learn` kizárólag skálázásra és metrikákra; **Streamlit** 4-lépéses MVP UI (CLI+export csak vésztartalék); `pytest` + `ruff` + YAML config. **Javasolt (még nem hivatalosan megerősített Trello-helyettesítés, még nincs élő tábla):** GitHub Projects + Issues. | Architektúra · [`ADR-005`](decisions/ADR-005-technology-stack-and-ui.md) | `00-project/02-specification.md`, `00-project/05-project-2-roadmap.md`, `04-presentation-2.md` |
| **DEC-06** | 2026-11-29 | Történeti rekordok megőrzése és `00-application.md` elrendezés | Az eredeti `00-project/03-presentation-1.md` (`2026-10-21`) és `00-project/application/round-2/2026-ST-02.md` **érintetlen történeti rekordként megmarad**. **Javasolt elrendezés:** a kurzus elvárt elfogadás utáni elérési útjának megfelelően elkészült a `00-project/00-application.md` másolat a round-2 fájl megsemmisítése nélkül (oktatói/tulajdonosi véglegesítésig mindkettő elérhető). PowerMD `.md` prezentációk + mobilos jegyzettartalékok. | Történeti integritás és kurzusstruktúra | `00-project/00-application.md`, `00-project/application/round-2/2026-ST-02.md`, `00-project/03-presentation-1.md`, `03-presentation-1-revised.md`, `04-presentation-2.md` |
| **DEC-07** | 2026-11-29 | Tudományos őszinteség és 3 eredménykategória szétválasztása | Szigorú elhatárolás: (1) publikált kutatási eredmények, (2) szintetikus POC eredmények (`SYNTHETIC_SMOKE_ONLY_NOT_CICIDS2017`), (3) tervezett 2. féléves CIC-IDS2017 kísérletek (`BR-10`). | Tudományos integritás (`BR-10`) | `poc/README.md`, `poc/ssl_smoke.py`, `reports/final-audit.md` |

---

## 2. Felülírt (elavult) korai elemek nyilvántartása

| Korábbi elem | Hol szerepelt? | Státusz | Mire cseréltük? |
| --- | --- | --- | --- |
| Isolation Forest mint aktív baseline / tartalék (valamint OCSVM / PCA említése) | Korai `02-specification.md`, eredeti `03-presentation-1.md` | **Felülírva / tiltva** (`DEC-03`, `ADR-003`) | Kizárólagos SSL pár: **Masked DAE** + **NeuTraL AD** (SSL-only bővítés/tartalék: MCM / SCARF / SubTab) |
| „CIC-IDS2017 témavezetővel még validálandó” | Korai `02-specification.md` (BR-12, §11) | **Lezárva / jóváhagyva** (`DEC-02`, `ADR-002`) | CIC-IDS2017 jóváhagyott primer benchmark (Engelen et al. javított kiadás ajánlottként dokumentálva) |
| Trello mint feladatkövető | Korai kurzuskövetelmény, korai `02-specification.md` §9 | **Javasolt csere (megerősítésre vár)** (`DEC-05`, `ADR-005`) | **GitHub Projects** javasolt feladatszerkezet (`05-project-2-roadmap.md`); még nincs élő tábla, és nem állítjuk, hogy hivatalosan elfogadott Trello-helyettesítés |
| $\tau$ szimbólum kettős használata (hőmérséklet ÉS küszöb) | Korábbi vázlatok (`04-presentation-2.md`, `mathematical-foundations.md`) | **Javítva** (`DEC-04`, `ADR-004`) | Hőmérséklet: **$\tau$** · Döntési küszöb: **$\gamma$** |
| Average Precision `pr_auc` néven riportálva | Korábbi `poc/ssl_smoke.py` | **Javítva** (`DEC-04`, `ADR-004`) | Külön `average_precision` (AP) és `pr_auc_trapezoidal` mezők |
| Lokális munkaállomás-hivatkozások a publikus specifikációban | Korai `02-specification.md` §9 | **Eltávolítva** | Tiszta, publikus repóhigiénia (`reports/repository-audit.md`) |

---

## 3. Részletes ADR-fájlok és kapcsolódó dokumentumok

- [`docs/decisions/ADR-001-topic-and-scope.md`](decisions/ADR-001-topic-and-scope.md)
- [`docs/decisions/ADR-002-primary-dataset-cicids2017.md`](decisions/ADR-002-primary-dataset-cicids2017.md)
- [`docs/decisions/ADR-003-exclusive-ssl-model-pair.md`](decisions/ADR-003-exclusive-ssl-model-pair.md)
- [`docs/decisions/ADR-004-validation-threshold-and-eval.md`](decisions/ADR-004-validation-threshold-and-eval.md)
- [`docs/decisions/ADR-005-technology-stack-and-ui.md`](decisions/ADR-005-technology-stack-and-ui.md)
- [`docs/discussant-2-checklist.md`](discussant-2-checklist.md)

---

## 4. Prezentációs keretezés — pontosító megjegyzés (2026-12-08)

A Presentation 2 élő előadásában a **CIC-IDS2017** a hallgató **saját technikai döntéseként** jelenik meg (primer benchmark választás). A diák, a telefonos jegyzetek és az elmondandó szöveg **nem** állítják, hogy a témavezető külön jóváhagyta a CIC-IDS2017-et.

Ez a prezentációs keretezés **nem írja felül** a fenti történeti `DEC-02` / `ADR-002` rekordokat; azok változatlan történeti dokumentumok maradnak. Az adathalmaz és a módszertan változatlanul CIC-IDS2017 + kizárólagos SSL (Masked DAE + NeuTraL AD).
