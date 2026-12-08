# HA-PROJEKT — 2026-ST-02

**Hallgató:** Horváth Ádám (`DJLZI4`) · Projekt tantárgy (1–2. félév)  
**Téma:** **2026-ST-02** — *Hálózati anomáliák felismerése önfelügyelt gépi tanulással*  
**Témavezető (projektbrief szerint):** Tamás STORCZ  
**Státusz:** Téma jóváhagyva · Kizárólagos önfelügyelt (SSL) architektúra · P1 leadva (`2026-10-21`) · P2 technikai javaslat publikálva (`main`) · CIC-IDS2017 primer benchmark (prezentációban saját technikai választásként)

---

## Hivatalos akadémiai dokumentumok (Oktatói áttekintés)

Az alábbi táblázat kizárólag a tantárgyi értékeléshez és szakmai bírálathoz tartozó hivatalos projekt-, tervezési, prezentációs és szakirodalmi dokumentumokat tartalmazza.

| Dokumentum | Szerep | Állapot |
| --- | --- | --- |
| [`00-project/00-application.md`](00-project/00-application.md) | Elfogadott témajelentkezés a kurzus által elvárt hivatalos néven *(történeti 2. körös beadás érintetlenül megőrizve: [`00-project/application/round-2/2026-ST-02.md`](00-project/application/round-2/2026-ST-02.md))* | Aktuális (javasolt elhelyezés dokumentálva) |
| [`00-project/01-project-outline.md`](00-project/01-project-outline.md) | Projektvázlat (*Project Outline*): cél, hatókör, mérföldkövek | Aktuális |
| [`00-project/02-specification.md`](00-project/02-specification.md) | Aktuális funkcionális és kezdeti technikai specifikáció (`FR-01..20`, `BR-01..12`, `NFR-01..07`, `UC-01..06`) | Aktuális (SSL-újratervezés) |
| [`00-project/03-presentation-1.md`](00-project/03-presentation-1.md) | 1. funkcionális prezentáció (`2026-10-21`-én bemutatva) | Történeti rekord (érintetlen) |
| [`00-project/03-presentation-1-revised.md`](00-project/03-presentation-1-revised.md) | 1. funkcionális prezentáció átdolgozott, SSL-tiszta változata (8 dia) | PowerMD élő render validálva (`0` hiba, `0` figyelmeztetés, 4 felbontás) |
| [`00-project/04-presentation-2.md`](00-project/04-presentation-2.md) | **2. technikai prezentáció — *Kezdeti technikai javaslat*** (**pontosan 16 vizuális dia**, teljes dia SVG: [`00-project/assets/presentation-2/full/`](00-project/assets/presentation-2/full/)) | master visual fix: teljes dia SVG + `@contain`; PowerMD `0` issue/`0` warning három viewporton; előnézet + before/after: [`reports/presentation-2-preview/`](reports/presentation-2-preview/) |
| [`docs/decisions/ADR-001-topic-and-scope.md`](docs/decisions/ADR-001-topic-and-scope.md) – [`ADR-005`](docs/decisions/ADR-005-technology-stack-and-ui.md) | Technikai architektúra- és módszertani döntési rekordok (`ADR-001`..`ADR-005`) | Aktuális |
| [`docs/decision-log.md`](docs/decision-log.md) | Önálló döntési napló (`DEC-01`–`DEC-07` és felülírt korai döntések) | Aktuális |
| [`docs/research-review.md`](docs/research-review.md) | 9-kritériumos szakirodalmi és SSL-modellválasztási áttekintés | Aktuális |
| [`docs/references.md`](docs/references.md) | **22 ellenőrzött tudományos forrás** (`20` peer-reviewed + `2` egyértelműen jelölt preprint) | Aktuális |
| [`docs/requirements-traceability.md`](docs/requirements-traceability.md) | Követelmény-nyomonkövetési mátrix (döntések → követelmények → architektúra → tesztek → diák) | Aktuális |
| [`00-project/05-project-2-roadmap.md`](00-project/05-project-2-roadmap.md) | 2. féléves megvalósítási ütemterv (`M1`–`M6`, `WP-01`–`WP-16`, GitHub Projects feladatstruktúra és kézi import-sablon) | Aktuális |
| [`docs/discussant-2-checklist.md`](docs/discussant-2-checklist.md) | Technikai opponensi (*Discussant 2*) ellenőrzőlista *(hiányzó peer/dátum/rubrika őszintén `UNKNOWN`-ként jelölve)* | Aktuális (manuális) |
| **Projektmenedzsment tábla** | **Élő tábla jelenleg még nincs létrehozva** (`00-project/05-project-2-roadmap.md` §5–§6 tartalmazza a teljes kész feladatlistát és létrehozási útmutatót; a Trello → GitHub Projects váltás javasolt, oktatói jóváhagyásra vár) | Tulajdonosi / oktatói visszaigazolásra vár |

### Architektúra-döntési rekordok (közvetlen linkek)

- [`docs/decisions/ADR-001-topic-and-scope.md`](docs/decisions/ADR-001-topic-and-scope.md) — Jóváhagyott téma és passzív hatókör
- [`docs/decisions/ADR-002-primary-dataset-cicids2017.md`](docs/decisions/ADR-002-primary-dataset-cicids2017.md) — Jóváhagyott CIC-IDS2017 benchmark (Engelen et al., 2021/2022 javított kiadás javasolt, külön jóváhagyás nem igazolt)
- [`docs/decisions/ADR-003-exclusive-ssl-model-pair.md`](docs/decisions/ADR-003-exclusive-ssl-model-pair.md) — Kizárólagos SSL modellpár (**Masked DAE** + **NeuTraL AD**; **MCM** ICLR 2024 2. féléves opcionális bővítményként)
- [`docs/decisions/ADR-004-validation-threshold-and-eval.md`](docs/decisions/ADR-004-validation-threshold-and-eval.md) — Szivárgásmentes `val_normal` küszöb ($\gamma$), Average Precision (AP) vs trapéz PR-AUC, AUROC, $\text{TPR}(\gamma)$ vs ROC-alapú TPR@FPR, LOAFO
- [`docs/decisions/ADR-005-technology-stack-and-ui.md`](docs/decisions/ADR-005-technology-stack-and-ui.md) — Egységes PyTorch stack, Parquet, 4-nézetes Streamlit MVP UI és javasolt GitHub Projects

### Fő módszertani alapelvek

1. **Kizárólagos önfelügyelt tanulás (SSL):** Klasszikus felügyelet nélküli modellek (Isolation Forest, One-Class SVM, LOF, PCA) sem aktív detektorként, sem tartalékként nem részei a rendszernek (`BR-03`, `ADR-003`). Két eltérő SSL-paradigma kerül összehasonlításra azonos PyTorch protokollon:
   - **Modell A — Masked Denoising Autoencoder (Masked DAE):** prediktív / maszkolt rekonstrukciós SSL ($\tilde{x} = (1-m)\odot x + \epsilon$, determinisztikus tiszta inferencia $S_{\text{DAE}}(x)$, top-$k$ oszlop-reziduum `FR-19`).
   - **Modell B — NeuTraL AD** (Qiu et al., ICML 2021): $K$ tanult neurális transzformáció + Determinisztikus Kontrasztív Veszteség (`DCL`), $\tau > 0$ hőmérséklet-paraméterrel, negatív minibatch nélküli determinisztikus anomáliapontszámmal.
   - **Tudományos semlegesség:** Nincs előre kihirdetett győztes; a rangsort kizárólag a 2. féléves, reprodukálható CIC-IDS2017 mérések döntik el.
2. **Adathalmaz és szivárgásmentesség:** A **CIC-IDS2017** jóváhagyott primer benchmark (az Engelen et al., 2021/2022 javított kiadás szakmailag javasolt a CICFlowMeter hibák miatt). A skálázó `fit` kizárólag `train_normal`-on fut, a döntési küszöb $\gamma = Q_{1-\alpha}(S(\mathcal{D}_{\text{val\_normal}}))$ kizárólag `val_normal`-on kalibrálódik, a `test` halmaz nem vesz részt sem tanításban, sem modellválasztásban, sem küszöbállításban.
3. **Passzív hatókör és evidenciák elválasztása:** Anomáliapontszám és elemzői riasztási lista; nincs aktív támadás, forgalomgenerálás vagy automatikus tűzfal-beavatkozás. A dokumentáció élesen elválasztja (1) a publikált szakirodalmi eredményeket, (2) a minimális szintetikus POC füsttesztet és (3) a 2. félévre tervezett CIC-IDS2017 kísérleteket.

---

## Prezentációk megnyitása PowerMD-ben

Részletes, ellenőrzött eljárás, nyers linkek és offline tartalék: [`learning/powermd-access-guide.md`](learning/powermd-access-guide.md).

1. Nyisd meg a [PowerMD](https://powermd.atom-forge.eu/) alkalmazást (átirányítás: `https://powermd.atomforge.eu/render`).
2. Válaszd az **Open from a link** opciót egy nyilvános GitHub `raw` URL-hez (`00-project/04-presentation-2.md` vagy `00-project/03-presentation-1-revised.md`), vagy privát repó / offline esetben a **Choose file** gombot a helyi `.md` fájl betöltéséhez.
3. Telefonos előadói jegyzetekhez (`<!-- @note -->`): a lebegő alsó sávban a **telefon ikon** → **Start remote** → QR-kód / **Copy link** → a telefonon megjelenő 3 szavas azonosító jóváhagyása (**Approve**, *Awaiting approval*). *(Offline tartalék: [`learning/presentation-2-notes.md`](learning/presentation-2-notes.md).)*

---

## Kiegészítő anyagok (Nem hivatalos oktatói beadandók)

Az alábbi mappák a hallgatói védési felkészülést, a belső minőségbiztosítási auditokat és egy minimális szintetikus kódellenőrző füsttesztet tartalmaznak — szándékosan elkülönítve a fenti hivatalos dokumentumoktól.

### 1. Hallgatói felkészítő csomag (`learning/`)

| Dokumentum | Tartalom |
| --- | --- |
| [`learning/README.md`](learning/README.md) | Teljes tananyag-navigáció és védési alapszabályok |
| [`learning/presentation-2-training.md`](learning/presentation-2-training.md) | **16-fejezetes nulláról tanító P2 kézikönyv** (minden diához 7 szint) |
| [`learning/complete-presentation-2-script.md`](learning/complete-presentation-2-script.md) | Teljes elmondandó szöveg + vészhelyzeti rövid változat |
| [`learning/study-plan.md`](learning/study-plan.md) | 2 napos felkészülési terv (saját előadásnaphoz igazítva) |
| [`learning/01-ssl-alapok-es-modellek.md`](learning/01-ssl-alapok-es-modellek.md) | Masked DAE és NeuTraL AD közérthető + szakmai magyarázata (10 megértési pont modellenként) |
| [`learning/mathematical-foundations.md`](learning/mathematical-foundations.md) | Kanonikus jelöléstár ($\gamma$ vs $\tau$) és 6 Python-ellenőrzött numerikus mintapélda (köztük AP vs trapéz PR-AUC) |
| [`learning/02-adat-es-ertekelesi-protokoll.md`](learning/02-adat-es-ertekelesi-protokoll.md) | CIC-IDS2017 hibák, szivárgásvédelem, $\gamma$ küszöb, célérték vs mért FPR, LOAFO |
| [`learning/03-technologiai-stack-es-architektura.md`](learning/03-technologiai-stack-es-architektura.md) | PyTorch, Parquet, korlátozott `scikit-learn`, Streamlit MVP, GitHub Projects vs Trello |
| [`learning/04-fogalomtar.md`](learning/04-fogalomtar.md) | Magyar–angol fogalomtár (kanonikus jelölésekkel) |
| [`learning/common-mistakes.md`](learning/common-mistakes.md) | 15 gyakori védési és módszertani hiba + helyes megfogalmazás |
| [`learning/05-kerdesbank-es-vedesi-trening.md`](learning/05-kerdesbank-es-vedesi-trening.md) | **45 védési kérdés és mintaválasz** + 10 perces főpróba-időzítés |
| [`learning/slide-by-slide-speaking-guide.md`](learning/slide-by-slide-speaking-guide.md) | Diáról diára beszédterv mind a **16 P2 diára** és **8 P1-revised diára** (5 szempont/dia) |
| [`learning/quick-revision.md`](learning/quick-revision.md) | 5–10 perces rövid puskázó közvetlenül a védés elé |
| [`learning/powermd-access-guide.md`](learning/powermd-access-guide.md) | Ellenőrzött PowerMD megnyitási, telefonos remote és offline tartalék útmutató |
| [`learning/presentation-1-notes.md`](learning/presentation-1-notes.md) | Mobilos tartalékjegyzet a P1-revised 8 diájához (1:1 szinkronban) |
| [`learning/presentation-2-notes.md`](learning/presentation-2-notes.md) | Mobilos tartalékjegyzet a P2 **16 diájához** (1:1 szinkronban) |

### 2. Belső audit- és átadási jelentések (`reports/` és `docs/audit-and-ssl-redesign.md`)

| Dokumentum | Tartalom |
| --- | --- |
| [`docs/audit-and-ssl-redesign.md`](docs/audit-and-ssl-redesign.md) | Részletes belső audit és SSL-újratervezési dokumentáció |
| [`reports/repository-audit.md`](reports/repository-audit.md) | Kiinduló `main` repóaudit és FIX-01..FIX-14 javítási napló |
| [`reports/presentation-validation.md`](reports/presentation-validation.md) | PowerMD szintaktikai + élő headless Chrome render validáció és `@note` ellenőrzés |
| [`reports/project-handoff.md`](reports/project-handoff.md) | Szanitizált átadási jegyzék a helyi nem-verziókezelt jegyzetek frissítéséhez |
| [`reports/final-audit.md`](reports/final-audit.md) | Őszinte `AC-01`–`AC-35` audit (`PASS` / `FAIL` / `BLOCKED` / `NOT TESTED`) a vizuális P2 körre |
| [`reports/presentation-2-preview/`](reports/presentation-2-preview/) | 16 dia PNG előnézet + 4×4 contact sheet (PowerMD render) |

### 3. Minimális szintetikus SSL füstteszt (`poc/`) — *kísérleti kód, nem CIC-IDS2017 benchmark*

- [`poc/README.md`](poc/README.md) — szerződés- és szivárgásellenőrző füstteszt (`poc/ssl_smoke.py`, `poc/tests/test_ssl_smoke.py`). A 2. féléves alkalmazás és a valós CIC-IDS2017 mérések még nem készültek el.

```bash
git clone https://github.com/MrBombOn/HA-PROJEKT.git
cd HA-PROJEKT
pip install -r poc/requirements.txt
python3 -m poc.ssl_smoke
pytest poc/tests -v
ruff check poc
```

A `projekt_kovetelmenyek/`, a nyers/feldolgozott adathalmazok (`data/raw/`, `datasets/`) és a tanított súlyfájlok (`.pt`) `.gitignore` alá esnek, nem részei a publikus repónak.
