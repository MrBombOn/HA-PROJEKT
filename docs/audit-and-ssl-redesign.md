# Teljes repóaudit és kizárólagos önfelügyelt (SSL) újratervezés — 2026-ST-02

**Projekt:** 2026-ST-02 — *Hálózati anomáliák felismerése önfelügyelt gépi tanulással*  
**Hallgató:** Horváth Ádám (DJLZI4)  
**Témavezető (projektbrief szerint):** Tamás STORCZ  
**Állapot:** Téma jóváhagyva · CIC-IDS2017 jóváhagyva · P1 leadva (2026-10-21, megőrizve) · P2 előkészítve (2026-12-02 reggelre)

---

## 1. Repóaudit (a `main` ág kiinduló állapota ellen)

A kiinduló `main` ág (commit `be049de`) öt fájlt tartalmazott: `.gitignore`, `README.md`, `00-project/application/round-2/2026-ST-02.md`, `00-project/02-specification.md` és `00-project/03-presentation-1.md`.

### 1.1 Felfedezett eltérések és hiányosságok

| Terület / fájl | Kiinduló állapot a `main`-en | Probléma az új döntésekkel | Újratervezési lépés |
| --- | --- | --- | --- |
| **Detektori paradigma** (`02-specification.md`, `03-presentation-1.md`) | Isolation Forest mint aktív baseline + Autoencoder/SSL (és OCSVM/PCA említés) | A végleges szakmai döntés szerint **nincs** Isolation Forest vagy klasszikus felügyelet nélküli modell aktív detektorként; **kizárólag önfelügyelt tanulás (SSL)** engedélyezett | Átállás két eltérő SSL-paradigmára (**Masked DAE** + **NeuTraL AD**); `03-presentation-1.md` történeti megőrzése, `03-presentation-1-revised.md` és frissített `02-specification.md` létrehozása |
| **Adathalmaz státusz** (`02-specification.md` BR-12, §11) | CIC-IDS2017 „témavezetővel validálandó” | A CIC-IDS2017 jóváhagyva primer benchmarkként | Státusz lezárása jóváhagyottként; az Engelen et al. (2021) és Liu et al. (2022) által feltárt CIC-hibák beépítése a protokollba |
| **Hiányzó dokumentumok** (`README.md`, `02-specification.md`) | Hivatkozik `00-project/01-project-outline.md`-re és ADR-ekre, amelyek nem voltak a repóban | Törött belső hivatkozások és hiányzó formális projektvázlat / ADR-nyilvántartás | `00-project/01-project-outline.md`, `docs/decisions/ADR-001..005.md` és `00-project/05-project-2-roadmap.md` létrehozása |
| **Prezentáció 2** | Hiányzott | A 2026-12-02 reggeli védésre kötelező technikai javaslat | PowerMD-kompatibilis `00-project/04-presentation-2.md` elkészítése telefonos `@note` jegyzetekkel |
| **Helyi / gép-specifikus nyomok** (`02-specification.md` §9) | Személyes munkaállomásra, „helyi Decision Log”-ra és nyitott Trello URL-re mutató szöveg | Helyi munkaállomás-hivatkozás és elavult Trello-utalás nem való publikus repóba | Minden lokális nyom törölve; GitHub Projects mint feladatkövetés |
| **Hallgatói felkészülés** | Nem volt publikus, strukturált tananyag a repóban | A védésen (P1-revised + P2) a felolvasás tiltott, az SSL-mélységet szóban védeni kell | Teljes magyar `learning/` csomag (elmélet, protokoll, stack, fogalomtár, 30 kérdéses védési bank) |

> **Történeti integritási szabály:** A 2026-10-21-én bemutatott [`00-project/03-presentation-1.md`](../00-project/03-presentation-1.md) és a [`00-project/application/round-2/2026-ST-02.md`](../00-project/application/round-2/2026-ST-02.md) eredeti formájában megmarad történeti rekordként.

---

## 2. Tudományos szakirodalmi megalapozás (ellenőrzött hivatkozások)

Az áttekintett szakirodalom alapján három alaptézis határozza meg a tervezést:

1. **A táblázatos (non-sequential tabular) SSL sajátossága:** Képek és szövegek esetén természetes a térbeli/szekvenciális szomszédság, míg hálózati flow-táblázatokban az oszlopok heterogének és nincs rögzített térbeli rend (Wang et al., 2024, arXiv:2402.01204; Grinsztajn et al., NeurIPS 2022). Ezért az önfelügyelt előfeladat (*pretext task*) kialakítása kritikus: a szakirodalom három fő családot különböztet meg — **prediktív/rekonstrukciós**, **kontrasztív** és **hibrid** SSL-t (Liu et al., IEEE TKDE 2023; Wang et al., 2024).
2. **Önfelügyelt módszerek hálózati anomáliadetektálásban:**
   - A **prediktív / rekonstrukciós** vonal (Vincent et al., ICML 2008; Sakurada & Yairi, 2014; VIME — Yoon et al., NeurIPS 2020) a maszkolt vagy zajosított bemenet helyreállításából tanulja a normál forgalmi sokaságot (*manifold*), és a rekonstrukciós hibát használja pontszámként.
   - A **kontrasztív / transzformációs** vonal (SCARF — Bahri et al., ICLR 2022; NeuTraL AD — Qiu et al., ICML 2021; CLAN — Wilkie et al., IEEE CSR 2025) a különböző nézetek (*views*) közötti szemantikai konzisztenciát maximalizálja. Kiemelendő a **NeuTraL AD** (Qiu et al., ICML 2021, arXiv:2103.16440), amely kifejezetten nem-képi (táblázatos és idősoros, köztük kiberbiztonsági) anomáliadetektálásra készült: kézzel kitalált augmentációk helyett *tanulható neurális transzformációkat* és *Determinisztikus Kontrasztív Veszteséget (DCL)* alkalmaz, amely egyben közvetlen anomáliapontszámként működik.
   - A 2024–2025-ös NIDS-áttekintések (DOI: `10.1145/3731867.3731894`; DOI: `10.1093/jigpal/jzaf020`) igazolják, hogy az autoencoder és a kontrasztív SSL egyaránt meghatározó irány, ugyanakkor a kézzel választott augmentációk és a nagy számítási igény nyitott kihívások.
3. **A CIC-IDS2017 ismert hibái és módszertani következményei:**
   - **Sharafaldin et al. (ICISSP 2018):** ~2,83 millió flow 5 nap alatt (hétfő tisztán `BENIGN`, kedd–péntek 14 támadáscsalád/osztály), 80+ CICFlowMeter jellemző.
   - **Engelen, Rimmer & Joosen (IEEE SPW 2021, DOI: `10.1109/SPW53761.2021.00009`) és Liu et al. (IEEE CNS 2022, DOI: `10.1109/CNS56114.2022.9947235`):** Kimutatták, hogy az eredeti CICFlowMeter az első TCP `FIN` csomagnál lezárta a flow-t („TCP appendices” — az adathalmaz >25%-a, egyes támadásosztályoknál ~50%-a tartalmatlan töredék), nem kezelte megfelelően az `RST` csomagokat, időablak- és flow-irányhibák miatt félrecímkézett mintákat eredményezett, és payload nélküli „Attempted” támadásokat is teljes támadásként jelölt. Hasonló javításra épül a LYCOS-IDS2017 is (ACM DOI: `10.1145/3486622.3493973`).
   - **Következmény a projektünkre:** Nem elég „betölteni egy CSV-t”; a protokollunk kötelezővé teszi a javított CIC-kiadás (Engelen et al., 2021/2022) preferálását (vagy a nyers MachineLearningCSV melletti szigorú minőségjelentést és verziórögzítést), a `NaN`/`Inf`/duplikátumok és `Flow ID`/IP/`Timestamp` szivárgó oszlopok eltávolítását.

---

## 3. SSL modellkiválasztás (nincs előre kihirdetett győztes)

### 3.1 Jelölt SSL-paradigmák összehasonlítása

| Jelölt módszer | SSL kategória | Pretext feladat | Anomáliapontszám | Illeszkedés a táblázatos CIC-flow adathoz | Döntés |
| --- | --- | --- | --- | --- | --- |
| **Masked Denoising Autoencoder (Masked DAE)** | Prediktív / rekonstrukciós SSL | Véletlen bináris maszk ($p$) + zaj/marginális csere után az eredeti normalizált flow rekonstrukciója (Vincent et al., 2008; Yoon et al., 2020) | Átlagos négyzetes rekonstrukciós hiba $\frac{1}{d}\sum_j (x_j - \hat{x}_j)^2$ (+ oszloponkénti reziduum FR-19-hez) | Kiváló; alacsony memóriaigény, közvetlen feature-szintű magyarázhatóság | **Fő modell A** |
| **NeuTraL AD** (Qiu et al., ICML 2021) | Tanulható transzformációs kontrasztív SSL | $K$ tanult neurális transzformáció ($T_1 \dots T_K$) és enkóder ($f_\phi$) közös tanítása Determinisztikus Kontrasztív Veszteséggel (DCL) | Közvetlenül a DCL-érték $S(x)$ (nincs negatív minibatch igény tesztidőben) | Kifejezetten táblázatos/kiberbiztonsági anomáliadetektálásra tervezve; nincs kézi augmentáció-tippelés | **Fő modell B** |
| **SCARF + látens scoring** (Bahri et al., ICLR 2022) | Példány-kontrasztív SSL (InfoNCE) | Véletlen részhalmaz-korrupció a normál marginális eloszlásból + InfoNCE előtanítás | Látens koszinusz/centrioid távolság vagy nézet-konzisztencia | Erős kontrasztív alternatíva, de az eredeti SCARF osztályozásra készült, a pontszámhoz külön scoring-fej kell | **Dokumentált SSL-tartalék** |
| **SubTab** (Uçar et al., NeurIPS 2021) | Hibrid (részhalmaz-rekonstrukció + kontrasztív) | Oszlop-részhalmazokból teljes sor rekonstrukciója + kollaboratív inferencia | Átlagolt subset rekonstrukciós hiba / látens konzisztencia | Ígéretes, de $K$ részhalmazra több encoder-futás kell, nagyobb CPU-költség | **Dokumentált SSL-bővítés** |
| **Packet/Graph Transformer SSL** (Koukoulis et al., 2025) | Szekvencia-/gráf-kontrasztív SSL | Nyers PCAP csomagsorozatok vagy IP-gráf élek kontrasztív tanulása | Látens távolság / kontrasztív veszteség | Nyers PCAP vagy host-gráf nélkül nem alkalmazható a táblázatos flow MVP-re | **Hatókörön kívül (jövőbeli irány)** |
| **Isolation Forest / OCSVM / PCA** | Klasszikus felügyelet nélküli / lineáris | Nincs önfelügyelt pretext feladat | Elválasztási úthossz / margó / lineáris projekciós hiba | Szándékosan **kizárva** a projekt kizárólagos SSL-döntése alapján | **Tiltott aktív modellként** |

### 3.2 Miért pont a Masked DAE és a NeuTraL AD párja? (Nincs előre kihirdetett győztes!)

A két választott módszer **módszertanilag független indukciós torzítást** képvisel az önfelügyelt tanuláson belül:
- A **Masked DAE** az **input-térben történő helyreállítást** kényszeríti ki: akkor ad alacsony pontszámot, ha a flow jellemzői közötti korrelációk visszanyerhetők egy szűk keresztmetszeten keresztül. Előnye a könnyű feature-reziduum alapú értelmezhetőség (FR-19), gyengéje a skálaérzékenység és az, hogy az adatsokaságon kívüli pontok rekonstrukciója elméletileg nem mindig korlátos (Šmídl et al., 2019).
- A **NeuTraL AD** az **embedding-térbeli szemantikai invarianciát** tanulja meg tanult transzformációkkal és DCL-lel: nem pixelt/oszlopot rekonstruál, hanem azt ellenőrzi, hogy az adott flow a tanult normál transzformációk alatt megőrzi-e a saját identitását a többi nézettel szemben. Előnye a közvetlen, determinisztikus anomáliapontszám és az input-skála torzítással szembeni robusztusság; gyengéje a $K$ transzformációs háló miatti több hiperparaméter ($\tau$, $K$, transzformáció típusa: additív vs multiplikatív).

**Tudományos semlegesség:** Nem hirdetünk előre győztest. A 2. félév egységes CIC-IDS2017 protokollja fogja megmutatni, melyik támadáscsaládon (pl. volumetrikus DoS/DDoS vs ritka Web/BruteForce/Infiltration) hogyan teljesít a két SSL-irány.

---

## 4. Adat- és értékelési protokoll (CIC-IDS2017 + Zero Leakage)

1. **Adatforrás és verzió:** CIC-IDS2017 (Sharafaldin et al., 2018), preferálva az Engelen et al. (2021/2022) által javított flow-kiadást; a nyers `MachineLearningCSV` összevetése és a konkrét verzió hash/fájllistájának naplózása kötelező.
2. **Szigorú szivárgásmentes előfeldolgozás:**
   - Oszlopnevek whitespace-tisztítása; `Flow ID`, `Source IP`, `Destination IP`, `Timestamp` (és opcionálisan `Source Port` ablációs vizsgálat) eltávolítása a modell bemenetéről — csak a split/csoportosítás ellenőrzésére használhatók.
   - `Inf` / `-Inf` konvertálása `NaN`-ná; szélsőséges/negatív időtartamok kezelése; duplikátumszabály naplózása; `NaN`-imputáció (medián) és kvantilis-clipping + skálázó (`RobustScaler` vagy `log1p + StandardScaler`) **kizárólag a `train_normal` (`BENIGN`) halmazon `fit`-elve**.
3. **Normal-only split és idő/nap-alapú szétválasztás:**
   - `train_normal`: kizárólag `BENIGN` flow-k (0 támadó sor — futásidejű assert, FR-07), elsődlegesen a hétfői (`Monday`) és időben elkülönített normál blokkokból, figyelmeztetéssel a napok közötti eloszláseltolódásra (*Monday vs Tue–Fri BENIGN shift*).
   - `val_normal`: különválasztott, kizárólag `BENIGN` validációs halmaz a küszöb kalibrálására és early stoppingra.
   - `test`: kevert (`BENIGN` + támadások) halmaz későbbi napokból / független időablakokból.
4. **Küszöbkalibrálás (ADR-004):**
   - A `val_normal` pontszámeloszlásán előre rögzített FPR-célok (pl. $0{,}5\%, 1\%, 2\%, 5\%$) mellett határozzuk meg a $\tau$ küszöböt. Alapértelmezett: $\text{FPR}_{\text{val}} = 1\%$. A `test` halmaz **soha** nem hangolja a küszöböt.
5. **Metrikák és Leave-One-Attack-Family-Out (LOAFO):**
   - Elsődleges metrikák: **PR-AUC** (osztályaránytalanság miatt elsődleges), **AUROC**, **TPR @ rögzített FPR** ($0{,}5\%, 1\%, 5\%$), **valós FPR a teszten**, betanítási/inferencia-idő és csúcsmemória. Accuracy nem elsődleges metrika.
   - **LOAFO (FR-15):** Legalább egy támadáscsalád teljesen kimarad minden fejlesztői finomhangolásból és hiperparaméter-választásból, és csak a végső általánosítási jelentésben szerepel.

---

## 5. Technológiai stack

| Réteg | Választás | Indoklás |
| --- | --- | --- |
| **Nyelv** | Python 3.11+ | PyTorch, adatfeldolgozás, Streamlit ökoszisztéma |
| **SSL keretrendszer** | **PyTorch** | Mindkét aktív modell (Masked DAE és NeuTraL AD) azonos PyTorch DataLoader-, seed- és eszközrétegen fut; az összehasonlítás teljesen fair |
| **Segédkönyvtár (`scikit-learn`)** | Kizárólag skálázás, split, metrikák (`roc_auc_score`, `average_precision_score`) | **Tilos** `IsolationForest`, `OneClassSVM`, `LocalOutlierFactor` vagy `PCA` használata aktív detektorként |
| **Adatkezelés** | `pandas` + `pyarrow` (Parquet köztes tárolás) | Reprodukálható, gyors oszlopos olvasás tisztított CIC-subseteken |
| **UI (2. féléves MVP)** | **Streamlit** | Lineáris munkafolyamat (`Dataset → Preprocess → Run/Compare → Alerts`); CLI + CSV/JSON export csak vésztartalék |
| **Minőségbiztosítás** | `pytest`, `ruff`, YAML konfiguráció | Kötelező normal-only és szivárgásmentes egységtesztek, tiszta kód |
| **Feladatkövetés** | **GitHub Projects** + Issues | Verziókövetéssel integrált munkaszervezés (nem Trello) |

---

## 6. Ellenőrzött hivatkozások jegyzéke

- Bahri, D., Jiang, H., Tay, Y., & Metzler, D. (2022). *SCARF: Self-Supervised Contrastive Learning using Random Feature Corruption.* ICLR 2022. https://arxiv.org/abs/2106.15147
- Engelen, G., Rimmer, V., & Joosen, W. (2021). *Troubleshooting an Intrusion Detection Dataset: the CICIDS2017 Case Study.* IEEE SPW, pp. 7–12. https://doi.org/10.1109/SPW53761.2021.00009
- Grinsztajn, L., Oyallon, E., & Varoquaux, G. (2022). *Why do tree-based models still outperform deep learning on typical tabular data?* NeurIPS 2022.
- Koukoulis, I., Syrigos, I., & Korakis, T. (2025). *Self-Supervised Transformer-based Contrastive Learning for Intrusion Detection Systems.* https://arxiv.org/abs/2505.08816
- Liu, L., Engelen, G., Lynar, T., Essam, D., & Joosen, W. (2022). *Error Prevalence in NIDS datasets: A Case Study on CIC-IDS-2017 and CSE-CIC-IDS-2018.* IEEE CNS, pp. 254–262. https://doi.org/10.1109/CNS56114.2022.9947235
- Liu, X., Zhang, F., Hou, Z., et al. (2023). *Self-supervised learning: Generative or contrastive.* IEEE TKDE, 35(1), 857–876.
- Qiu, C., Pfrommer, T., Kloft, M., Mandt, S., & Rudolph, M. (2021). *Neural Transformation Learning for Deep Anomaly Detection Beyond Images.* ICML 2021 (PMLR 139:8703–8714). https://arxiv.org/abs/2103.16440
- Sakurada, M., & Yairi, T. (2014). *Anomaly Detection Using Autoencoders with Nonlinear Dimensionality Reduction.* MLSDA, pp. 4–11. https://doi.org/10.1145/2689746.2689747
- Sharafaldin, I., Habibi Lashkari, A., & Ghorbani, A. A. (2018). *Toward Generating a New Intrusion Detection Dataset and Intrusion Traffic Characterization.* ICISSP 2018, pp. 108–116. https://doi.org/10.5220/0006639801080116
- Uçar, T., Hajiramezanali, E., & Edwards, L. (2021). *SubTab: Subsetting Features of Tabular Data for Self-Supervised Representation Learning.* NeurIPS 2021. https://arxiv.org/abs/2110.04361
- Vincent, P., Larochelle, H., Bengio, Y., & Manzagol, P.-A. (2008). *Extracting and composing robust features with denoising autoencoders.* ICML 2008, pp. 1096–1103. https://doi.org/10.1145/1390156.1390294
- Wang, W.-Y., Du, W., Xu, D., Wang, W., & Peng, W.-C. (2024). *A Survey on Self-Supervised Learning for Non-Sequential Tabular Data.* https://arxiv.org/abs/2402.01204
- Wilkie, J., Hindy, H., Tachtatzis, C., & Atkinson, R. (2025). *Contrastive Self-Supervised Network Intrusion Detection using Augmented Negative Pairs.* IEEE CSR 2025, pp. 206–213. https://arxiv.org/abs/2509.06550
- Yoon, J., Zhang, Y., Jordon, J., & van der Schaar, M. (2020). *VIME: Extending the Success of Self- and Semi-supervised Learning to Tabular Domain.* NeurIPS 2020, 33, 11033–11043.
