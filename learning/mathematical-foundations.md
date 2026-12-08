# Matematikai alapok numerikus mintapéldákkal (`mathematical-foundations.md`)

Ez a dokumentum a `2026-ST-02` projekt matematikai képleteit egységes, ütközésmentes jelölésrendszerrel és **Pythonban numerikusan ellenőrzött példákkal** mutatja be.

> **Prezentációs szabály:** A diák szándékosan kevés képletet tartalmaznak. A teljes Masked DAE / NeuTraL AD (`DCL`) képletek, a $\gamma$ küszöb és a metrikák (AP, PR-AUC, AUROC) ide és a [`presentation-2-training.md`](presentation-2-training.md) 5. szintjére kerültek.

---

## 0. Kanonikus jelöléstáblázat (egy szimbólum = egy jelentés)

| Szimbólum | Jelentés | Tartomány / megjegyzés |
| --- | --- | --- |
| $x \in \mathbb{R}^d$ | Normalizált flow feature-vektor ($d$ jellemző) | `train_normal`-on illesztett skálázó után |
| $p$ | Masked DAE maszkolási valószínűsége | $p \in (0, 1)$, pl. $p = 0{,}25$ |
| $m \in \{0, 1\}^d$ | Bináris maszk-indikátor ($m_j = 1$: maszkolt oszlop) | $m_j \sim \text{Bernoulli}(p)$ |
| $\epsilon \in \mathbb{R}^d$ | Additív Gauss-zaj Masked DAE tanításkor | $\epsilon \sim \mathcal{N}(0, \sigma^2 I)$, $\sigma \ge 0$ |
| $\tilde{x}$ | Korrumpált Masked DAE tanító bemenet | $\tilde{x} = (1 - m) \odot x + \epsilon$ |
| $\hat{x} = D(E(\cdot))$ | Masked DAE rekonstruált vektor | Tesztidőben tiszta $x$-ből: $\hat{x} = D(E(x))$ |
| $r_j(x)$ | Masked DAE $j$-edik jellemzőjének reziduuma | $r_j(x) = (x_j - \hat{x}_j)^2$ (`FR-19` top-5) |
| $K$ | NeuTraL AD tanulható transzformációinak száma | $K \ge 2$ egész szám |
| $T_k(\cdot), \; x_k$ | $k$-adik neurális transzformáció és nézet | $x_k = T_k(x)$, $k \in \{1,\dots,K\}$ |
| $f_\phi(\cdot)$ | NeuTraL AD közös enkódere | Látens embedding $z = f_\phi(x)$ |
| $\mathrm{sim}(z, z')$ | Koszinusz-hasonlóság | $\frac{z^\top z'}{\|z\|_2 \|z'\|_2} \in [-1, 1]$ |
| **$\tau$** | **NeuTraL AD hőmérséklet-paraméter** | **$\tau > 0$** *(SOHA nem a döntési küszöb!)* |
| $h(x_a, x_b)$ | Exponenciális hasonlóság (NeuTraL AD) | $h(x_a, x_b) = \exp\!\left(\mathrm{sim}(f_\phi(x_a), f_\phi(x_b)) / \tau\right)$ |
| $S(x)$ | Determinisztikus anomáliapontszám | Nagyobb = gyanúsabb ($S_{\text{DAE}}$ vagy $S_{\text{NeuTraL}}$) |
| $\alpha$ | Validációs cél-FPR (`val_normal`) | $\alpha \in (0, 1)$, alapértelmezett $\alpha = 0{,}01$ |
| **$\gamma$** | **Döntési küszöb (`val_normal` kvantilis)** | **$\gamma = Q_{1-\alpha}(S(\mathcal{D}_{\text{val\_normal}}))$**, riasztás ha $S(x) \ge \gamma$ |

---

## 1. Szivárgásmentes `RobustScaler` (`FR-08`) — Miért torzít a teljes adaton való `fit`?

A `RobustScaler` képlete a $j$-edik oszlopra:

$$
x_{i,j}^{\text{scaled}} = \frac{x_{i,j} - \text{median}_j}{\text{IQR}_j}, \qquad \text{IQR}_j = Q_{0{,}75,j} - Q_{0{,}25,j}
$$

### Ellenőrzött numerikus példa (`Flow Packets/s` oszlop)
Legyen `train_normal` = $[10, 12, 14, 16, 18]$, `test` pedig tartalmazzon egy normál ($15$) és két DDoS ($1000, 2000$) flow-t.

- **Helyes (`fit` kizárólag `train_normal`-on):**
  - $\text{median} = 14{,}0$, $Q_{0{,}25} = 12{,}0$, $Q_{0{,}75} = 16{,}0 \implies \text{IQR} = 4{,}0$.
  - Normál teszt flow ($15$): $(15 - 14)/4 = \mathbf{+0{,}25}$.
  - DDoS teszt flow ($1000$): $(1000 - 14)/4 = \mathbf{+246{,}50}$ → extrém, egyértelmű jel.
- **Hibás (`fit` az egyesített 8 soron: $[10, 12, 14, 15, 16, 18, 1000, 2000]$):**
  - $\text{median} = 15{,}5$, $Q_{0{,}25} = 13{,}5$, $Q_{0{,}75} = 263{,}5 \implies \text{IQR} = 250{,}0$.
  - Ugyanaz a DDoS flow ($1000$): $(1000 - 15{,}5)/250 = \mathbf{+3{,}938}$ → a tesztadat szétfeszítette a skálát (data leakage)!

---

## 2. Modell A · Masked Denoising Autoencoder (tanítás vs. inferencia)

- **Tanítás (`train_normal`-on):**
  1. $m_j \sim \text{Bernoulli}(p)$ ($m_j = 1$ jelenti a maszkolt oszlopot), $\epsilon \sim \mathcal{N}(0, \sigma^2 I)$.
  2. Korrumpált bemenet: $\tilde{x} = (1 - m) \odot x + \epsilon$.
  3. Rekonstrukció a tiszta célra: $\hat{x} = D(E(\tilde{x}))$, veszteség: $\mathcal{L}_{\text{DAE}}(x) = \frac{1}{d}\sum_{j=1}^{d}(x_j - \hat{x}_j)^2$.
- **Inferencia (tesztidőben, maszk és zaj NÉLKÜL, 100%-ban determinisztikusan):**

$$
\hat{x} = D(E(x)), \qquad S_{\text{DAE}}(x) = \frac{1}{d}\sum_{j=1}^{d} (x_j - \hat{x}_j)^2, \qquad r_j(x) = (x_j - \hat{x}_j)^2
$$

### Ellenőrzött numerikus példa ($d = 3$: `[Duration, Fwd_Pkts, Bwd_Bytes]`)
1. **Normál flow:** $x = [0{,}20,\ 0{,}10,\ -0{,}10]$, $\hat{x} = [0{,}18,\ 0{,}12,\ -0{,}08]$.
   - Reziduumok: $r = [0{,}0004,\ 0{,}0004,\ 0{,}0004]$.
   - Pontszám: $S_{\text{DAE}}(x) = \frac{0{,}0012}{3} = \mathbf{0{,}0004}$.
2. **Anomális flow:** $x = [-0{,}50,\ 4{,}10,\ -0{,}90]$, $\hat{x} = [0{,}10,\ 0{,}10,\ -0{,}70]$.
   - Reziduumok: `Duration` = $0{,}36$, `Fwd_Pkts` = $\mathbf{16{,}00}$, `Bwd_Bytes` = $0{,}04$.
   - Pontszám: $S_{\text{DAE}}(x) = \frac{0{,}36 + 16{,}00 + 0{,}04}{3} = \frac{16{,}40}{3} \approx \mathbf{5{,}4667}$.
   - **Elemzői magyarázat (`FR-19`):** Top eltérések: #1 `Fwd_Pkts` ($16{,}00$), #2 `Duration` ($0{,}36$), #3 `Bwd_Bytes` ($0{,}04$).

---

## 3. Modell B · NeuTraL AD — Determinisztikus Kontrasztív Veszteség (DCL)

Qiu et al. (ICML 2021) szerint $K \ge 2$ tanult transzformációval ($x_k = T_k(x)$), közös $f_\phi$ enkóderrel és $\tau > 0$ hőmérséklettel:

$$
\mathrm{sim}(z, z') = \frac{z^\top z'}{\|z\|_2 \|z'\|_2}, \qquad h(x_a, x_b) = \exp\!\left(\frac{\mathrm{sim}(f_\phi(x_a), f_\phi(x_b))}{\tau}\right)
$$

$$
\mathcal{L}_{\text{DCL}}(x) = S_{\text{NeuTraL}}(x) = -\sum_{k=1}^{K} \log \frac{h(x_k, x)}{h(x_k, x) + \sum_{l \neq k} h(x_k, x_l)}
$$

### Ellenőrzött numerikus példa ($K = 3$, $\tau = 0{,}5$)
1. **Normál flow** ($\mathrm{sim}(z_k, z_0) = 0{,}9$, $\mathrm{sim}(z_k, z_l) = 0{,}0$ minden $l \neq k$-ra):
   - $h(x_k, x) = e^{0{,}9 / 0{,}5} = e^{1{,}8} \approx 6{,}0496$, $h(x_k, x_l) = e^{0} = 1{,}0000$.
   - Arány: $\frac{6{,}0496}{6{,}0496 + 2 \times 1{,}0000} \approx 0{,}7515 \implies -\log(0{,}7515) \approx 0{,}2856$.
   - Teljes DCL: $S_{\text{NeuTraL}}(x_{\text{norm}}) = 3 \times 0{,}2856 \approx \mathbf{0{,}8569}$.
2. **Anomális flow** ($\mathrm{sim}(z_k, z_0) = 0{,}1$, $\mathrm{sim}(z_k, z_l) = 0{,}8$ minden $l \neq k$-ra):
   - $h(x_k, x) = e^{0{,}1 / 0{,}5} = e^{0{,}2} \approx 1{,}2214$, $h(x_k, x_l) = e^{0{,}8 / 0{,}5} = e^{1{,}6} \approx 4{,}9530$.
   - Arány: $\frac{1{,}2214}{1{,}2214 + 2 \times 4{,}9530} \approx 0{,}1098 \implies -\log(0{,}1098) \approx 2{,}2094$.
   - Teljes DCL: $S_{\text{NeuTraL}}(x_{\text{anom}}) = 3 \times 2{,}2094 \approx \mathbf{6{,}6282}$ (~7,7× magasabb!).

---

## 4. Validációs $\gamma$ küszöbkalibrálás (`ADR-004`)

Legyen $n = 21$ rendezett `val_normal` pontszám:  
$[0{,}05, 0{,}07, \dots, 0{,}45, \mathbf{0{,}51}, 0{,}68]$ (az utolsó két elem a $20.$ indexű $0{,}51$ és a $21.$ indexű $0{,}68$).
- Validációs cél-FPR: $\alpha = 0{,}05 \implies 1 - \alpha = 0{,}95$.
- Lineáris kvantilis pozíciója ($0$-alapú): $0{,}95 \times (21 - 1) = 19 \implies$ egzaktul a 20. rendezett érték: **$\gamma = \mathbf{0{,}51}$**.
- **Döntési szabály (inkluzív):** $\hat{y}(x) = \mathbb{I}[S(x) \ge \gamma]$. Tehát $S(x) = 0{,}51$ már `ALERT`.
- **Projekt alapértelmezése:** $\alpha = 0{,}01$ ($\gamma = Q_{0{,}99}(S(\mathcal{D}_{\text{val\_normal}}))$).
- **Fontos megkülönböztetés:** A validációs cél-FPR ($\alpha$) csak `val_normal`-on garantált; a `test` halmazon eloszláseltolódás miatt a **megfigyelt teszt FPR** ($\text{FPR}_{\text{test}}(\gamma)$) eltérhet $\alpha$-tól, ezért mindkettőt külön riportáljuk!

---

## 5. Az Accuracy-csapda (10 000 flow, 1% támadási arány)

Legyen `test` = **9 900 `BENIGN`** + **100 `ATTACK`**:

| Modell | TP | FP | FN | TN | Accuracy | Precision | Recall (TPR) | FPR |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Haszontalan „minden normál” dummy** | 0 | 0 | 100 | 9 900 | **99,00%** | nincs def. | **0,00%** | 0,00% |
| **Értelmes SSL modell (1% FPR mellett)** | 82 | 99 | 18 | 9 801 | 98,83% | **45,30%** | **82,00%** | **1,00%** |

A haszontalan modell **magasabb accuracy-t** kap (99,00% > 98,83%), miközben egyetlen támadást sem fog meg!

---

## 6. Average Precision (AP) vs. Trapezoid PR-AUC vs. AUROC (`Davis & Goadrich, ICML 2006`)

Miért nem szabad ugyanazon a néven riportálni a `sklearn.metrics.average_precision_score` és a `sklearn.metrics.auc(recall, precision)` értékeket?

### Ellenőrzött numerikus példa ($n = 4$)
Legyenek a valódi címkék $y = [0, 1, 0, 1]$ és a pontszámok $s = [0{,}1,\ 0{,}4,\ 0{,}6,\ 0{,}9]$.  
Csökkenő pontszám szerinti sorrend: $(0{,}9, y=1)$, $(0{,}6, y=0)$, $(0{,}4, y=1)$, $(0{,}1, y=0)$.

| Küszöb / lépés | TP | FP | Recall ($R_k$) | Precision ($P_k$) |
| --- | --- | --- | --- | --- |
| Start ($+\infty$) | 0 | 0 | $0{,}0$ | $1{,}0$ *(konvenció)* |
| $s \ge 0{,}9$ | 1 | 0 | $0{,}5$ | $1{,}0$ |
| $s \ge 0{,}6$ | 1 | 1 | $0{,}5$ | $0{,}5$ |
| $s \ge 0{,}4$ | 2 | 1 | $1{,}0$ | $2/3 \approx 0{,}6667$ |
| $s \ge 0{,}1$ | 2 | 2 | $1{,}0$ | $0{,}5$ |

- **Average Precision (AP — lépcsős összeg, elsődleges a projektben):**
  $$\text{AP} = \sum_k (R_k - R_{k-1}) P_k = (0{,}5 - 0{,}0)\cdot 1{,}0 + (1{,}0 - 0{,}5)\cdot \frac{2}{3} = \frac{1}{2} + \frac{1}{3} = \frac{5}{6} \approx \mathbf{0{,}8333}$$
- **Trapezoid PR-AUC (lineáris interpolációval, külön néven riportálva):**
  $$\text{PR-AUC}_{\text{trap}} = \frac{1{,}0 + 1{,}0}{2}\cdot(0{,}5 - 0{,}0) + \frac{0{,}5 + 2/3}{2}\cdot(1{,}0 - 0{,}5) = 0{,}5 + \frac{7}{24} = \frac{19}{24} \approx \mathbf{0{,}7917}$$
- **AUROC:** A 4 lehetséges $(y=1, y=0)$ párból 3 helyesen rendezett ($0{,}9>0{,}6$, $0{,}9>0{,}1$, $0{,}4>0{,}1$) és 1 hibás ($0{,}4<0{,}6$): $\text{AUROC} = \frac{3}{4} = \mathbf{0{,}7500}$.

> **Védési tanulság:** Ugyanazon a 4 mintán $\text{AP} = 0{,}8333 \neq \text{PR-AUC}_{\text{trap}} = 0{,}7917$. Davis & Goadrich (ICML 2006) igazolta, hogy a lineáris interpoláció a PR-térben torzíthat, ezért a projekt **elsődlegesként Average Precision (AP)-t** használ, és külön oszlopban tünteti fel a trapezoid PR-AUC-t.
