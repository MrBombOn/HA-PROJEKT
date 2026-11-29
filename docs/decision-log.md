# Döntési napló — Decision Log (`2026-ST-02`, AC-24)

**Projekt:** `2026-ST-02` — *Hálózati anomáliák felismerése önfelügyelt gépi tanulással*  
**Hallgató:** Horváth Ádám (DJLZI4) · **Témavezető (projektbrief szerint):** Tamás STORCZ  
**Utolsó frissítés:** 2026-11-29

Ez az önálló döntési napló rögzíti a projekt összes mérvadó szakmai, témavezetői és architektúrai döntését, a felülírt korai megoldásokat és a kapcsolódó ADR-fájlokat (`docs/decisions/`).

---

## 1. Aktív, jóváhagyott döntések

| Döntés ID | Dátum | Döntés tárgya | Jóváhagyott álláspont | Forrás / ADR | Érintett artefaktok |
| --- | --- | --- | --- | --- | --- |
| **DEC-01** | 2026-10 / 2026-11 | Téma és passzív hatókör | A `2026-ST-02` téma **jóváhagyva**. A rendszer kizárólag passzív anomáliapontszámot és elemzői listát készít; támadásvégrehajtás, forgalomgenerálás és automatikus tűzfal-blokkolás szigorúan hatókörön kívüli (`BR-05`, `FR-18`, `UC-06`). | Témavezetői jóváhagyás · [`ADR-001`](decisions/ADR-001-topic-and-scope.md) | `00-project/01-project-outline.md`, `00-project/02-specification.md`, `03-presentation-1-revised.md`, `04-presentation-2.md` |
| **DEC-02** | 2026-11 | Primer adathalmaz | A **CIC-IDS2017** **jóváhagyva** primer benchmarkként. Az Engelen et al. (2021) és Liu et al. (2022) által feltárt CICFlowMeter hibák (TCP FIN appendix >25%, RST/irány/címkezaj) miatt a javított kiadás preferált, és minden kiadáson kötelező a verzió- és minőségjelentés. | Témavezetői jóváhagyás · [`ADR-002`](decisions/ADR-002-primary-dataset-cicids2017.md) | `00-project/02-specification.md`, `04-presentation-2.md`, `docs/research-review.md` |
| **DEC-03** | 2026-11-29 | Kizárólagos SSL-paradigma és aktív modellpár | **Klasszikus felügyelet nélküli modellek (Isolation Forest, One-Class SVM, LOF, PCA) tiltva** aktív detektorként és néma tartalékként is (`BR-03`). Aktív összehasonlítási pár: **Modell A — Masked Denoising Autoencoder** (prediktív/rekonstrukciós SSL) és **Modell B — NeuTraL AD** (tanulható transzformációs kontrasztív SSL, DCL). **Nincs előre kihirdetett győztes.** Tartalékcsere esetén is kizárólag SSL (SCARF / SubTab) + ADR + témavezetői jóváhagyás. | Irányadó szakmai döntés · [`ADR-003`](decisions/ADR-003-exclusive-ssl-model-pair.md) | `00-project/02-specification.md`, `03-presentation-1-revised.md`, `04-presentation-2.md`, `poc/ssl_smoke.py` |
| **DEC-04** | 2026-11-29 | Szivárgásmentes split, `val_normal` küszöb és metrikák | Nap/idő-tudatos felosztás; `train_normal` szigorúan 0 támadás (`FR-07`); `Flow ID`/IP/`Timestamp` kizárva (`BR-02`); skálázó/imputáló `fit` kizárólag `train_normal`-on (`FR-08`); riasztási küszöb $\tau$ kizárólag `val_normal` FPR-célból (alapértelmezett 1% FPR, nulla `test`-hangolás); elsődleges metrikák: **PR-AUC**, **AUROC**, **TPR @ rögzített FPR** ($0{,}5\%, 1\%, 5\%$) + **LOAFO** (`FR-15`). | Módszertani rigor · [`ADR-004`](decisions/ADR-004-validation-threshold-and-eval.md) | `00-project/02-specification.md`, `04-presentation-2.md`, `poc/tests/test_ssl_smoke.py` |
| **DEC-05** | 2026-11-29 | Technológiai stack, Streamlit MVP UI és projektkövetés | Python 3.11+ és **PyTorch** mindkét SSL-modellhez; `pandas` + `pyarrow` (Parquet); `scikit-learn` kizárólag skálázásra és metrikákra; **Streamlit** 4-lépéses MVP UI (CLI+export csak vésztartalék); `pytest` + `ruff` + YAML config; feladatkövetés: **GitHub Projects**. | Architektúra · [`ADR-005`](decisions/ADR-005-technology-stack-and-ui.md) | `00-project/02-specification.md`, `00-project/05-project-2-roadmap.md`, `04-presentation-2.md` |
| **DEC-06** | 2026-11-29 | Történeti P1 megőrzése és PowerMD szabvány | A 2026-10-21-én bemutatott `00-project/03-presentation-1.md` és a 2. körös jelentkezés (`00-project/application/round-2/2026-ST-02.md`) **érintetlen történeti rekordként megmarad**. Az SSL-tiszta verzió a `00-project/03-presentation-1-revised.md`, a 2026-12-02-i technikai javaslat pedig a `00-project/04-presentation-2.md`, mindkettő PowerMD-kompatibilis `@note` súgókkal és önálló mobilos tartalékjegyzettel (`learning/presentation-*-notes.md`). | Történeti integritás és prezentációs követelmény | `00-project/03-presentation-1.md`, `03-presentation-1-revised.md`, `04-presentation-2.md`, `learning/presentation-1-notes.md`, `learning/presentation-2-notes.md` |
| **DEC-07** | 2026-11-29 | Tudományos őszinteség és POC elhatárolás | Mért CIC-IDS2017 eredmények csak a 2. féléves futtatások után közölhetők (`BR-10`). A `poc/ssl_smoke.py` kizárólag szintetikus füstteszt a szoftveres és szivárgásellenes szerződések ellenőrzésére. | Tudományos integritás (`BR-10`) | `poc/README.md`, `poc/ssl_smoke.py`, `reports/final-audit.md` |

---

## 2. Felülírt (elavult) korai elemek nyilvántartása

| Korábbi elem | Hol szerepelt? | Státusz | Mire cseréltük? |
| --- | --- | --- | --- |
| Isolation Forest mint aktív baseline / tartalék (valamint OCSVM / PCA említése) | Korai `02-specification.md`, eredeti `03-presentation-1.md` | **Felülírva / tiltva** (`DEC-03`, `ADR-003`) | Kizárólagos SSL pár: **Masked DAE** + **NeuTraL AD** (SSL-only tartalék: SCARF / SubTab) |
| „CIC-IDS2017 témavezetővel még validálandó” | Korai `02-specification.md` (BR-12, §11) | **Lezárva / jóváhagyva** (`DEC-02`, `ADR-002`) | CIC-IDS2017 jóváhagyott primer benchmark (Engelen et al. hibakezeléssel) |
| Trello mint feladatkövető | Korai 2. körös jelentkezés, korai `02-specification.md` §9 | **Felülírva** (`DEC-05`, `ADR-005`) | **GitHub Projects** + Issues |
| Lokális munkaállomás-hivatkozások a publikus specifikációban | Korai `02-specification.md` §9 | **Eltávolítva** | Tiszta, publikus repóhigiénia (`reports/repository-audit.md`) |

---

## 3. Részletes ADR-fájlok

- [`docs/decisions/ADR-001-topic-and-scope.md`](decisions/ADR-001-topic-and-scope.md)
- [`docs/decisions/ADR-002-primary-dataset-cicids2017.md`](decisions/ADR-002-primary-dataset-cicids2017.md)
- [`docs/decisions/ADR-003-exclusive-ssl-model-pair.md`](decisions/ADR-003-exclusive-ssl-model-pair.md)
- [`docs/decisions/ADR-004-validation-threshold-and-eval.md`](decisions/ADR-004-validation-threshold-and-eval.md)
- [`docs/decisions/ADR-005-technology-stack-and-ui.md`](decisions/ADR-005-technology-stack-and-ui.md)
