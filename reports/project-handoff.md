# Szanitizált projekt-átadási összefoglaló (`reports/project-handoff.md`)

Ez a dokumentum egy **publikus repóba szánt, szanitizált átadási jegyzék**, amelynek alapján Horváth Ádám kézzel frissítheti a saját helyi projekt-kontextus jegyzeteit (a publikus repóban nem szerepelnek lokális fájlútvonalak, munkaállomás-nevek vagy nem verziókezelt belső állományok).

---

## 1. Irányadó projektállapot (2026-11-29)

- **Projektazonosító és téma:** `2026-ST-02` — *Hálózati anomáliák felismerése önfelügyelt gépi tanulással* (**JÓVÁHAGYVA**)
- **Hallgató:** Horváth Ádám (DJLZI4)
- **Témavezető (projektbrief szerint):** Tamás STORCZ
- **Primer adathalmaz:** **CIC-IDS2017** (**JÓVÁHAGYVA**, Engelen et al. 2021/2022 javított kiadás preferált, szigorú minőségjelentéssel)
- **Aktív detektor-paradigma:** **Kizárólag önfelügyelt tanulás (SSL)** — klasszikus felügyelet nélküli modellek (Isolation Forest, One-Class SVM, LOF, PCA) aktív modellként és tartalékként is **TILTÁSBAN** (`ADR-003`).
- **Aktív modellpár (nincs előre kihirdetett győztes):**
  1. **Modell A — Masked Denoising Autoencoder (Masked DAE)** (prediktív / rekonstrukciós SSL, PyTorch, MSE + top-5 oszlop-reziduum `FR-19`).
  2. **Modell B — NeuTraL AD** (Qiu et al., ICML 2021 — $K$ tanult neurális transzformáció + Determinisztikus Kontrasztív Veszteség `DCL`, PyTorch).
  - **SSL-only tartalékok (csak ADR-rel és témavezetői egyeztetéssel):** SCARF (ICLR 2022), SubTab (NeurIPS 2021).
- **Szivárgásvédelem és küszöb (`ADR-004`):** Nap/idő-tudatos split; `train_normal` assert 0 támadás (`FR-07`); `Flow ID`/IP/`Timestamp` kizárva (`BR-02`); skálázó `fit` csak `train_normal`-on (`FR-08`); küszöb $\tau$ kizárólag `val_normal`-on rögzített FPR-célból (alapértelmezés: 1% FPR); elsődleges metrikák: **PR-AUC**, **AUROC**, **TPR @ 0,5%/1%/5% FPR**, **LOAFO** (`FR-15`).
- **Technológiai stack és szervezés (`ADR-005`):** Python 3.11+, PyTorch, `pandas`+Parquet, `scikit-learn` (csak skálázás + metrikák), **Streamlit MVP UI** (4 lépés; CLI+export tartalék), `pytest` + `ruff`, **GitHub Projects** (nem Trello).
- **Mérföldkövek:**
  - **Presentation 1:** 2026-10-21-én bemutatva (`00-project/03-presentation-1.md` érintetlenül megőrizve; átdolgozott SSL-változat: `00-project/03-presentation-1-revised.md`).
  - **Presentation 2:** 2026-12-02 reggelre előkészítve (`00-project/04-presentation-2.md` + `learning/` csomag).
  - **2. félév (Projekt 2):** M1–M6 ütemterv (`00-project/05-project-2-roadmap.md`).

---

## 2. Frissített repótérkép (amit érdemes átvenni a helyi kontextusba)

- **Projektmag (`00-project/`):** `01-project-outline.md`, `02-specification.md`, `03-presentation-1.md` (történeti), `03-presentation-1-revised.md`, `04-presentation-2.md`, `05-project-2-roadmap.md`, `application/round-2/2026-ST-02.md` (történeti).
- **Döntések és szakirodalom (`docs/`):** `audit-and-ssl-redesign.md`, `decision-log.md`, `requirements-traceability.md`, `research-review.md`, `references.md`, `decisions/ADR-001..005.md`.
- **Hallgatói felkészítő (`learning/`):** `README.md`, `study-plan.md`, `01`–`05` modulok (45 védési kérdés), `mathematical-foundations.md`, `common-mistakes.md`, `quick-revision.md`, `slide-by-slide-speaking-guide.md`, `powermd-access-guide.md`, `presentation-1-notes.md`, `presentation-2-notes.md`.
- **Audit- és validációs jelentések (`reports/`):** `repository-audit.md`, `presentation-validation.md`, `project-handoff.md`, `final-audit.md`.
- **Szintetikus SSL füstteszt (`poc/`):** `ssl_smoke.py`, `tests/test_ssl_smoke.py`, `requirements.txt`, `README.md` *(kizárólag szintetikus szerződésellenőrzés, nem CIC benchmark)*.

---

## 3. Nyitott manuális teendők Ádám számára

1. **PR #1 átnézése és merge-elése `main`-be** (a védés előtt, hogy a `main` nyers PowerMD linkje éljen).
2. **PowerMD élő főpróba** (`00-project/04-presentation-2.md`) laptopon + telefonon, offline tartalékkal (`learning/presentation-2-notes.md`).
3. **Felkészülés a `learning/study-plan.md` szerint** 2026-12-02 reggelig.
4. **GitHub Projects tábla létrehozása / linkelése** az M1–M6 issue-kkal a 2. félév indulásakor.
5. **Helyi projekt-kontextus fájl frissítése** a fenti 1–2. pont alapján (különösen: Isolation Forest törlése, CIC-IDS2017 jóváhagyása, Masked DAE + NeuTraL AD pár, GitHub Projects).
