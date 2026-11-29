# HA-PROJEKT — 2026-ST-02

**Horváth Ádám (DJLZI4)** · Projekt tantárgy (1–2. félév)  
**Téma:** **2026-ST-02** — *Hálózati anomáliák felismerése önfelügyelt gépi tanulással*  
**Témavezető (projektbrief szerint):** Tamás STORCZ  
**Állapot:** Téma jóváhagyva · CIC-IDS2017 jóváhagyva · Kizárólagos önfelügyelt (SSL) architektúra · P1 leadva (`2026-10-21`, megőrizve) · P2 védésre kész (`2026-12-02` reggelre)

---

## Központi navigáció

### 1. Projektmag és prezentációk (`00-project/`)

| Dokumentum | Szerep | Állapot |
| --- | --- | --- |
| [`00-project/application/round-2/2026-ST-02.md`](00-project/application/round-2/2026-ST-02.md) | Eredeti 2. körös témajelentkezés | Történeti rekord (érintetlen) |
| [`00-project/01-project-outline.md`](00-project/01-project-outline.md) | Projektvázlat, hatókör, mérföldkövek | Aktuális |
| [`00-project/02-specification.md`](00-project/02-specification.md) | Funkcionális és technikai specifikáció (`FR-01..20`, `BR-01..12`, `NFR-01..07`) | Aktuális (SSL újratervezés) |
| [`00-project/03-presentation-1.md`](00-project/03-presentation-1.md) | 1. prezentáció (`2026-10-21`-én bemutatva) | Történeti rekord (érintetlen) |
| [`00-project/03-presentation-1-revised.md`](00-project/03-presentation-1-revised.md) | 1. prezentáció átdolgozott, SSL-tiszta változata (8 dia) | PowerMD-kompatibilis (`@note`) |
| [`00-project/04-presentation-2.md`](00-project/04-presentation-2.md) | 2. prezentáció — *Kezdeti technikai javaslat* (13 dia, `2026-12-02`) | PowerMD-kompatibilis, védésre kész |
| [`00-project/05-project-2-roadmap.md`](00-project/05-project-2-roadmap.md) | 2. félévi (Projekt 2) M1–M6 megvalósítási ütemterv | Aktuális |

### 2. Architektúra, döntések és szakirodalom (`docs/`)

| Dokumentum | Tartalom |
| --- | --- |
| [`docs/audit-and-ssl-redesign.md`](docs/audit-and-ssl-redesign.md) | Repóaudit, SSL modellválasztási érvelés és értékelési protokoll |
| [`docs/decision-log.md`](docs/decision-log.md) | Önálló döntési napló (`DEC-01`–`DEC-07` és felülírt korai döntések) |
| [`docs/requirements-traceability.md`](docs/requirements-traceability.md) | Követelmény-nyomonkövetési mátrix (döntések → követelmények → architektúra → tesztek → diák) |
| [`docs/research-review.md`](docs/research-review.md) | Szakirodalmi áttekintés (táblázatos SSL, NIDS, CIC-IDS2017 hibák) |
| [`docs/references.md`](docs/references.md) | 15 ellenőrzött forrás részletes adatlapja (**Peer-reviewed** vs **Preprint** bontással) |
| [`docs/decisions/ADR-001-topic-and-scope.md`](docs/decisions/ADR-001-topic-and-scope.md) | ADR-001: Jóváhagyott téma és passzív hatókör |
| [`docs/decisions/ADR-002-primary-dataset-cicids2017.md`](docs/decisions/ADR-002-primary-dataset-cicids2017.md) | ADR-002: Jóváhagyott CIC-IDS2017 benchmark és hibakezelés |
| [`docs/decisions/ADR-003-exclusive-ssl-model-pair.md`](docs/decisions/ADR-003-exclusive-ssl-model-pair.md) | ADR-003: Kizárólagos SSL modellpár (Masked DAE + NeuTraL AD) |
| [`docs/decisions/ADR-004-validation-threshold-and-eval.md`](docs/decisions/ADR-004-validation-threshold-and-eval.md) | ADR-004: `val_normal` FPR küszöb és kiegyensúlyozatlan metrikák + LOAFO |
| [`docs/decisions/ADR-005-technology-stack-and-ui.md`](docs/decisions/ADR-005-technology-stack-and-ui.md) | ADR-005: PyTorch, Parquet, Streamlit MVP UI és GitHub Projects |

### 3. Hallgatói felkészítő csomag (`learning/`)

| Dokumentum | Tartalom |
| --- | --- |
| [`learning/README.md`](learning/README.md) | Teljes tananyag-navigáció és védési alapszabályok |
| [`learning/study-plan.md`](learning/study-plan.md) | 3 blokkos felkészülési ütemterv `2026-12-02` reggelig |
| [`learning/01-ssl-alapok-es-modellek.md`](learning/01-ssl-alapok-es-modellek.md) | SSL alapok, Masked DAE és NeuTraL AD (DCL) közérthetően |
| [`learning/mathematical-foundations.md`](learning/mathematical-foundations.md) | Matematikai alapok **4 numerikus mintapéldával** |
| [`learning/02-adat-es-ertekelesi-protokoll.md`](learning/02-adat-es-ertekelesi-protokoll.md) | CIC-IDS2017 hibák, szivárgásvédelem, `val_normal` küszöb, LOAFO |
| [`learning/03-technologiai-stack-es-architektura.md`](learning/03-technologiai-stack-es-architektura.md) | PyTorch, Parquet, korlátozott `scikit-learn`, Streamlit MVP, GitHub Projects |
| [`learning/04-fogalomtar.md`](learning/04-fogalomtar.md) | Magyar–angol fogalomtár (25+ kulcsfogalom) |
| [`learning/common-mistakes.md`](learning/common-mistakes.md) | 15 gyakori védési és módszertani hiba + helyes válasz |
| [`learning/05-kerdesbank-es-vedesi-trening.md`](learning/05-kerdesbank-es-vedesi-trening.md) | **45 védési kérdés és mintaválasz** + 10 perces főpróba-időzítés |
| [`learning/slide-by-slide-speaking-guide.md`](learning/slide-by-slide-speaking-guide.md) | Diáról diára beszédterv (P2: 13 dia, P1-revised: 8 dia) |
| [`learning/quick-revision.md`](learning/quick-revision.md) | 5–10 perces gyorsismétlő puskázó közvetlenül indulás előttre |
| [`learning/powermd-access-guide.md`](learning/powermd-access-guide.md) | PowerMD megnyitási, telefonos `@note` és offline tartalék útmutató |
| [`learning/presentation-1-notes.md`](learning/presentation-1-notes.md) | Önálló mobilos előadói jegyzet a P1-revised 8 diájához |
| [`learning/presentation-2-notes.md`](learning/presentation-2-notes.md) | Önálló mobilos előadói jegyzet a P2 13 diájához |

### 4. Audit- és átadási jelentések (`reports/`) és szintetikus füstteszt (`poc/`)

| Dokumentum | Tartalom |
| --- | --- |
| [`reports/repository-audit.md`](reports/repository-audit.md) | Kiinduló `main` repóaudit és javítási napló |
| [`reports/presentation-validation.md`](reports/presentation-validation.md) | PowerMD szerkezeti és 6-mezős `@note` validációs jelentés |
| [`reports/project-handoff.md`](reports/project-handoff.md) | Szanitizált átadási jegyzék a helyi projekt-kontextus frissítéséhez |
| [`reports/final-audit.md`](reports/final-audit.md) | Végső `AC-01`–`AC-30` elfogadási audit tábla (`PASS` / `FAIL` / `BLOCKED`) |
| [`poc/README.md`](poc/README.md) | Minimális szintetikus SSL füstteszt POC (`poc/ssl_smoke.py`, `poc/tests/test_ssl_smoke.py`) — *nem CIC benchmark* |

---

## Fő módszertani döntések (összefoglaló)

1. **Kizárólagos önfelügyelt tanulás (SSL):** A rendszer nem használ klasszikus felügyelet nélküli módszereket (Isolation Forest, One-Class SVM, LOF, PCA) aktív detektorként vagy tartalékként. Két eltérő SSL-paradigma kerül összehasonlításra azonos PyTorch protokollon:
   - **Masked Denoising Autoencoder (Masked DAE)** — prediktív / rekonstrukciós SSL
   - **NeuTraL AD** (Qiu et al., ICML 2021) — tanulható transzformációs kontrasztív SSL (DCL)
   - **Nincs előre kihirdetett győztes:** A rangsort kizárólag a 2. féléves CIC-IDS2017 mérések döntik el.
2. **Adathalmaz:** A **CIC-IDS2017** jóváhagyott primer benchmark (Engelen et al., 2021/2022 javított kiadás preferált, szigorúan szivárgásmentes `train_normal` / `val_normal` / `test` + LOAFO protokollal).
3. **Passzív hatókör:** Anomáliapontszám és elemzői lista; nincs aktív támadás, forgalomgenerálás vagy automatikus tűzfal-beavatkozás.

---

## Prezentációk megnyitása PowerMD-ben

Részletes útmutató és nyers linkek: [`learning/powermd-access-guide.md`](learning/powermd-access-guide.md).

1. Nyisd meg a [PowerMD](https://powermd.atom-forge.eu/) felületet → **Open from a link** (vagy töltsd be helyben a `.md` fájlt).
2. Add meg a kiválasztott prezentáció nyers GitHub URL-jét (`00-project/04-presentation-2.md` vagy `00-project/03-presentation-1-revised.md`).
3. A `<!-- @note -->` blokkok kizárólag a telefonos előadói nézetben látszanak; offline mobilos tartalék: [`learning/presentation-2-notes.md`](learning/presentation-2-notes.md).

---

## Helyi fejlesztői környezet és füstteszt

```bash
git clone https://github.com/MrBombOn/HA-PROJEKT.git
cd HA-PROJEKT
pip install -r poc/requirements.txt
python3 -m poc.ssl_smoke
pytest poc/tests -v
ruff check poc
```

A `projekt_kovetelmenyek/`, a nyers/feldolgozott adathalmazok (`data/raw/`, `datasets/`) és a tanított súlyfájlok (`.pt`) `.gitignore` alá esnek, nem részei a publikus repónak.
