# Szanitizált projekt-átadási összefoglaló (`reports/project-handoff.md`)

Ez a dokumentum egy **publikus repóba szánt, szanitizált átadási jegyzék**, amelynek alapján Horváth Ádám kézzel frissítheti a saját helyi projekt-kontextus jegyzeteit (a publikus repóban nem szerepelnek lokális fájlútvonalak, munkaállomás-nevek vagy nem verziókezelt belső állományok).

---

## 1. Irányadó projektállapot (2026-11-29)

- **Projektazonosító és téma:** `2026-ST-02` — *Hálózati anomáliák felismerése önfelügyelt gépi tanulással* (**JÓVÁHAGYVA**)
- **Hallgató:** Horváth Ádám (`DJLZI4`)
- **Témavezető (projektbrief szerint):** Tamás STORCZ
- **Primer adathalmaz:** **CIC-IDS2017** (**JÓVÁHAGYVA**). Az Engelen et al. (2021/2022) javított kiadás szakmailag **javasolt** a CICFlowMeter hibák elkerülésére, de külön témavezetői jóváhagyásáról nincs rögzített bizonyíték.
- **Aktív detektor-paradigma:** **Kizárólag önfelügyelt tanulás (SSL)** — klasszikus felügyelet nélküli modellek (Isolation Forest, One-Class SVM, LOF, PCA) aktív modellként és tartalékként is **TILTÁSBAN** (`ADR-003`, `BR-03`).
- **Aktív modellpár (nincs előre kihirdetett győztes):**
  1. **Modell A — Masked Denoising Autoencoder (Masked DAE):** prediktív / maszkolt rekonstrukciós SSL ($\tilde{x} = (1-m)\odot x + \epsilon$, determinisztikus tiszta inferencia $S_{\text{DAE}}(x)$, top-$k$ oszlop-reziduum `FR-19`).
  2. **Modell B — NeuTraL AD** (Qiu et al., ICML 2021): $K$ tanult neurális transzformáció + Determinisztikus Kontrasztív Veszteség (`DCL`, hőmérséklet $\tau > 0$), determinisztikus anomáliapontszám negatív minibatch nélkül.
  - **2. féléves opcionális SSL-bővítmény / tartalékok (csak ADR + témavezetői jóváhagyással):** **MCM** (Yin et al., ICLR 2024 — elsődleges opcionális SSL bővítmény), **SCARF** (ICLR 2022), **SubTab** (NeurIPS 2021).
- **Szivárgásvédelem, küszöb és metrikák (`ADR-004`):** Nap/idő-tudatos split; `train_normal` hard guard (`assert n_attack == 0`, `FR-07`); `Flow ID`/IP/`Timestamp` kizárva (`BR-02`); skálázó `fit` kizárólag `train_normal`-on (`FR-08`); döntési küszöb **$\gamma = Q_{1-\alpha}(S(\mathcal{D}_{\text{val\_normal}}))$** ($\alpha \in \{0{,}5\%, 1\%, 5\%\}$, riasztás ha $S(x) \ge \gamma$); elsődleges rangsormetrika **Average Precision (AP)** (elkülönítve a trapéz PR-AUC-tól), másodlagos **AUROC**, üzemeltetési metrikák **$\text{TPR}(\gamma)$** és **mért teszt FPR** (elkülönítve a célérték $\alpha$-tól és a ROC-alapú TPR@FPR-től) + **LOAFO** (`FR-15`).
- **Technológiai stack és szervezés (`ADR-005`):** Python 3.11+, PyTorch, `pandas`+Parquet, `scikit-learn` (csak skálázás + metrikák), 4-nézetes **Streamlit MVP UI** (CLI+export tartalék), `pytest` + `ruff`. Projektmenedzsment: **GitHub Projects javasolt** (`00-project/05-project-2-roadmap.md` teljes `WP-01`–`WP-16` feladatlistával), de **élő tábla még nincs létrehozva**, és a Trello helyettesítése nincs hivatalosan visszaigazolva.
- **Mérföldkövek:**
  - **Presentation 1:** `2026-10-21`-én bemutatva (`00-project/03-presentation-1.md` érintetlenül megőrizve; átdolgozott SSL-változat: `00-project/03-presentation-1-revised.md`).
  - **Presentation 2:** `2026-12-02` reggelre előkészítve (`00-project/04-presentation-2.md`, pontosan **16 dia**, élő headless Chrome PowerMD render 4 felbontáson: `0 issue(s), 0 warning(s)`).
  - **Discussant 2 (technikai opponens):** előkészítő ellenőrzőlista a `docs/discussant-2-checklist.md` fájlban (kijelölt peer, dátum, rubrika jelenleg `UNKNOWN`).
  - **2. félév (Projekt 2):** `M1`–`M6` / `WP-01`–`WP-16` ütemterv (`00-project/05-project-2-roadmap.md`).

---

## 2. Frissített repótérkép (amit érdemes átvenni a helyi kontextusba)

- **Hivatalos akadémiai dokumentumok (`00-project/` + `docs/`):**
  - `00-project/00-application.md` (+ történeti `00-project/application/round-2/2026-ST-02.md`)
  - `00-project/01-project-outline.md`, `00-project/02-specification.md`, `00-project/03-presentation-1.md` (történeti), `00-project/03-presentation-1-revised.md` (8 dia), `00-project/04-presentation-2.md` (16 dia), `00-project/05-project-2-roadmap.md`
  - `docs/decisions/ADR-001..005.md`, `docs/decision-log.md`, `docs/research-review.md`, `docs/references.md` (22 ellenőrzött forrás), `docs/requirements-traceability.md`, `docs/discussant-2-checklist.md`, `docs/audit-and-ssl-redesign.md`.
- **Hallgatói felkészítő (`learning/`):** `README.md`, `presentation-2-training.md` (16 fejezet, mindegyikben A–J oktatói felépítés nulláról), `study-plan.md` (2 napos terv), `01`–`05` modulok (45 védési kérdés), `mathematical-foundations.md` (6 ellenőrzött numerikus példa), `common-mistakes.md`, `quick-revision.md`, `slide-by-slide-speaking-guide.md`, `powermd-access-guide.md`, `presentation-1-notes.md` (8 dia), `presentation-2-notes.md` (16 dia).
- **Audit- és validációs jelentések (`reports/`):** `repository-audit.md`, `presentation-validation.md`, `project-handoff.md`, `final-audit.md`.
- **Minimális szintetikus SSL füstteszt (`poc/`):** `ssl_smoke.py`, `tests/test_ssl_smoke.py` (`13/13 pytest`, `0 ruff`), `requirements.txt`, `README.md` *(kizárólag szintetikus szerződésellenőrzés, nem CIC-IDS2017 benchmark)*.

---

## 3. Tulajdonosi manuális teendők (automatizáltan nem elvégezhetők)

1. **Élő PowerMD + telefonos remote főpróba Ádám saját eszközein** (`00-project/04-presentation-2.md`, `Start remote` → QR → `Approve`, plusz offline PDF + `learning/presentation-2-notes.md` tartalék ellenőrzése).
2. **2 napos felkészülés a `learning/presentation-2-training.md` és `learning/study-plan.md` alapján** `2026-12-02` reggelig.
3. **Projektmenedzsment eszköz egyeztetése az oktatóval/témavezetővel** (Trello vs GitHub Projects), majd az élő tábla kézi létrehozása a `00-project/05-project-2-roadmap.md` §5–§6 alapján.
4. **Discussant 2 (technikai opponens) feladat teljesítése** a `docs/discussant-2-checklist.md` segítségével, amint a kijelölt hallgatótárs, határidő és rubrika ismertté válik.
5. **Helyi nem-verziókezelt projekt-kontextus frissítése** a fenti 1–2. pont alapján (különösen: Isolation Forest törlése, CIC-IDS2017 jóváhagyása, Engelen-kiadás javasolt státusza, Masked DAE + NeuTraL AD, $\gamma$ vs $\tau$, AP vs trapéz PR-AUC, Trello vs GitHub Projects nyitott státusz).
