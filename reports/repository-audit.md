# Repozitórium-audit jelentés (`reports/repository-audit.md`)

**Repozitórium:** `https://github.com/MrBombOn/HA-PROJEKT`  
**Auditált alapállapot:** `main` @ `be049de` · **Korábbi PR-pillanatkép:** `08e8f287119ac3fe79144d53ce50e27b839f15b0`  
**Célág:** `cursor/ha-projekt-presentation-2-master`  
**Dátum:** 2026-11-29

---

## 1. Kiinduló állapot (`main` @ `be049de`)

A kiinduló `main` ág 5 verziókezelt fájlt tartalmazott:
1. `.gitignore` — helyesen kizárta a lokális kurzusanyagokat, nyers adathalmazokat és modellbinárisokat.
2. `README.md` — kezdeti áttekintés, törött hivatkozással a nem létező `00-project/01-project-outline.md` fájlra.
3. `00-project/application/round-2/2026-ST-02.md` — 2. körös témajelentkezés (történeti rekord).
4. `00-project/02-specification.md` — korábbi specifikáció (még Isolation Forest baseline-nal, nem lezárt CIC-IDS2017 státusszal, lokális munkaállomás- és Trello-utalásokkal).
5. `00-project/03-presentation-1.md` — a `2026-10-21`-én megtartott 1. prezentáció (történeti rekord).

---

## 2. Feltárt eltérések és javítási intézkedések (`AUD-01`–`AUD-14`)

### 2.1. 1. körös alap-újratervezés (`a225b6f`..`08e8f28`)

| Audit ID | Súlyosság | Feltárt hiba / hiány | Javítás | Státusz |
| --- | --- | --- | --- | --- |
| **AUD-01** | Kritikus | Isolation Forest és klasszikus felügyelet nélküli modellek (OCSVM, PCA) aktív baseline-ként / tartalékként | Teljes kivezetés (`BR-03`, `ADR-003`); kizárólagos SSL modellpár (**Masked DAE** + **NeuTraL AD**) | **Javítva** |
| **AUD-02** | Magas | CIC-IDS2017 státusza lezáratlan, CICFlowMeter hibák (Engelen et al., 2021; Liu et al., 2022) kezelése hiányzott | Jóváhagyott primer benchmark (`ADR-002`, `BR-12`), hibakezelési és minőségjelentési protokoll | **Javítva** |
| **AUD-03** | Magas | Hiányzó `01-project-outline.md` (törött link), `05-project-2-roadmap.md`, `decision-log.md`, `ADR-001`–`ADR-005` | Létrehozva és összekapcsolva | **Javítva** |
| **AUD-04** | Magas | Hiányzó P2 (`04-presentation-2.md`) és SSL-tiszta P1-revised (`03-presentation-1-revised.md`) | Elkészült PowerMD formátumban, 6-mezős `@note` súgókkal és mobilos tartalékokkal | **Javítva** |
| **AUD-05** | Közepes | Lokális munkaállomás-nyomok és elavult Trello-hivatkozások a `02-specification.md`-ben | Eltávolítva; repóhigiéniai ellenőrzés `0` találat | **Javítva** |
| **AUD-06** | Közepes | Hiányzó magyar hallgatói felkészítő csomag, védési kérdésbank és PowerMD útmutató | Teljes `learning/` csomag (45 védési kérdés, tanulási terv, beszédterv, fogalomtár, puskázó) | **Javítva** |
| **AUD-07** | Közepes | Hiányzó szakirodalmi adatlap és követelmény-nyomonkövetési mátrix | Létrehozva: `docs/research-review.md`, `docs/references.md`, `docs/requirements-traceability.md` | **Javítva** |

### 2.2. 2. körös védési készség- és korrekciós finomhangolás (`FIX-01`–`FIX-14`)

| Audit ID | Súlyosság | Feltárt hiba a `08e8f28` pillanatképen | Célzott javítás (`FIX-01`–`FIX-14`) | Státusz |
| --- | --- | --- | --- | --- |
| **AUD-08** | Magas | Jelölési ütközés: a döntési küszöb és a NeuTraL AD hőmérséklet-paramétere egyaránt $\tau$ jelölést kapott; elnagyolt Masked DAE / DCL definíció | Kanonikus jelölés minden aktív fájlban: **$\gamma$** = döntési küszöb ($Q_{1-\alpha}(S(\mathcal{D}_{\text{val\_normal}}))$), **$\tau > 0$** = NeuTraL AD hőmérséklet; pontosított Masked DAE + DCL egyenletek; 6 Python-ellenőrzött numerikus példa (`FIX-02`) | **Javítva** |
| **AUD-09** | Magas | Metrika- és státuszpontatlanságok: Average Precision (AP) trapéz PR-AUC-ként nevezve; célérték vs mért teszt FPR, $\text{TPR}(\gamma)$ vs ROC-TPR@FPR nem elválasztva; Engelen-kiadás „jóváhagyott” hatást kelthetett | Pontos elválasztás a specifikációban, ADR-ekben, P2-ben, tananyagban és POC-ban (`average_precision` vs `trapezoidal_pr_auc`); Engelen-kiadás **javasoltként** (nem külön jóváhagyottként) jelölve; 3 evidenciakategória elválasztva (`FIX-03`, `FIX-12`) | **Javítva** |
| **AUD-10** | Magas | Szakirodalom hiányolt 2024–2025-ös táblázatos SSL AD referenciákat (MCM, NPT-AD, DRL, MS-IDS, RUIDS, GraphIDS, Davis & Goadrich 2006) | 9-kritériumos újravizsgálat (`docs/research-review.md`), `docs/references.md` kibővítve **22 ellenőrzött forrásra** (20 peer-reviewed + 2 preprint); Masked DAE + NeuTraL AD tudományosan megerősítve, **MCM** (ICLR 2024) 2. féléves opcionális bővítményként felvéve (`FIX-01`) | **Javítva** |
| **AUD-11** | Közepes | `00-project/00-application.md` elérés, Discussant 2 ellenőrzőlista és őszinte PM tábla státusz hiányzott | Létrehozva `00-project/00-application.md` (történeti `round-2/2026-ST-02.md` érintetlenül hagyva) és `docs/discussant-2-checklist.md` (`UNKNOWN` mezőkkel); `05-project-2-roadmap.md` bővítve teljes `WP-01`–`WP-16` feladatlistával, CSV-sablonnal és őszinte Trello vs GitHub Projects státusszal (`FIX-04`, `FIX-11`) | **Javítva** |
| **AUD-12** | Magas | PowerMD csak statikusan volt ellenőrizve; P2 néhány diája túlcsordulásra hajlamos lehetett; PowerMD UI lépések nem a hivatalos dokumentációból származtak | **Élő headless Chrome PowerMD render** (`https://powermd.atomforge.eu/render`) lefuttatva: P1-revised és P2 egyaránt **`No issues found.`**, `0` KaTeX hiba, `2` Mermaid SVG; hivatalos UI eljárás (`Open from a link`, `Choose file`, `Start remote` → `Approve`) dokumentálva (`FIX-06`, `FIX-07`, `FIX-08`) | **Javítva** |
| **AUD-13** | Magas | `poc/ssl_smoke.py` peremeset- és adatszivárgás-hibái (1D/2D címke, sor-szám, érvénytelen címke, hiányzó címkeoszlop, duplikált feature oszlop, címkeszivárgás feature-ként, érvénytelen hiperparaméterek, NaN/Inf pontszám, 1-osztályú teszt, `>=` küszöbhatár, AP vs trapéz PR-AUC elnevezés) | Minden feltárt hiba javítva `poc/ssl_smoke.py`-ban; fókuszált regressziós tesztek hozzáadva (`13/13 pytest` PASS, `0 ruff` hiba) (`FIX-12`) | **Javítva** |
| **AUD-14** | Magas | `README.md` keverte az oktatói és belső fájlokat; `reports/final-audit.md` átírta/szépítette az `AC-01`–`AC-30` kritériumokat | `README.md` oktató-központú főrészre és elkülönített kiegészítő részre bontva (`FIX-10`); `reports/final-audit.md` szigorú `PASS`/`FAIL`/`BLOCKED`/`NOT APPLICABLE` osztályozással és 4-kategóriás bontással újjáépítve (`FIX-13`) | **Javítva** |

---

## 3. Történeti rekordok integritásának igazolása

- `00-project/03-presentation-1.md`: **érintetlen** (`git diff main -- 00-project/03-presentation-1.md` üres).
- `00-project/application/round-2/2026-ST-02.md`: **érintetlen** (`git diff main -- 00-project/application/round-2/2026-ST-02.md` üres).
- `.gitignore`: **érintetlen** (`git diff main -- .gitignore` üres), továbbra is tiltja a nyers adathalmazok, modellbinárisok és lokális kurzusfájlok feltöltését.
