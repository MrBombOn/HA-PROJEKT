# Matematikai alapok numerikus mintapéldákkal (`mathematical-foundations.md`)

Ez a dokumentum a `2026-ST-02` projekt négy matematikai alappillérét mutatja be **kis, kézzel is ellenőrizhető számításos példákkal**, hogy a védésen ne csak képleteket idézz, hanem bármelyik képletet számszerűen is el tudd magyarázni.

---

## 1. Szivárgásmentes `RobustScaler` (`FR-08`) — Miért torzít a teljes adaton való `fit`?

A `RobustScaler` képlete egy $j$-edik oszlopra:

$$
x_{i,j}^{\text{scaled}} = \frac{x_{i,j} - \text{median}_j}{\text{IQR}_j}, \qquad \text{IQR}_j = Q_{0{,}75,j} - Q_{0{,}25,j}
$$

### Numerikus példa (`Flow Packets/s` oszlop)
Tegyük fel, hogy `train_normal` (5 normál flow): $[10, 12, 14, 16, 18]$ csomag/mp, míg `test` tartalmaz egy normál ($15$) és két DDoS-támadó ($1000, 2000$) flow-t.

- **Helyes (`fit` kizárólag `train_normal`-on):**
  - $\text{median} = 14$, $Q_{0{,}25} = 12$, $Q_{0{,}75} = 16 \implies \text{IQR} = 4$.
  - A teszt normál flow ($15$): $(15 - 14)/4 = +0{,}25$.
  - A teszt DDoS flow ($1000$): $(1000 - 14)/4 = +246{,}50$ → **hatalmas, egyértelmű eltérés!**
- **Hibás (`fit` a teljes 8 soros adaton: $[10, 12, 14, 15, 16, 18, 1000, 2000]$):**
  - $Q_{0{,}25} = 13{,}5$, $Q_{0{,}75} = 263{,}5 \implies \text{IQR} = 250{,}0$ (a DDoS extrém értékei szétfeszítették a skálát!).
  - A teszt DDoS flow ($1000$) így már csak $\approx +3{,}94$ értéket kap — a tesztadat beszivárgott a skálázóba és eltorzította a mértékegységet.

---

## 2. Modell A · Masked Denoising Autoencoder (MSE pontszám + Top-5 reziduum, `FR-19`)

Egy $d$ jellemzőjű normalizált flow vektor: $x \in \mathbb{R}^d$.
- **Tanításkor:** véletlen bináris maszk $m \sim \text{Bernoulli}(1-p)$ és kis zaj $\epsilon$: $\tilde{x} = m \odot x + \epsilon$, a háló a tiszta $x$-et becsli: $\hat{x} = D(E(\tilde{x}))$.
- **Tesztidőben (maszk nélkül, determinisztikusan):**

$$
\text{Score}_{\text{DAE}}(x) = \frac{1}{d} \sum_{j=1}^{d} (x_j - \hat{x}_j)^2, \qquad r_j(x) = (x_j - \hat{x}_j)^2
$$

### Numerikus példa ($d = 3$ jellemző: `[Duration, Fwd_Pkts, Bwd_Bytes]`)
Tegyük fel, hogy a betanított Masked DAE a tiszta bemenetekre az alábbi rekonstrukciót adja:

1. **Normál flow:** $x = [0{,}20,\ 0{,}10,\ -0{,}10]$, rekonstrukció $\hat{x} = [0{,}18,\ 0{,}12,\ -0{,}08]$.
   - Oszloponkénti reziduumok: $r = [(0{,}02)^2,\ (-0{,}02)^2,\ (-0{,}02)^2] = [0{,}0004,\ 0{,}0004,\ 0{,}0004]$.
   - Összpontszám: $\text{MSE} = \frac{0{,}0012}{3} = \mathbf{0{,}0004}$ (alacsony → normál).
2. **PortScan / SYN-flood jellegű anomália:** $x = [-0{,}50,\ 4{,}10,\ -0{,}90]$, rekonstrukció $\hat{x} = [0{,}10,\ 0{,}10,\ -0{,}70]$.
   - Oszloponkénti reziduumok:
     - `Duration`: $(-0{,}50 - 0{,}10)^2 = 0{,}36$
     - `Fwd_Pkts`: $(4{,}10 - 0{,}10)^2 = \mathbf{16{,}00}$ (1. helyezett eltérés!)
     - `Bwd_Bytes`: $(-0{,}90 - (-0{,}70))^2 = 0{,}04$
   - Összpontszám: $\text{MSE} = \frac{0{,}36 + 16{,}00 + 0{,}04}{3} = \mathbf{5{,}467}$ (nagyságrenddel magasabb!).
   - **Elemzői magyarázat (`FR-19`):** A UI rangsorolja a reziduumokat: #1 `Fwd_Pkts` (16,00), #2 `Duration` (0,36), #3 `Bwd_Bytes` (0,04).

---

## 3. Modell B · NeuTraL AD — Determinisztikus Kontrasztív Veszteség (DCL)

Qiu et al. (ICML 2021) szerint $K$ darab tanult transzformáció ($x_k = T_k(x)$) és közös enkóder $f_\phi$ esetén, $L_2$-normalizált embeddingekkel ($z_0 = \frac{f_\phi(x)}{\|f_\phi(x)\|}$, $z_k = \frac{f_\phi(x_k)}{\|f_\phi(x_k)\|}$) és $\tau > 0$ hőmérséklettel:

$$
h(x_a, x_b) = \exp\!\left(\frac{z_a^\top z_b}{\tau}\right), \qquad S(x) = -\sum_{k=1}^{K} \log \frac{h(x_k, x)}{h(x_k, x) + \sum_{l \neq k} h(x_k, x_l)}
$$

### Numerikus példa ($K = 3$ transzformáció, $\tau = 0{,}5$)

1. **Normál flow (erős invariancia: minden $z_k$ közel van $z_0$-hoz, de egymástól távol):**
   - Tegyük fel, hogy minden $k \in \{1,2,3\}$-re a koszinusz-hasonlóság: $z_k^\top z_0 = 0{,}9$, míg egymással $z_k^\top z_l = 0{,}0$ ($l \neq k$).
   - Pozitív tag: $h(x_k, x) = e^{0{,}9 / 0{,}5} = e^{1{,}8} \approx 6{,}05$.
   - Két másik nézet: $h(x_k, x_l) = e^{0{,}0 / 0{,}5} = 1{,}00$ (két tag összege $= 2{,}00$).
   - Egy $k$ hozzájárulása: $-\log\!\left(\frac{6{,}05}{6{,}05 + 2{,}00}\right) = -\log(0{,}7516) \approx 0{,}286$.
   - Teljes DCL-pontszám: $S(x_{\text{norm}}) = 3 \times 0{,}286 \approx \mathbf{0{,}857}$ (alacsony!).

2. **Anomális flow (a normálon tanult transzformációk „szétesnek” az idegen mintán):**
   - Tegyük fel, hogy a transzformált nézetek eltávolodnak $z_0$-tól ($z_k^\top z_0 = 0{,}1$) és összecsúsznak egymással ($z_k^\top z_l = 0{,}8$).
   - Pozitív tag: $h(x_k, x) = e^{0{,}1 / 0{,}5} = e^{0{,}2} \approx 1{,}22$.
   - Két másik nézet: $h(x_k, x_l) = e^{0{,}8 / 0{,}5} = e^{1{,}6} \approx 4{,}95$ (két tag összege $= 9{,}90$).
   - Egy $k$ hozzájárulása: $-\log\!\left(\frac{1{,}22}{1{,}22 + 9{,}90}\right) = -\log(0{,}1097) \approx 2{,}210$.
   - Teljes DCL-pontszám: $S(x_{\text{anom}}) = 3 \times 2{,}210 \approx \mathbf{6{,}630}$ (közel 8-szor magasabb!).

> **Védési tanulság:** Ugyanaz az $S(x)$ képlet tanításkor veszteségfüggvény, tesztidőben pedig közvetlen, determinisztikus, egyetlen soron kiszámítható anomáliapontszám — negatív minibatch nélkül!

---

## 4. `val_normal` FPR-küszöb (`ADR-004`) és az Accuracy-csapda

### A. Validációs küszöb numerikus példa ($\alpha = 0{,}05$, 20 db `val_normal` sor)
Tegyük fel, hogy 20 `val_normal` flow rendezett anomáliapontszáma:  
$[0{,}10, 0{,}12, \dots, 0{,}42, 0{,}45, \mathbf{0{,}51}, 0{,}68]$.
- A $1 - \alpha = 0{,}95$-ös kvantilis kb. $\tau = \mathbf{0{,}51}$.
- Ha a teszten egy új flow $0{,}85$-öt kap ($\ge 0{,}51$) → `ALERT`; ha $0{,}30$-at ($< 0{,}51$) → `NORMAL`.
- A projektben alapértelmezett validációs cél: **$\alpha = 1\%$** ($\tau = Q_{0{,}99}(S(\text{val\_normal}))$).

### B. Miért csalóka az Accuracy 1% támadási aránynál?
Tegyük fel, hogy `test` = **9 900 `BENIGN`** + **100 `ATTACK`** (összesen 10 000 flow):

| Modell | TP | FP | FN | TN | Accuracy | Precision | Recall (TPR) | FPR |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Haszontalan „minden normál” dummy** | 0 | 0 | 100 | 9 900 | **99,00%** | 0% (def. nincs) | **0,0%** | 0,0% |
| **Értelmes SSL modell (1% FPR célon)** | 82 | 99 | 18 | 9 801 | 98,83% | **45,3%** | **82,0%** | **1,0%** |

Látható: a haszontalan dummy modell **magasabb accuracy-t (99,00%)** ér el, mint a 82%-os találati arányú SSL-modell (98,83%)! Ezért tiltja az `ADR-004` az accuracy-alapú rangsorolást, és ezért használunk **PR-AUC**-t, **AUROC**-t és **TPR @ rögzített FPR**-t.
