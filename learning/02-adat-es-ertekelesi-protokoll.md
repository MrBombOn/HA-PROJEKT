# 02 — CIC-IDS2017 adathalmaz, hibakezelés és értékelési protokoll

## 1. A jóváhagyott benchmark: CIC-IDS2017 (`ADR-002`)

- **Jóváhagyási státusz:** A témavezető a **CIC-IDS2017** adathalmazt jóváhagyta. Az **Engelen et al. (2021/2022)** javított kiadás **szakmailag ajánlott**, de nem külön előjóváhagyott — használatát a 2. félév M1 fázisában a témavezetővel véglegesítjük.
- **Eredeti publikáció:** Sharafaldin, Habibi Lashkari & Ghorbani (ICISSP 2018).
- **Méret és szerkezet:** 5 nap (2017. július 3–7., hétfő–péntek), ~2,83 millió kétirányú flow, 80+ CICFlowMeter statisztikai jellemző.
- **Időbeli eloszlás:**
  - **Hétfő:** kizárólag `BENIGN` (normál háttérforgalom).
  - **Kedd–Péntek:** `BENIGN` + 14 támadásosztály (Brute Force: FTP/SSH-Patator; DoS/Heartbleed: Hulk, GoldenEye, Slowloris, Slowhttptest, Heartbleed; Web Attacks: Brute Force, XSS, SQL Injection; Infiltration; Botnet; DDoS; PortScan).

---

## 2. A CIC-IDS2017 ismert szakirodalmi hibái

**Engelen, Rimmer & Joosen (IEEE SPW 2021)** és **Liu et al. (IEEE CNS 2022)** feltárt hibái az eredeti `CICFlowMeter`-ben:
1. **„TCP appendices” (>25% az eredeti adathalmazban, egyes osztályoknál ~50%):** Az eredeti CICFlowMeter az **első** TCP `FIN` csomagnál lezárta a flow-t; a fennmaradó 1–2 `ACK`/`FIN` csomag külön töredék-flow-ként örökölte a támadócímkét. *(Irodalmi tény, nem saját mérés!)*
2. **Figyelmen kívül hagyott `RST` és hibás flow-irány:** Timeout után felcserélődhetett a forrás/cél irány.
3. **Payload nélküli támadási kísérletek (`Attempted`):** A javított Engelen-kiadás külön jelöli a tényleges payload nélküli kísérleteket.
4. **Technikai CSV-szennyeződések:** Vezető szóközök a fejlécekben (`' Destination Port'`, `' Label'`), `Infinity` és `NaN` értékek nulla `Flow Duration` mellett, duplikátumok.

**Hogyan kezeljük (`ADR-002`)?**
- Az **Engelen et al. (2021/2022) javított kiadás** ajánlott; eredeti CSV esetén kötelező a verzió, hash és automatikus minőségjelentés naplózása (`FR-02`).

---

## 3. Adatszivárgás (*Data Leakage*) elleni 5 aranyszabály

1. **Metaadat- és címke-eltávolítás (`BR-02`):** `Flow ID`, `Source IP`, `Destination IP`, `Timestamp` és a címkeoszlop **soha** nem kerülhet a feature-mátrixba.
2. **Normal-only edzés és validáció (`FR-07`):** Mind a `train_normal`, mind a `val_normal` halmazban a támadók száma kötelezően `0` (`assert`).
3. **Idő- és nap-tudatos split (`BR-04`):** Nem keverjük össze vakon az összes nap sorait; időrendi/napi blokkokat használunk. A hétfői és kedd–pénteki `BENIGN` közti eloszláseltolódást (*distribution shift*) a 2. félév M2-ben mérjük.
4. **Skálázó és imputáló szigetelés (`FR-08`):** Medián-imputálás, kvantilis-clipping és `RobustScaler` `.fit()` **kizárólag `train_normal`-on**; `val_normal` és `test` csak `.transform()`.
5. **Küszöb-szigetelés (`ADR-004`):** A `test` halmazon tilos a $\gamma$ küszöböt vagy hiperparamétert hangolni.

---

## 4. Validációs $\gamma$ küszöbkalibrálás (`ADR-004`)

> **Jelölés:** A döntési küszöb jele **$\gamma$** (soha nem $\tau$, mert $\tau$ a NeuTraL AD hőmérséklete!).

1. A `train_normal`-tól független `val_normal` (`BENIGN`) halmazon kiszámítjuk a modell pontszámait.
2. Előre rögzített validációs cél-FPR rácsot vizsgálunk: $\alpha \in \{0{,}5\%, 1\%, 2\%, 5\%\}$.
3. Alapértelmezett szabály ($\alpha = 1\%$): $\gamma = Q_{1-\alpha}(S(\text{val\_normal}))$, riasztás ha $S(x) \ge \gamma$.
4. **Kritikus megkülönböztetés:**
   - **Validációs cél-FPR ($\alpha$)** vs. **megfigyelt teszt FPR ($\text{FPR}_{\text{test}}(\gamma)$):** drift miatt a kettő eltérhet, ezért mindkettőt külön jelentjük!
   - **Validációs küszöbnél mért TPR ($\text{TPR}_{\text{test}}(\gamma)$)** vs. **ROC-görbéről olvasott $\text{TPR}@\text{FPR}=\alpha$:** az előbbi a valós kalibrált küszöb teljesítménye, az utóbbi a küszöb-eltolódástól független rangsorolási képesség.

---

## 5. Miért Average Precision (AP) és TPR@FPR az Accuracy helyett? + LOAFO

- **Accuracy-csapda:** 1% támadási aránynál a „minden normál” dummy modell 99,00% accuracy-t kap 0% találattal.
- **Average Precision (AP — elsődleges) vs. Trapezoid PR-AUC:** Davis & Goadrich (ICML 2006) megmutatta, hogy a lineáris interpoláció a PR-térben torzíthat; a `sklearn.metrics.average_precision_score` (lépcsős összeg) és a `auc(recall, precision)` (trapezoid) **eltérő képletű és eltérő számot ad**, ezért **AP az elsődleges**, a trapezoid PR-AUC-t külön oszlopban riportáljuk (`learning/mathematical-foundations.md` 6. példa).
- **AUROC:** Küszöbfüggetlen rangsorolási mutató (kiegészítés AP mellé).
- **LOAFO (*Leave-One-Attack-Family-Out*, `FR-15`):** Egy teljes támadáscsalád kimarad minden fejlesztői döntésből és hangolásból, és csak a végső teszten jelenik meg (*researcher overfitting* kizárása).
- **3 szigorúan külön kezelt eredménykategória (`BR-10`):** (1) Publikált szakirodalom · (2) Szintetikus POC (`poc/ssl_smoke.py`) · (3) Tervezett 2. féléves CIC-IDS2017 kísérletek (jelenleg nincs mért adat).
