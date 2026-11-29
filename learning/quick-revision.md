# Gyorsismétlő puskázó — 5–10 perccel védés előtt (`quick-revision.md`)

**Cél:** 2026-12-02 reggel, közvetlenül a Presentation 2 előtt 5 perc alatt felfrissíteni minden kulcsszámot, képletet, tiltott állítást és aduász választ.

---

## 1. Egyetlen mondatos „elevator pitch”

> *„A 2026-ST-02 projektben kizárólag önfelügyelt (SSL) hálózati flow-anomáliadetektáló rendszert terveztem jóváhagyott CIC-IDS2017 adatra: két eltérő PyTorch architektúrát — **Masked Denoising Autoencoder**-t és **NeuTraL AD**-t — hasonlítunk össze azonos szivárgásmentes protokollon, `val_normal` FPR-küszöbbel és zéró hálózati blokkolással.”*

---

## 2. Az 5 pillér (amit mindenképp tudj álmodból is)

1. **Hatókör (`ADR-001`):** Jóváhagyott téma (`2026-ST-02`), passzív elemzői detekció. **Kívül:** támadásvégrehajtás, forgalomgenerálás, automatikus tűzfal-blokkolás.
2. **Adat (`ADR-002`):** Jóváhagyott **CIC-IDS2017** (~2,83M flow, 5 nap, hétfő = `BENIGN`, kedd–péntek = 14 támadáscsalád). Ismert hiba: **Engelen et al. (2021)** >25% TCP appendix + `FIN`/`RST`/címkezaj → javított kiadás preferált, `Flow ID`/IP/`Timestamp` tiltva.
3. **Kizárólagos SSL (`ADR-003`):**
   - **Modell A — Masked DAE:** véletlen maszk $m \sim \text{Bernoulli}(p)$ → rekonstrukció $\hat{x}$; tesztpontszám = $\text{MSE}(x, \hat{x})$; **top-5 oszlop-reziduum** (`FR-19`).
   - **Modell B — NeuTraL AD (Qiu et al., ICML 2021):** $K$ tanult transzformáció $T_k(x)$ + közös enkóder $f_\phi$; tesztpontszám = közvetlen **DCL $S(x)$** (nincs negatív minibatch igény tesztidőben).
   - **Nincs előre kihirdetett győztes.** **Nincs** Isolation Forest / OCSVM / LOF / PCA (tartalék esetén is csak SSL: SCARF / SubTab + ADR).
4. **Szivárgásvédelem és értékelés (`ADR-004`):**
   - `assert n_attack_in_train == 0` (`FR-07`); `RobustScaler` `fit` **csak** `train_normal`-on (`FR-08`).
   - Küszöb: $\tau = Q_{1-\alpha}(S(\text{val\_normal}))$, alapértelmezett $\alpha = 1\%$ FPR, **nulla `test`-hangolás**.
   - Metrikák: **PR-AUC** (elsődleges), **AUROC**, **TPR @ 0,5%/1%/5% FPR**, **LOAFO** holdout (`FR-15`), 3+ seed.
5. **Stack és szervezés (`ADR-005`):** Python 3.11+ · **PyTorch** · `pandas` + Parquet · `scikit-learn` (csak skálázás + metrika) · **Streamlit MVP** (4 nézet) · `pytest` + `ruff` · **GitHub Projects**.

---

## 3. Tiltólista (soha ne hangozzon el)

- „Isolation Forest baseline / fallback”
- „A NeuTraL AD / Masked DAE biztosan jobb”
- „Van már 97%-os CIC-IDS2017 mérésünk” *(a `poc/` szintetikus füstteszt!)*
- „Accuracy alapján döntünk”
- „Automatikusan blokkoljuk a támadót”
- „Trello”

---

## 4. Villám-Q&A (a 6 legvalószínűbb kérdés)

1. **Miért kizárólagos SSL?** Módszertani tisztaság: két eltérő SSL-paradigma közös PyTorch alapon fair összehasonlítása (`ADR-003`).
2. **Miben jobb a NeuTraL AD táblázatos adaton, mint a SimCLR/SCARF?** Nem kell kézi augmentációt tippelni és tesztidőben sem kell negatív minibatch; a DCL közvetlenül ad determinisztikus pontszámot.
3. **Miért nem a `train_normal`-on kalibráljátok a küszöböt?** A tanítóhalmaz túlilleszkedése túl alacsony küszöböt és magas teszt FPR-t okozna; ezért kell független `val_normal`.
4. **Miért fontos a LOAFO, ha normal-only a tanítás?** Kizárja a fejlesztői túlilleszkedést (*researcher overfitting*) egy teljes támadáscsaládra.
5. **Mi az a TCP appendix hiba?** Az eredeti CICFlowMeter az első TCP `FIN`-nél lezárta a flow-t, így >25% tartalmatlan töredék flow keletkezett (Engelen et al., 2021).
6. **Van már futó kódotok?** Igen, egy szintetikus szerződés-ellenőrző füstteszt (`poc/ssl_smoke.py`, 8/8 zöld `pytest`, 0 `ruff` hiba), amely a két PyTorch modellt és a szivárgásvédelmet igazolja — nem CIC-benchmark.
