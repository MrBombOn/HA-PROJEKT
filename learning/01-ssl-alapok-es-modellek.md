# 01 — Önfelügyelt tanulás (SSL) és a két választott modell

Ez a tananyag **kezdő → szakmai → matematikai** íven mutatja be az önfelügyelt tanulást és mindkét választott modellünket (**Masked DAE** és **NeuTraL AD**), mindkettőnél kitérve a 10 legfontosabb megértési pontra.

---

## 1. Alapfogalom: miben más az SSL, mint a felügyelt és a klasszikus felügyelet nélküli tanulás?

| Paradigma | Címke kell-e a tanításhoz? | Honnan jön a tanulójel? | Példa | Szerepe nálunk |
| --- | --- | --- | --- | --- |
| **Felügyelt (Supervised)** | Igen (`BENIGN` + támadások) | Emberi/előre rögzített osztálycímke | XGBoost, MLP osztályozó | **Tilos** tanításhoz (csak tesztméréshez van címke) |
| **Klasszikus felügyelet nélküli** | Nem | Geometriai/fa-alapú elválasztás vagy sűrűség | Isolation Forest, OCSVM, LOF, PCA | **Kizárva** (`ADR-003`, `BR-03`) |
| **Önfelügyelt (SSL)** | Nem (csak `BENIGN` adaton tanul) | **Maga az adat adja a feladatot (*pretext task*)** | **Masked DAE**, **NeuTraL AD**, MCM, SCARF | **Kizárólagos aktív irány** |

**1 mondatos szóbeli válasz:** *„Az önfelügyelt tanulás lényege, hogy támadáscímkék nélkül, magából a normál forgalmi adatból generálunk belső előfeladatot — kitakart oszlopok visszaépítését vagy tanult transzformációk megkülönböztetését —, és az ezen mért eltérésből számoljuk az anomáliapontszámot.”*

---

## 2. Miért vezettük ki az Isolation Forestet és a klasszikus modelleket?

1. **Módszertani tisztaság:** A téma címe *„Hálózati anomáliák felismerése önfelügyelt gépi tanulással”*. Egy fa-alapú klasszikus detektor és egy mély SSL-modell összekeverése helyett két valódi önfelügyelt paradigmát vetünk össze.
2. **Reprezentációtanulás:** A brief kifejezetten a normál forgalomból tanult **reprezentációt** kéri — az Isolation Forest nem tanul látens reprezentációt.
3. **Egységes kísérleti környezet:** Mindkét modellünk (**Masked DAE** és **NeuTraL AD**) tisztán **PyTorch**-ban fut, azonos előfeldolgozással, seeddel és `val_normal` $\gamma$ küszöbbel.

---

## 3. Modell A: Masked Denoising Autoencoder (Masked DAE) — 10 megértési pont

1. **Kezdő intuíció (analógia):** Mintha egy kitöltött táblázatból véletlenül letakarnánk 25% cellát, és arra tanítanánk a hálót, hogy a többi oszlopból (pl. csomagszám, időtartam, bájtarány) tippelje vissza a hiányzó számokat. Ha normál a forgalom, jól tippel; ha támadás, nagyot téved.
2. **Irodalmi háttér:** Vincent et al. (ICML 2008, Denoising Autoencoders), Sakurada & Yairi (2014), táblázatos maszkolás: VIME (Yoon et al., NeurIPS 2020); 2024–2025-ös rokonok: MCM (Yin et al., ICLR 2024), MS-IDS (Lu et al., 2025).
3. **Pretext feladat:** A normál flow-vektor $x \in \mathbb{R}^d$ oszlopaira bináris maszkot húzunk ($m_j \sim \text{Bernoulli}(p)$, ahol $m_j = 1$ jelenti a kitakart oszlopot) és kis Gauss-zajt adunk ($\epsilon \sim \mathcal{N}(0, \sigma^2 I)$): $\tilde{x} = (1 - m) \odot x + \epsilon$.
4. **Architektúra:** Szimmetrikus MLP enkóder ($E$, pl. $d \to 64 \to 32 \to 16$ bottleneck) és dekóder ($D$, $16 \to 32 \to 64 \to d$), `LayerNorm`/`ReLU` aktivációkkal.
5. **Tanítási célfüggvény:** Tiszta $x$ visszaépítése MSE-vel kizárólag `train_normal`-on:
   $$\mathcal{L}_{\text{DAE}}(x) = \frac{1}{d} \sum_{j=1}^{d} (x_j - \hat{x}_j)^2, \qquad \hat{x} = D(E(\tilde{x}))$$
6. **Tanítás vs. inferencia (kritikus különbség!):** Tanításkor van maszk és zaj; **tesztidőben nincs sem maszk, sem zaj** ($\hat{x} = D(E(x))$), így a pontszám 100%-ban determinisztikus.
7. **Anomáliapontszám és magyarázhatóság (`FR-19`):** $S_{\text{DAE}}(x) = \frac{1}{d}\sum_{j=1}^d (x_j - \hat{x}_j)^2$ (nagyobb = gyanúsabb), emellett az oszloponkénti reziduum $r_j(x) = (x_j - \hat{x}_j)^2$ közvetlenül megadja az elemzőnek a **top-5 eltérő jellemzőt**.
8. **Erősségei:** Stabil tanítás, alacsony CPU-költség, azonnali feature-szintű magyarázhatóság, könnyen reprodukálható.
9. **Gyengeségei és hibamódjai:** Skálaérzékeny (ezért kell `train_normal` `RobustScaler` + clipping), és túl tág bottleneck esetén a modell „átmásolhatja” a bemenetet (identitás-túlilleszkedés), így az anomáliát is alacsony hibával rekonstruálja.
10. **Kulcs hiperparaméterek és pozicionálás (vs. MCM / NPT-AD):** Maszkolási arány $p$ (pl. $0{,}15$–$0{,}30$), zajszórás $\sigma$, bottleneck-dimenzió. A 2024-es **MCM** (ICLR 2024) tanult maszkolási kiterjesztése dokumentált 2. félévi opcionális ablációs bővítés marad, míg az **NPT-AD** (ICML 2024) túlzott inferencia-költsége miatt esett ki.

---

## 4. Modell B: NeuTraL AD (Qiu et al., ICML 2021) — 10 megértési pont

1. **Kezdő intuíció (analógia):** Képeknél könnyű elforgatni egy fotót úgy, hogy a tartalma ne változzon, de egy 78 oszlopos hálózati flow-t nem tudunk kézzel „elforgatni”. A NeuTraL AD megtanul $K$ darab neurális „szemüveget” ($T_1 \dots T_K$), amelyeken át egy normál flow önmagához hasonlónak, egymástól viszont megkülönböztethetőnek tűnik. Egy idegen támadáson ezek a szemüvegek „szétesnek”.
2. **Irodalmi háttér:** Qiu et al. (ICML 2021, *Neural Transformation Learning for Deep Anomaly Detection Beyond Images*) — kifejezetten táblázatos és kiberbiztonsági (pl. KDD/Thyroid/Arrhythmia) anomáliadetektálásra tervezett, peer-reviewed SSL-módszer.
3. **Pretext feladat:** Egyetlen mintából $x$ előállítunk $K \ge 2$ tanult transzformált nézetet $x_k = T_k(x)$ (nem kézi augmentáció!), majd mindegyiket és az eredeti $x$-et is közös $f_\phi$ enkóderrel képezzük le.
4. **Architektúra:** $K$ darab könnyűsúlyú transzformációs háló $T_k: \mathbb{R}^d \to \mathbb{R}^d$ (pl. reziduális/multiplikatív MLP) + egyetlen közös $f_\phi: \mathbb{R}^d \to \mathbb{R}^{d_z}$ enkóder $L_2$-normalizált kimenettel.
5. **Tanítási célfüggvény — Determinisztikus Kontrasztív Veszteség (DCL):**
   Koszinusz-hasonlósággal $\mathrm{sim}(z, z') = \frac{z^\top z'}{\|z\|_2 \|z'\|_2}$, **$\tau > 0$ hőmérséklettel** és $h(x_a, x_b) = \exp(\mathrm{sim}(f_\phi(x_a), f_\phi(x_b)) / \tau)$ jelöléssel:
   $$\mathcal{L}_{\text{DCL}}(x) = -\sum_{k=1}^{K} \log \frac{h(x_k, x)}{h(x_k, x) + \sum_{l \neq k} h(x_k, x_l)}$$
   - **Számláló (húzóerő):** $T_k(x)$ maradjon közel az eredeti $x$-hez (szemantika-megőrzés).
   - **Nevező (taszítóerő):** $T_k(x)$ és $T_{l \neq k}(x)$ távolodjanak egymástól (megakadályozza a transzformációk összeomlását).
6. **Tanítás vs. inferencia:** Az enkóder és a $K$ transzformáció együtt tanul `train_normal`-on; tesztidőben a háló `eval()` módban egyetlen soron, **negatív minibatch nélkül**, 100%-ban determinisztikusan kiszámítja ugyanezt a képletet.
7. **Anomáliapontszám:** Közvetlenül $S_{\text{NeuTraL}}(x) = \mathcal{L}_{\text{DCL}}(x)$ (nagyobb = gyanúsabb). Külön utólagos scoring-fej (pl. k-NN) nem szükséges.
8. **Erősségei:** Nincs törékeny kézi flow-augmentáció; natív, elméletileg konzisztens anomáliapontszám; nemlineáris látens invarianciát tanul; valódi kontrasztot alkot a Masked DAE-val.
9. **Gyengeségei és hibamódjai:** Alapból csak globális pontszámot ad (nem közvetlen oszlopreziduumot — a UI ezt jelzi); érzékeny lehet a $\tau$ hőmérsékletre, a $K$ értékére és a túl kicsi/rosszul inicializált transzformációk összeomlására; finom 1-oszlopos pontanomáliáknál viselkedése eltérhet a DAE-tól.
10. **Kulcs hiperparaméterek és pozicionálás (vs. SCARF / DRL / GraphIDS):** $K \in \{4, 8, 12\}$ transzformáció, $\tau \in \{0{,}1, 0{,}2, 0{,}5\}$ hőmérséklet *(ne keverd a $\gamma$ döntési küszöbbel!)*, látens dimenzió $d_z$. A **SCARF** (ICLR 2022) osztályozásra készült és negatív minibatch-et igényel; a **GraphIDS** (NeurIPS 2025) IP-gráfot igényel; a **DRL** (ICLR 2025) szintén új transzformáció-rokon, de a NeuTraL AD az alapvető, stabil, közvetlenül implementálható táblázatos referencia.

---

## 5. Miért nincs előre kihirdetett győztes?

- **Masked DAE** az **input-térbeli rekonstrukcióra** támaszkodik (erős oszlopkorrelációs töréseknél + top-5 reziduum).
- **NeuTraL AD** a **látens transzformációs invarianciára** támaszkodik (erős nemlineáris sokaságoknál + közvetlen DCL score).
- **Tudományos állításunk:** A 2. félév egységes CIC-IDS2017 kísérletei döntik el támadáscsaládonként és LOAFO-n, melyik irány hol teljesít jobban — **mérés előtt soha nem hirdetünk győztest**.
