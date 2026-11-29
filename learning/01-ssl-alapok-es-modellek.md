# 01 — Önfelügyelt tanulás (SSL) és a két választott modell

## 1. Alapfogalom: miben más az SSL, mint a felügyelt és a klasszikus felügyelet nélküli tanulás?

| Paradigma | Címke kell-e a tanításhoz? | Honnan jön a tanulójel? | Példa | Szerepe nálunk |
| --- | --- | --- | --- | --- |
| **Felügyelt (Supervised)** | Igen (`BENIGN` + támadásosztályok) | Emberi/előre rögzített osztálycímke | XGBoost, MLP osztályozó | **Tilos** tanításhoz (csak tesztméréshez van címke) |
| **Klasszikus felügyelet nélküli** | Nem | Geometriai/fa-alapú elválasztás vagy sűrűség | Isolation Forest, OCSVM, LOF, PCA | **Kizárva** (`ADR-003`) |
| **Önfelügyelt (SSL)** | Nem (csak `BENIGN` adaton tanul) | **Maga az adat adja a feladatot (*pretext task*)** | **Masked DAE**, **NeuTraL AD**, SCARF, SubTab | **Kizárólagos aktív irány** |

**1 mondatos szóbeli válasz:** *„Az önfelügyelt tanulás lényege, hogy címkék nélkül, magából a normál forgalmi adatból generálunk egy belső feladatot — például kitakart oszlopok visszaépítését vagy tanult transzformációk megkülönböztetését —, és az ezen mért eltérésből számoljuk az anomáliapontszámot.”*

---

## 2. Miért vezettük ki az Isolation Forestet és a klasszikus modelleket?

1. **Módszertani tisztaság:** A téma címe *„Hálózati anomáliák felismerése önfelügyelt gépi tanulással”*. Ha egy fa-alapú klasszikus baseline-t (Isolation Forest) mérünk össze egy neurális hálóval, két teljesen eltérő szoftveres és matematikai világot keverünk.
2. **Reprezentációtanulás:** A brief kifejezetten a normál forgalomból tanult **reprezentációt** hangsúlyozza. Az Isolation Forest nem tanul látens reprezentációt, csak véletlen tengelyvágásokkal szeparál.
3. **Egységes kísérleti környezet:** Mindkét új modellünk (**Masked DAE** és **NeuTraL AD**) tisztán **PyTorch**-ban fut, ugyanazon a tenzoron, seed-kezeléssel és validációs folyamaton.

> **Mit mondj, ha az oktató rákérdez a korábbi P1-re?**  
> *„A 2026-10-21-i P1-ben még szerepelt az Isolation Forest kiindulási baseline-ként. A technikai mélyítés és a szakirodalmi audit során döntöttünk úgy, hogy módszertanilag tisztább és a projekt témájához hűbb, ha kizárólag önfelügyelt paradigmákat — egy prediktív és egy kontrasztív SSL-modellt — vetünk össze azonos PyTorch alapon.”*

---

## 3. Modell A: Masked Denoising Autoencoder (Masked DAE)

### Hogyan működik?
- **Irodalmi alap:** Vincent et al. (ICML 2008, Denoising Autoencoders), Sakurada & Yairi (2014), táblázatos maszkolás: VIME (Yoon et al., NeurIPS 2020).
- **Pretext feladat:** A normál (`train_normal`) flow-vektor $x \in \mathbb{R}^d$ bizonyos oszlopait véletlenszerű bináris maszkkal ($m_j \sim \text{Bernoulli}(p)$) kitakarjuk/korrumpáljuk ($\tilde{x}$), majd az enkóder–dekóder háló ($D(E(\tilde{x}))$) feladata az **eredeti, tiszta** $x$ vektor visszaállítása.
- **Miért nem elég egy sima (maszk nélküli) Autoencoder?** Egy sima AE túl nagy rejtett réteggel megtanulhatja „átmásolni” az identitásfüggvényt. A maszkolás rákényszeríti a modellt arra, hogy a **megmaradó flow-jellemzőkből következtesse ki a hiányzó oszlopokat** — vagyis valódi függőségi szerkezetet tanuljon.
- **Anomáliapontszám tesztidőben:** A tiszta teszt flow-t átküldjük a betanított hálón, és kiszámoljuk az átlagos négyzetes rekonstrukciós hibát:
  $$S_{\text{DAE}}(x) = \frac{1}{d} \sum_{j=1}^{d} (x_j - \hat{x}_j)^2$$
  Minél nagyobb a hiba, annál gyanúsabb a flow.
- **Különleges előny (`FR-19`):** Mivel oszloponként van $(x_j - \hat{x}_j)^2$ reziduumunk, meg tudjuk mutatni az elemzőnek a **top-5 legjobban eltérő jellemzőt** (pl. szokatlan csomaghossz-szórás vagy IAT).
- **Gyengéje:** Skálaérzékeny (ezért kötelező a `train_normal` skálázás + clipping), és előfordulhat, hogy olyan támadást is alacsony hibával rekonstruál, amely véletlenül a tanult lineáris altér közelébe esik.

---

## 4. Modell B: NeuTraL AD (Qiu et al., ICML 2021)

### Miért kellett új ötlet táblázatos adatra?
Képeknél könnyű kontrasztív nézeteket (*views*) csinálni: elforgatjuk vagy kivágjuk a képet, a macska macska marad. De hogyan „forgatsz el” egy 78 oszlopos hálózati flow-sort úgy, hogy a jelentése ne sérüljön? A **NeuTraL AD** (*Neural Transformation Learning for Deep Anomaly Detection Beyond Images*, Qiu et al., ICML 2021) megoldása: **nem tippeljük meg kézzel az augmentációt, hanem neurális hálókkal megtanítjuk!**

### Hogyan működik?
1. Van egy közös **enkóderünk** $f_\phi(x)$, amely a flow-t egy látens térbe képezi le.
2. Van $K$ darab **tanulható neurális transzformációnk** $T_1(x), \dots, T_K(x)$ (például kis MLP-k vagy tanult reziduális/multiplikatív maszkok).
3. A kettőt **együtt** tanítjuk a **Determinisztikus Kontrasztív Veszteséggel (DCL)** a `train_normal` halmazon:
   - **Számláló (húzóerő):** Minden transzformált nézet $T_k(x)$ reprezentációja legyen **közel** az eredeti $x$ reprezentációjához (koszinusz-hasonlóság alapján). Így a transzformációk nem teszik tönkre a szemantikai tartalmat.
   - **Nevező (taszítóerő):** A különböző transzformált nézetek $T_k(x)$ és $T_{l \neq k}(x)$ reprezentációi legyenek **egymástól távol**. Így a $K$ transzformáció nem olvad össze egyetlen triviális másolattá.
4. **Anomáliapontszám tesztidőben:** A DCL maga a determinisztikus anomáliapontszám:
   $$S_{\text{NeuTraL}}(x) = -\sum_{k=1}^{K} \log \frac{h(T_k(x), x)}{h(T_k(x), x) + \sum_{l \neq k} h(T_k(x), T_l(x))}$$
   Ha normál a flow, a tanult transzformációk alatt megőrzi az azonosságát → **alacsony $S(x)$**. Ha anomália, a transzformációk „szétesnek” az embedding térben → **magas $S(x)$**.

### Miben különbözik a SCARF-tól?
- A **SCARF** (Bahri et al., ICLR 2022) véletlenszerű oszlopcserét használ a marginális eloszlásból és más sorokat használ negatív mintának (InfoNCE). Eredetileg osztályozáshoz előtanításra készült, anomáliadetektáláshoz külön scoring lépés (pl. látens távolság) kell.
- A **NeuTraL AD** nem használ másik sorokat negatív mintaként a scoringhoz — **minden sor önmagával szemben értékelhető determinisztikusan**, és kifejezetten táblázatos/kiberbiztonsági anomáliadetektálásra tervezték!

---

## 5. Miért nincs előre kihirdetett győztes?

- **Masked DAE** az **input-térbeli rekonstrukcióra** támaszkodik → várhatóan érzékeny a korrelációs törésekre és a kiugró értéktartományokra, emellett közvetlen oszlop-reziduumot ad.
- **NeuTraL AD** a **látens transzformációs konzisztenciára** támaszkodik → várhatóan jobban kezeli a komplex nemlineáris sokaságokat és kevésbé érzékeny az egyes nagy varianciájú oszlopokra, viszont kevésbé magyarázható közvetlenül input-oszlopokkal, és a Qiu et al. (2021) / későbbi NIDS tanulmányok szerint is érzékeny lehet a finom pontanomáliákra vagy a $K, \tau$ hiperparaméterekre.
- **Tudományos állításunk:** A 2. félév egységes CIC-IDS2017 kísérletei döntik el támadáscsaládonként (DoS/DDoS vs Web vs BruteForce vs Infiltration), melyik irány erősebb.
