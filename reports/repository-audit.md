# Repozitórium-audit jelentés (`reports/repository-audit.md`)

**Repozitórium:** `https://github.com/MrBombOn/HA-PROJEKT`  
**Auditált alapállapot:** `main` @ `be049de`  
**Célág:** `cursor/ha-projekt-presentation-2-master`  
**Dátum:** 2026-11-29

---

## 1. Kiinduló állapot (`main` @ `be049de`)

A kiinduló `main` ág 5 verziókezelt fájlt tartalmazott:
1. `.gitignore` — helyesen kizárta a lokális kurzusanyagokat, nyers adathalmazokat és modellbinárisokat.
2. `README.md` — kezdeti áttekintés, törött hivatkozással a nem létező `00-project/01-project-outline.md` fájlra.
3. `00-project/application/round-2/2026-ST-02.md` — 2. körös témajelentkezés (történeti rekord).
4. `00-project/02-specification.md` — korábbi specifikáció (még Isolation Forest baseline-nal, nem lezárt CIC-IDS2017 státusszal, lokális munkaállomás- és Trello-utalásokkal).
5. `00-project/03-presentation-1.md` — a 2026-10-21-én megtartott 1. prezentáció (történeti rekord).

---

## 2. Feltárt eltérések és javítási intézkedések

| Audit ID | Súlyosság | Feltárt hiba / hiány | Javítás a `cursor/ha-projekt-presentation-2-master` ágon | Státusz |
| --- | --- | --- | --- | --- |
| **AUD-01** | Kritikus | Isolation Forest és klasszikus felügyelet nélküli modellek (OCSVM, PCA) aktív baseline-ként / tartalékként a specifikációban | Teljes kivezetés (`BR-03`, `ADR-003`); kizárólagos SSL modellpár (**Masked DAE** + **NeuTraL AD**), SSL-only tartalékokkal (SCARF / SubTab) | **Javítva** |
| **AUD-02** | Magas | CIC-IDS2017 státusza „témavezetővel még validálandó” volt, és hiányzott a CICFlowMeter hibák (Engelen et al., 2021 / Liu et al., 2022) kezelése | Jóváhagyott primer benchmarkként rögzítve (`ADR-002`, `BR-12`), dokumentált hibakezeléssel és minőségjelentéssel | **Javítva** |
| **AUD-03** | Magas | Hiányzott a `00-project/01-project-outline.md` (törött link), a `00-project/05-project-2-roadmap.md`, valamint a formális döntési napló (`docs/decision-log.md`, `ADR-001`–`ADR-005`) | Mindegyik létrehozva, minden belső relatív link ellenőrizve | **Javítva** |
| **AUD-04** | Magas | Hiányzott a 2026-12-02-i 2. prezentáció (`04-presentation-2.md`) és az SSL-tiszta átdolgozott 1. prezentáció (`03-presentation-1-revised.md`) | Mindkettő elkészült PowerMD formátumban, 6-mezős `@note` súgókkal és mobilos tartalékokkal (`learning/presentation-*-notes.md`) | **Javítva** |
| **AUD-05** | Közepes | Lokális munkaállomás-nyomok és elavult Trello-hivatkozások a `02-specification.md` §9 szekciójában | Eltávolítva; egységes **GitHub Projects** feladatkövetés (`ADR-005`); 0 találat a higiéniás szkennelésen | **Javítva** |
| **AUD-06** | Közepes | Hiányzott a magyar hallgatói felkészítő csomag, a matematikai mintapéldák, a 40+ kérdéses védési bank és a PowerMD útmutató | Teljes `learning/` csomag elkészült (45 védési kérdés, 4 numerikus mintapélda, ütemterv, beszédterv, puskázó, PowerMD útmutató) | **Javítva** |
| **AUD-07** | Közepes | Hiányzott az önálló szakirodalmi adatlap (`peer-reviewed` vs `preprint`) és a követelmény-nyomonkövetési mátrix | Létrehozva: `docs/research-review.md`, `docs/references.md`, `docs/requirements-traceability.md` | **Javítva** |
| **AUD-08** | Alacsony | Nem volt futtatható szerződésteszt az `FR-07`, `FR-08`, `ADR-003`, `ADR-004` invariánsokra | Létrehozva: `poc/ssl_smoke.py` + `poc/tests/test_ssl_smoke.py` (8/8 zöld `pytest`, 0 `ruff` hiba; szintetikus adaton) | **Javítva** |

---

## 3. Történeti rekordok integritásának igazolása

- `00-project/03-presentation-1.md`: **érintetlen** (`git diff main -- 00-project/03-presentation-1.md` üres).
- `00-project/application/round-2/2026-ST-02.md`: **érintetlen** (`git diff main -- 00-project/application/round-2/2026-ST-02.md` üres).
- `.gitignore`: **érintetlen**, továbbra is tiltja a nyers adathalmazok, modellbinárisok és lokális kurzusfájlok feltöltését.
