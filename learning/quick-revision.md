# Villámismétlő — 5 perccel védés előtt (`quick-revision.md`)

**Cél:** 2026-12-02 reggel 5 perc alatt felfrissíteni a kulcsfogalmakat, képleteket, pontos szimbólumokat és tiltott állításokat.

---

## 1. Egyetlen mondatos nyitás

> *„A `2026-ST-02` projektben kizárólag önfelügyelt (SSL) hálózati flow-anomáliadetektáló rendszert terveztem jóváhagyott CIC-IDS2017 adatra: két eltérő PyTorch architektúrát — **Masked Denoising Autoencoder**-t és **NeuTraL AD**-t — hasonlítunk össze azonos szivárgásmentes protokollon, `val_normal` $\gamma$ küszöbbel és zéró hálózati blokkolással.”*

---

## 2. Az 5 pillér

1. **Hatókör (`ADR-001`):** Jóváhagyott téma (`2026-ST-02`), passzív elemzői detekció. **Kívül:** támadás, forgalomgenerálás, automatikus tűzfal-blokkolás.
2. **Adat (`ADR-002`):** **CIC-IDS2017 jóváhagyva** (~2,83M flow, 5 nap, hétfő `BENIGN`, kedd–péntek 14 támadási osztály). **Engelen et al. (2021/2022) javított kiadás ajánlott** *(külön nem előjóváhagyott)* a >25% TCP appendix és `FIN`/`RST` hiba miatt. `Flow ID`/IP/`Timestamp`/címke tiltva.
3. **Kizárólagos SSL (`ADR-003`):**
   - **Modell A — Masked DAE:** tanítás $\tilde{x} = (1-m)\odot x + \epsilon$ ($m_j \sim \text{Bernoulli}(p)$); inferencia tiszta $x$-en $S_{\text{DAE}}(x) = \frac{1}{d}\sum (x_j-\hat{x}_j)^2$ + **top-5 reziduum $r_j$** (`FR-19`).
   - **Modell B — NeuTraL AD (ICML 2021):** $K$ tanult $T_k(x)$, közös $f_\phi$, hőmérséklet **$\tau > 0$**, $h(x_a,x_b) = \exp(\mathrm{sim}(f_\phi(x_a),f_\phi(x_b))/\tau)$, közvetlen determinisztikus DCL pontszám $S_{\text{NeuTraL}}(x)$.
   - **Nincs előre győztes.** **Nincs** IF/OCSVM/LOF/PCA (tartalék/bővítés is csak SSL: MCM [ICLR 2024], SCARF, SubTab + ADR).
4. **Szivárgásvédelem és értékelés (`ADR-004`):**
   - `assert n_attack == 0` (`train_normal` és `val_normal`); scaler `fit` **csak** `train_normal`-on.
   - Döntési küszöb: **$\gamma = Q_{1-\alpha}(S(\text{val\_normal}))$** (alapértelmezés $\alpha = 1\%$), riasztás ha $S(x) \ge \gamma$, nulla `test`-hangolás.
   - Metrikák: **Average Precision (AP)** *(elsődleges)*, külön **trapezoid PR-AUC**, **AUROC**, **validációs cél-FPR vs. megfigyelt teszt FPR**, **$\text{TPR}(\gamma)$ vs. ROC TPR@FPR**, **LOAFO**, 3+ seed.
5. **Stack és PM (`ADR-005`):** Python 3.11+ · **PyTorch** · `pandas`/Parquet · `scikit-learn` (csak skálázás + metrika) · **Streamlit MVP** (4 nézet) · `pytest`/`ruff` · **GitHub Projects** *(javasolt; élő tábla még nincs, Trello-csere egyeztetésre vár)*.

---

## 3. Tiltólista (soha ne hangozzon el)

- „Isolation Forest baseline / fallback”
- „A NeuTraL AD / Masked DAE biztosan jobb”
- „Van már CIC-IDS2017 mérésünk” *(a `poc/` szintetikus füstteszt!)*
- „Az Engelen-kiadás külön előjóváhagyott” *(a CIC-IDS2017 jóváhagyott, az Engelen-kiadás ajánlott)*
- „A GitHub Projects tábla már él / a Trello hivatalosan kiváltva”
- „A $\tau$ a döntési küszöb” *($\tau$ = NeuTraL AD hőmérséklet, $\gamma$ = döntési küszöb!)*
- „Accuracy alapján döntünk” / „Automatikusan blokkoljuk a támadót”

---

## 4. Villám-Q&A (a 7 legvalószínűbb kérdés)

1. **Miért kizárólagos SSL?** Módszertani tisztaság: két eltérő SSL-paradigma közös PyTorch alapon fair összehasonlítása (`ADR-003`).
2. **Miért nem MCM (ICLR 2024) vagy NPT-AD (ICML 2024)?** A Masked DAE egyszerű, determinisztikus top-5 reziduumot ad; az NPT-AD inferencia-költsége túl magas CIC-re; az MCM 2. féléves ablációs opció marad.
3. **Miben más a NeuTraL AD, mint a SCARF/SimCLR?** Tanult transzformációkat használ és tesztidőben sem igényel negatív minibatch-et; a DCL közvetlenül ad determinisztikus $S(x)$-et.
4. **Miért külön AP és trapezoid PR-AUC?** Davis & Goadrich (ICML 2006) szerint a lineáris interpoláció a PR-térben torzíthat; a két képlet eltérő értéket ad, ezért AP az elsődleges.
5. **Miért különbözhet a teszt FPR az 1%-os validációs $\alpha$-tól?** A hétfői és kedd–pénteki `BENIGN` forgalom közti eloszláseltolódás (*drift*) miatt — ezért mindkettőt külön riportáljuk.
6. **Miért kell LOAFO normal-only tanításnál?** Kizárja a kutatói túlilleszkedést (*researcher overfitting*) egy teljes támadáscsaládra.
7. **Van futó kódotok?** Igen, szintetikus szerződés-ellenőrző POC (`poc/ssl_smoke.py`, **13/13 zöld `pytest`**, 0 `ruff` hiba) — hangsúlyozva, hogy ez nem CIC-benchmark.
