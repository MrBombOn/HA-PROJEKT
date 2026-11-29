# Teljes repóaudit és kizárólagos önfelügyelt (SSL) újratervezés — 2026-ST-02

**Projekt:** 2026-ST-02 — *Hálózati anomáliák felismerése önfelügyelt gépi tanulással*  
**Hallgató:** Horváth Ádám (DJLZI4)  
**Témavezető (projektbrief szerint):** Tamás STORCZ  
**Állapot:** Téma jóváhagyva · CIC-IDS2017 jóváhagyva (javított Engelen-kiadás ajánlott) · P1 leadva (2026-10-21, megőrizve) · P2 előkészítve (2026-12-02 reggelre)

---

## 1. Repóaudit (a `main` ág kiinduló állapota ellen)

A kiinduló `main` ág (commit `be049de`) öt fájlt tartalmazott: `.gitignore`, `README.md`, `00-project/application/round-2/2026-ST-02.md`, `00-project/02-specification.md` és `00-project/03-presentation-1.md`.

### 1.1 Felfedezett eltérések és hiányosságok

| Terület / fájl | Kiinduló állapot a `main`-en | Probléma az új döntésekkel | Újratervezési lépés |
| --- | --- | --- | --- |
| **Detektori paradigma** (`02-specification.md`, `03-presentation-1.md`) | Isolation Forest mint aktív baseline + Autoencoder/SSL (és OCSVM/PCA említés) | A végleges szakmai döntés szerint **nincs** Isolation Forest vagy klasszikus felügyelet nélküli modell aktív detektorként; **kizárólag önfelügyelt tanulás (SSL)** engedélyezett | Átállás két eltérő SSL-paradigmára (**Masked DAE** + **NeuTraL AD**); `03-presentation-1.md` történeti megőrzése, `03-presentation-1-revised.md` és frissített `02-specification.md` létrehozása |
| **Adathalmaz státusz** (`02-specification.md` BR-12, §11) | CIC-IDS2017 „témavezetővel validálandó” | A témavezető a CIC-IDS2017-et jóváhagyta primer benchmarkként | Státusz lezárása jóváhagyottként (`ADR-002`); Engelen et al. (2021) / Liu et al. (2022) hibakezelése és javított kiadás szakmai ajánlásként rögzítve |
| **Hiányzó kurzus- és projektfájlok** (`README.md`, `02-specification.md`) | Hiányzott a `00-application.md`, `01-project-outline.md`, `04-presentation-2.md`, `05-project-2-roadmap.md` és az ADR-ek | Törött hivatkozások és hiányzó formális vázlat / technikai javaslat | `00-project/00-application.md` (a round-2 fájl megőrzésével), `01-project-outline.md`, `04-presentation-2.md`, `05-project-2-roadmap.md`, `ADR-001..005`, `docs/discussant-2-checklist.md` létrehozása |
| **Helyi / gép-specifikus nyomok** (`02-specification.md` §9) | Személyes munkaállomásra, „helyi Decision Log”-ra és nyitott Trello URL-re mutató szöveg | Helyi munkaállomás-hivatkozás nem való publikus repóba | Minden lokális nyom törölve; GitHub Projects javasolt feladatszerkezet (`05-project-2-roadmap.md`), jelezve, hogy még nincs élő tábla és nem igazolt Trello-helyettesítés |
| **Hallgatói felkészülés** | Nem volt publikus, strukturált tananyag a repóban | A védésen (P1-revised + P2) a felolvasás tiltott, az SSL-mélységet szóban védeni kell | Teljes magyar `learning/` csomag (elmélet, ellenőrzött numerikus matematika, protokoll, stack, fogalomtár, 45 kérdéses védési bank, 2 napos tanulási terv) |

> **Történeti integritási szabály:** A 2026-10-21-én bemutatott [`00-project/03-presentation-1.md`](../00-project/03-presentation-1.md) és a [`00-project/application/round-2/2026-ST-02.md`](../00-project/application/round-2/2026-ST-02.md) eredeti formájában, byte-ra érintetlenül megmarad.

---

## 2. Tudományos szakirodalmi megalapozás (ellenőrzött hivatkozások)

A teljes 22 forrásos, **peer-reviewed vs. preprint** megkülönböztetéssel ellátott adatbázis a [`docs/references.md`](references.md), a 9-szempontú összehasonlító mátrix pedig a [`docs/research-review.md`](research-review.md) dokumentumban található. Fő tézisek:

1. **Táblázatos SSL sajátossága:** A flow-táblák heterogén, nem-szekvenciális, ferde eloszlású oszlopokból állnak (Grinsztajn et al., NeurIPS 2022; Liu et al., IEEE TKDE 2023; Wang et al., *preprint*, 2024).
2. **Aktív és 2023–2025-ös SSL-irányok:**
   - **Prediktív / maszkolt rekonstrukció:** DAE (Vincent et al., ICML 2008), nemlineáris AE AD (Sakurada & Yairi, 2014), VIME (Yoon et al., NeurIPS 2020), valamint a friss **MCM** (Yin et al., ICLR 2024 — tanulható többmaszkos rekonstrukció), **NPT-AD** (Thimonier et al., ICML 2024 — Non-Parametric Masked Feature Transformer), **MS-IDS** (Lu et al., Applied Soft Computing 2025) és **RUIDS** (Wang et al., Computers & Security 2023).
   - **Kontrasztív / transzformációs SSL:** **NeuTraL AD** (Qiu et al., ICML 2021 — tanulható transzformációk + DCL), **SCARF** (Bahri et al., ICLR 2022), **CLAN** (Wilkie et al., IEEE CSR 2025).
   - **Hibrid / dekomponált / gráf SSL:** **SubTab** (Uçar et al., NeurIPS 2021), **DRL** (Ye et al., ICLR 2025), **GraphIDS** (Guerra et al., NeurIPS 2025) és PCAP-Transformer (Koukoulis et al., *preprint*, 2025).
3. **CIC-IDS2017 kritikai irodalom:** Sharafaldin et al. (ICISSP 2018) eredeti adathalmazában Engelen et al. (IEEE SPW 2021) és Liu et al. (IEEE CNS 2022) >25% TCP appendix töredéket, hibás `RST`-kezelést és `Attempted` címkezajt igazolt (lásd még LYCOS-IDS2017, Rosay et al., 2021). Ezért az Engelen-javított kiadás **szakmailag ajánlott**, miközben a témavezetői jóváhagyás a CIC-IDS2017 benchmarkra szól.

---

## 3. SSL modellkiválasztás (megtartott pár, nincs előre kihirdetett győztes)

A [`docs/research-review.md`](research-review.md) 9-szempontú összehasonlítása alapján **megtartjuk** az aktív SSL-modellpárt:

- **Modell A — Masked Denoising Autoencoder (Masked DAE):** prediktív / maszkolt rekonstrukciós SSL ($m_j \sim \text{Bernoulli}(p)$, $\tilde{x} = (1-m)\odot x + \epsilon$; determinisztikus tiszta inferencia-MSE + top-5 oszlopreziduum `FR-19`-hez).
- **Modell B — NeuTraL AD (Qiu et al., ICML 2021):** tanulható transzformációs kontrasztív SSL ($K$ neurális transzformáció $T_1\dots T_K$, közös enkóder $f_\phi$, exponenciális koszinusz-hasonlóság $h(x_a,x_b) = \exp(\text{sim}(f_\phi(x_a), f_\phi(x_b))/\tau)$ hőmérséklettel $\tau > 0$, és Determinisztikus Kontrasztív Veszteség $S_{\text{NeuTraL}}(x)$ mint közvetlen anomáliapontszám).
- **Miért nem cseréljük le őket?** A pár két gyökeresen eltérő indukciós torzítást mér (input-rekonstrukció vs. látens transzformációs invariancia), CPU/GPU-n kivitelezhető, reprodukálható és determinisztikus soronkénti pontszámot ad. Az **MCM (ICLR 2024)** opcionális 2. féléves ablációs bővítésként, a **SCARF** és a **SubTab** dokumentált SSL-tartalékként marad meg.
- **Tiltott kategória (`BR-03`):** Isolation Forest, One-Class SVM, LOF, PCA, k-means szigorúan kizárva.
- **Tudományos semlegesség (`BR-10`):** Összehasonlítható CIC-IDS2017 mérések nélkül nem jelentünk ki győztest.

---

## 4. Adat- és értékelési protokoll (`ADR-002`, `ADR-004`)

1. **Szivárgásmentes előfeldolgozás (`FR-07`, `FR-08`, `BR-02`):** `Flow ID`, IP, `Timestamp` és címkeoszlop tiltva a feature-mátrixban; `Inf` → `NaN`, medián-imputáció, kvantilis-clipping és `RobustScaler` `fit` **kizárólag `train_normal`-on** (0 támadás).
2. **Validációs küszöbkalibrálás ($\gamma \neq \tau$):** A döntési küszöböt kizárólag a `val_normal` halmazon állítjuk be: $\gamma = Q_{1-\alpha}(S(\text{val\_normal}))$ (alapértelmezés $\alpha = 1\%$, vizsgált rács $\{0{,}5\%, 1\%, 2\%, 5\%\}$). A `test` halmaz soha nem hangol modellt vagy küszöböt.
3. **Pontos metrika-elkülönítés (`ADR-004`, Davis & Goadrich 2006):**
   - **Average Precision (AP)** (`average_precision_score`, lépcsős összeg — elsődleges) vs. **trapezoid PR-AUC** (`auc(recall, precision)` — külön riportálva).
   - **Validációs cél-FPR ($\alpha$)** vs. **ténylegesen megfigyelt teszt FPR** ($\text{FPR}_{\text{test}}(\gamma)$).
   - **Validációs küszöbnél mért TPR** ($\text{TPR}_{\text{test}}(\gamma)$) vs. **ROC-görbéről olvasott TPR@FPR**.
   - **AUROC**, **LOAFO** (`FR-15`, nem látott támadáscsalád visszatartása) és erőforrás-költség (idő, csúcs-RAM/VRAM).
4. **Három eredménykategória elkülönítése (`BR-10`):** (1) publikált kutatási eredmények, (2) szintetikus POC füstteszt (`SYNTHETIC_SMOKE_ONLY_NOT_CICIDS2017`), (3) tervezett 2. féléves CIC-IDS2017 mérések.

---

## 5. Technológiai stack (`ADR-005`)

- **Python 3.11+**, **PyTorch** (egységes motor mindkét SSL-modellhez), `pandas` + `pyarrow` (**Parquet**), `scikit-learn` (kizárólag skálázás és metrikák — detektorok tiltva), **Streamlit** 4-nézetes MVP UI (2. félév, CLI+export vésztartalék), `pytest` + `ruff` + YAML config.
- **Projektmenedzsment:** Javasolt **GitHub Projects** + Issues feladatszerkezet (`00-project/05-project-2-roadmap.md`), azzal a kifejezett megjegyzéssel, hogy élő tábla még nincs létrehozva, és a korábbi kurzusanyagokban említett Trello kiváltása külön oktatói jóváhagyás nélkül nem tekintendő hivatalosan megerősítettnek.
