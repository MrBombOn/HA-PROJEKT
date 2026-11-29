# Ellenőrzött irodalomjegyzék és forrás-adatlapok — References (`2026-ST-02`)

Minden alábbi hivatkozás valós, eredeti kiadói/konferenciai forrás alapján ellenőrzött. A publikációs státusz (**Peer-reviewed** vs **Preprint**) minden tételnél kifejezetten fel van tüntetve.

---

## Gyors áttekintő táblázat

| ID | Rövid hivatkozás | Megjelenési hely | Státusz | Azonosító | Szerep a projektben |
| --- | --- | --- | --- | --- | --- |
| **REF-01** | Sharafaldin et al. (2018) | ICISSP 2018 | **Peer-reviewed** | DOI: `10.5220/0006639801080116` | Primer adathalmaz (CIC-IDS2017) |
| **REF-02** | Engelen, Rimmer & Joosen (2021) | IEEE SPW 2021 | **Peer-reviewed** | DOI: `10.1109/SPW53761.2021.00009` | CIC-IDS2017 TCP FIN / címkehibák és ajánlott javított kiadás |
| **REF-03** | Liu et al. (2022) | IEEE CNS 2022 | **Peer-reviewed** | DOI: `10.1109/CNS56114.2022.9947235` | NIDS adathalmaz-hibák kiterjesztett vizsgálata |
| **REF-04** | Rosay et al. (2021) | ACM/IEEE (LYCOS-IDS2017) | **Peer-reviewed** | DOI: `10.1145/3486622.3493973` | CIC-IDS2017 független hibajavítási kontextus |
| **REF-05** | Vincent et al. (2008) | ICML 2008 | **Peer-reviewed** | DOI: `10.1145/1390156.1390294` | Denoising Autoencoder elméleti alapja (**Modell A**) |
| **REF-06** | Sakurada & Yairi (2014) | ACM MLSDA 2014 | **Peer-reviewed** | DOI: `10.1145/2689746.2689747` | Nemlineáris AE anomáliadetektálás alapja (**Modell A**) |
| **REF-07** | Yoon et al. (2020) — VIME | NeurIPS 2020 | **Peer-reviewed** | NeurIPS 33:11033–11043 | Táblázatos maszkolt SSL-rekonstrukció (**Modell A**) |
| **REF-08** | Qiu et al. (2021) — NeuTraL AD | ICML 2021 | **Peer-reviewed** | PMLR 139:8703–8714 · `arXiv:2103.16440` | **Fő modell B** (tanulható transzformációk + DCL) |
| **REF-09** | Bahri et al. (2022) — SCARF | ICLR 2022 | **Peer-reviewed** | `arXiv:2106.15147` | Dokumentált kontrasztív SSL-tartalék |
| **REF-10** | Uçar et al. (2021) — SubTab | NeurIPS 2021 | **Peer-reviewed** | `arXiv:2110.04361` | Dokumentált hibrid SSL-bővítés / tartalék |
| **REF-11** | Liu et al. (2023) | IEEE TKDE 2023 | **Peer-reviewed** | DOI: `10.1109/TKDE.2021.3090866` | SSL fő paradigmák (generatív vs kontrasztív) |
| **REF-12** | Grinsztajn et al. (2022) | NeurIPS 2022 | **Peer-reviewed** | `arXiv:2207.08815` | Táblázatos mélytanulás nehézségei (heterogén skála) |
| **REF-13** | Wilkie et al. (2025) — CLAN | IEEE CSR 2025 | **Peer-reviewed** | `arXiv:2509.06550` (IEEE CSR pp. 206–213) | Kontrasztív SSL hálózati IDS kontextus |
| **REF-14** | Wang et al. (2024) | arXiv (Survey) | **Preprint** | `arXiv:2402.01204` | Kiegészítő táblázatos SSL taxonómia |
| **REF-15** | Koukoulis et al. (2025) | arXiv | **Preprint** | `arXiv:2505.08816` | Jövőbeli irány: PCAP/Transformer SSL (hatókörön kívül) |
| **REF-16** | Yin et al. (2024) — **MCM** | ICLR 2024 | **Peer-reviewed** | OpenReview `lNZJyEDxy4` | Tanulható többmaszkos táblázatos SSL AD (**2. féléves bővítés/összevetés**) |
| **REF-17** | Thimonier et al. (2024) — **NPT-AD** | ICML 2024 | **Peer-reviewed** | PMLR 235 · `arXiv:2305.15121` | Táblázatos Masked Feature Transformer (ABA+ABD); számításigényes alternatíva |
| **REF-18** | Lu et al. (2025) — **MS-IDS** | Applied Soft Computing 2025 | **Peer-reviewed** | DOI: `10.1016/j.asoc.2025.113498` | Maszk-alapú önfelügyelt NIDS (2025-ös szakirodalmi összehasonlítás) |
| **REF-19** | Wang et al. (2023) — **RUIDS** | Computers & Security 2023 | **Peer-reviewed** | Computers & Security 128:103131 | Időbeli kontextusú maszkolt Transformer-SSL NIDS |
| **REF-20** | Ye et al. (2025) — **DRL** | ICLR 2025 | **Peer-reviewed** | ICLR 2025 Conference Paper | Ortogonális bázisú dekomponált reprezentációtanulás (TAD kitekintés) |
| **REF-21** | Guerra et al. (2025) — **GraphIDS** | NeurIPS 2025 | **Peer-reviewed** | `arXiv:2509.16625` (NeurIPS 2025) | Gráf + Transformer MAE NIDS (jövőbeli irány, hatókörön kívül) |
| **REF-22** | Davis & Goadrich (2006) | ICML 2006 | **Peer-reviewed** | DOI: `10.1145/1143844.1143874` | PR-görbe vs ROC, lineáris interpoláció torzítása (AP vs trapezoid PR-AUC) |

---

## Részletes forrás-adatlapok

### REF-01 — Sharafaldin, Habibi Lashkari & Ghorbani (2018)
- **Teljes hivatkozás:** Sharafaldin, I., Habibi Lashkari, A., & Ghorbani, A. A. (2018). *Toward Generating a New Intrusion Detection Dataset and Intrusion Traffic Characterization.* Proceedings of ICISSP 2018, pp. 108–116.
- **Státusz:** Peer-reviewed (konferenciacikk, ICISSP).
- **Azonosító / link:** https://doi.org/10.5220/0006639801080116
- **Fő módszer / eredmény:** Bemutatja a CIC-IDS2017 benchmarkot (~2,83M flow, 5 nap, 80+ CICFlowMeter jellemző, hétfői `BENIGN` + kedd–pénteki 14 támadásosztály).
- **Szerep a `2026-ST-02`-ben:** Témavezető által jóváhagyott primer adathalmaz alapforrása (`ADR-002`).
- **Korlátok:** Az eredeti CICFlowMeter export súlyos flow-lezárási és címkézési hibákat tartalmaz (lásd REF-02, REF-03).

### REF-02 — Engelen, Rimmer & Joosen (2021)
- **Teljes hivatkozás:** Engelen, G., Rimmer, V., & Joosen, W. (2021). *Troubleshooting an Intrusion Detection Dataset: the CICIDS2017 Case Study.* IEEE Security and Privacy Workshops (SPW), pp. 7–12.
- **Státusz:** Peer-reviewed (IEEE workshop).
- **Azonosító / link:** https://doi.org/10.1109/SPW53761.2021.00009
- **Fő módszer / eredmény:** Feltárja a CICFlowMeter korai TCP `FIN` lezárásából eredő >25% „TCP appendix” töredékeket, a hibás `RST`-kezelést és a félrecímkézett / `Attempted` támadásokat, és javított CIC-IDS2017 kiadást publikál.
- **Szerep a `2026-ST-02`-ben:** Indokolja az **ajánlott** javított CIC-kiadás vizsgálatát, a kötelező minőségjelentést és a szivárgó metaadatok tiltását (`ADR-002`). *(Megjegyzés: a témavezetői jóváhagyás a CIC-IDS2017-re szól; a javított Engelen-kiadás szakmailag ajánlott, nem külön előzetesen jóváhagyottként hivatkozva.)*
- **Korlátok:** A nyers PCAP újrafeldolgozása külső kiadáshoz kötött; a 2. félévben pontosan rögzíteni kell, melyik kiadást futtatjuk.

### REF-03 — Liu, Engelen, Lynar, Essam & Joosen (2022)
- **Teljes hivatkozás:** Liu, L., Engelen, G., Lynar, T., Essam, D., & Joosen, W. (2022). *Error Prevalence in NIDS datasets: A Case Study on CIC-IDS-2017 and CSE-CIC-IDS-2018.* IEEE Conference on Communications and Network Security (CNS), pp. 254–262.
- **Státusz:** Peer-reviewed (IEEE konferencia).
- **Azonosító / link:** https://doi.org/10.1109/CNS56114.2022.9947235
- **Fő módszer / eredmény:** Szisztematikusan számszerűsíti a flow-konstrukciós, irány- és címkézési hibák elterjedtségét a CIC-IDS2017 és CSE-CIC-IDS-2018 adathalmazokban.
- **Szerep a `2026-ST-02`-ben:** Megerősíti a CIC-IDS2017 adatminőségi kockázatait és a `BR-02` / `FR-02` követelményeket.
- **Korlátok:** Elsősorban felügyelt NIDS-értékeléseken vizsgálja a hibahatást, de a tanulságok normal-only SSL-re is közvetlenül érvényesek.

### REF-04 — Rosay et al. (2021) — LYCOS-IDS2017
- **Teljes hivatkozás:** Rosay, A., Carlier, F., Cheval, E., & Leroux, P. (2021). *From CIC-IDS2017 to LYCOS-IDS2017: A Corrected Dataset for Better Performance.* IEEE/WIC/ACM International Conference on Web Intelligence and Intelligent Agent Technology.
- **Státusz:** Peer-reviewed (ACM/IEEE konferencia).
- **Azonosító / link:** https://doi.org/10.1145/3486622.3493973
- **Fő módszer / eredmény:** Független flow-kinyerővel korrigálja a CIC-IDS2017 hibáit.
- **Szerep a `2026-ST-02`-ben:** Másodlagos szakirodalmi megerősítés a CIC-IDS2017 adatminőségi kockázataihoz (`ADR-002`).
- **Korlátok:** Eltérő jellemzőkészletet ad az eredeti CICFlowMeterhez képest; nálunk az Engelen-javított CIC kiadás az ajánlott referencia.

### REF-05 — Vincent, Larochelle, Bengio & Manzagol (2008)
- **Teljes hivatkozás:** Vincent, P., Larochelle, H., Bengio, Y., & Manzagol, P.-A. (2008). *Extracting and composing robust features with denoising autoencoders.* Proceedings of ICML 2008, pp. 1096–1103.
- **Státusz:** Peer-reviewed (ICML).
- **Azonosító / link:** https://doi.org/10.1145/1390156.1390294
- **Fő módszer / eredmény:** Bevezeti a Denoising Autoencoder (DAE) korrupció–rekonstrukció pretext elvét robusztus reprezentációk tanulásához.
- **Szerep a `2026-ST-02`-ben:** A **Modell A (Masked DAE)** elméleti alapja (`ADR-003`).
- **Korlátok:** Eredetileg képi/általános reprezentációtanulásra készült, nem kifejezetten kiegyensúlyozatlan hálózati flow-kra.

### REF-06 — Sakurada & Yairi (2014)
- **Teljes hivatkozás:** Sakurada, M., & Yairi, T. (2014). *Anomaly Detection Using Autoencoders with Nonlinear Dimensionality Reduction.* Proceedings of MLSDA 2014, pp. 4–11.
- **Státusz:** Peer-reviewed (ACM workshop).
- **Azonosító / link:** https://doi.org/10.1145/2689746.2689747
- **Fő módszer / eredmény:** Igazolja, hogy a nemlineáris autoencoder rekonstrukciós hibája felülmúlja a lineáris PCA-t összetett anomáliák detektálásában.
- **Szerep a `2026-ST-02`-ben:** Alátámasztja a rekonstrukciós hiba alapú anomáliapontozást (`Modell A`, `FR-11`, `FR-19`).
- **Korlátok:** Sima AE esetén túl nagy bottleneck mellett fennáll az identitás-másolás kockázata — ezért alkalmazunk maszkolást (Masked DAE).

### REF-07 — Yoon, Zhang, Jordon & van der Schaar (2020) — VIME
- **Teljes hivatkozás:** Yoon, J., Zhang, Y., Jordon, J., & van der Schaar, M. (2020). *VIME: Extending the Success of Self- and Semi-supervised Learning to Tabular Domain.* NeurIPS 2020, 33, pp. 11033–11043.
- **Státusz:** Peer-reviewed (NeurIPS).
- **Azonosító / link:** https://proceedings.neurips.cc/paper/2020/hash/7d97667a3e056acab9aaf653807b4a03-Abstract.html
- **Fő módszer / eredmény:** Táblázatos adatra szabott önfelügyelt keretrendszer: véletlen bináris maszk + marginális korrupció + maszk- és jellemző-visszaállítás.
- **Szerep a `2026-ST-02`-ben:** A **Modell A (Masked DAE)** táblázatos maszkolási pretext feladatának közvetlen szakirodalmi alapja.
- **Korlátok:** A teljes VIME félig-felügyelt osztályozási ággal is rendelkezik; mi kizárólag az önfelügyelt normal-only rekonstrukciós elvet használjuk.

### REF-08 — Qiu, Pfrommer, Kloft, Mandt & Rudolph (2021) — NeuTraL AD
- **Teljes hivatkozás:** Qiu, C., Pfrommer, T., Kloft, M., Mandt, S., & Rudolph, M. (2021). *Neural Transformation Learning for Deep Anomaly Detection Beyond Images.* Proceedings of ICML 2021 (PMLR 139:8703–8714).
- **Státusz:** Peer-reviewed (ICML).
- **Azonosító / link:** https://arxiv.org/abs/2103.16440 · PMLR 139:8703–8714
- **Fő módszer / eredmény:** Bevezeti a $K$ tanulható neurális transzformációra ($T_1 \dots T_K$) és a Determinisztikus Kontrasztív Veszteségre (DCL) épülő anomáliadetektálást kifejezetten nem-képi (táblázatos, kiberbiztonsági, idősoros) adatokra.
- **Szerep a `2026-ST-02`-ben:** A **Modell B (NeuTraL AD)** közvetlen architektúrája és pontozófüggvénye (`ADR-003`).
- **Korlátok:** Több hiperparaméter ($K$, hőmérséklet $\tau$, transzformáció típusa) és közvetlen feature-szintű reziduum nélküli globális pontszám.

### REF-09 — Bahri, Jiang, Tay & Metzler (2022) — SCARF
- **Teljes hivatkozás:** Bahri, D., Jiang, H., Tay, Y., & Metzler, D. (2022). *SCARF: Self-Supervised Contrastive Learning using Random Feature Corruption.* ICLR 2022.
- **Státusz:** Peer-reviewed (ICLR).
- **Azonosító / link:** https://arxiv.org/abs/2106.15147
- **Fő módszer / eredmény:** Táblázatos kontrasztív SSL: a bemeneti jellemzők egy részét a marginális eloszlásból véletlenül helyettesíti, majd InfoNCE veszteséggel tanít enkódert.
- **Szerep a `2026-ST-02`-ben:** Dokumentált **SSL-only tartalék** (`ADR-003`), ha a 2. félévben a NeuTraL AD erőforrás-okokból cserére szorulna.
- **Korlátok:** Eredetileg downstream osztályozásra készült; anomáliapontozáshoz külön látens távolság/centroid scoring-fejet igényel.

### REF-10 — Uçar, Hajiramezanali & Edwards (2021) — SubTab
- **Teljes hivatkozás:** Uçar, T., Hajiramezanali, E., & Edwards, L. (2021). *SubTab: Subsetting Features of Tabular Data for Self-Supervised Representation Learning.* NeurIPS 2021.
- **Státusz:** Peer-reviewed (NeurIPS).
- **Azonosító / link:** https://arxiv.org/abs/2110.04361
- **Fő módszer / eredmény:** Táblázatos sorokat több átfedő oszloprészhalmazra bontva többnézetes rekonstrukcióval és kontrasztív/távolság-alapú veszteséggel tanul reprezentációt.
- **Szerep a `2026-ST-02`-ben:** Dokumentált hibrid SSL-bővítési / tartaléki irány (`ADR-003`).
- **Korlátok:** Több részhalmaz párhuzamos enkódolása miatt nagyobb CPU-időigény.

### REF-11 — Liu et al. (2023)
- **Teljes hivatkozás:** Liu, X., Zhang, F., Hou, Z., Mian, L., Wang, Z., Zhang, J., & Tang, J. (2023). *Self-supervised learning: Generative or contrastive.* IEEE Transactions on Knowledge and Data Engineering (TKDE), 35(1), pp. 857–876.
- **Státusz:** Peer-reviewed (IEEE folyóirat).
- **Azonosító / link:** https://doi.org/10.1109/TKDE.2021.3090866
- **Fő módszer / eredmény:** Átfogó elméleti összehasonlítás a generatív/rekonstrukciós és kontrasztív SSL paradigmák között.
- **Szerep a `2026-ST-02`-ben:** Elméleti alap a két eltérő indukciós torzítású SSL-modell (Masked DAE vs NeuTraL AD) összevetéséhez.
- **Korlátok:** Főként képi, szöveges és gráf-példákra épít; a táblázatos szempontot REF-07..10, REF-14 és REF-16..20 egészíti ki.

### REF-12 — Grinsztajn, Oyallon & Varoquaux (2022)
- **Teljes hivatkozás:** Grinsztajn, L., Oyallon, E., & Varoquaux, G. (2022). *Why do tree-based models still outperform deep learning on typical tabular data?* NeurIPS 2022 (Datasets and Benchmarks Track).
- **Státusz:** Peer-reviewed (NeurIPS).
- **Azonosító / link:** https://arxiv.org/abs/2207.08815
- **Fő módszer / eredmény:** Empirikusan elemzi a táblázatos mélytanulás érzékenységét a nem informáló oszlopokra, ferde eloszlásokra és skálázásra.
- **Szerep a `2026-ST-02`-ben:** Indokolja a gondos skálázást (`RobustScaler` / `log1p`), a zajos metaadatok kizárását, valamint a tudományos szerénységet.
- **Korlátok:** Felügyelt táblázatos benchmarkokra fókuszál, nem normal-only SSL anomáliadetektálásra.

### REF-13 — Wilkie, Hindy, Tachtatzis & Atkinson (2025) — CLAN
- **Teljes hivatkozás:** Wilkie, J., Hindy, H., Tachtatzis, C., & Atkinson, R. (2025). *Contrastive Self-Supervised Network Intrusion Detection using Augmented Negative Pairs.* IEEE International Conference on Cyber Security and Resilience (CSR), pp. 206–213.
- **Státusz:** Peer-reviewed (IEEE konferencia, arXiv-másolattal).
- **Azonosító / link:** https://arxiv.org/abs/2509.06550
- **Fő módszer / eredmény:** Kontrasztív SSL-alapú hálózati behatolásdetektálás augmentált negatív párokkal.
- **Szerep a `2026-ST-02`-ben:** Friss NIDS-specifikus szakirodalmi kontextus a kontrasztív SSL aktualitásához.
- **Korlátok:** Kézzel tervezett negatív pár-augmentációkat igényel; nálunk a NeuTraL AD tanult transzformációi kerülik el a kézi augmentáció-tippelést.

### REF-14 — Wang, Du, Xu, Wang & Peng (2024)
- **Teljes hivatkozás:** Wang, W.-Y., Du, W., Xu, D., Wang, W., & Peng, W.-C. (2024). *A Survey on Self-Supervised Learning for Non-Sequential Tabular Data.* arXiv preprint.
- **Státusz:** **Preprint** (arXiv — nem lektorált folyóirat/konferencia).
- **Azonosító / link:** https://arxiv.org/abs/2402.01204
- **Fő módszer / eredmény:** A nem-szekvenciális táblázatos SSL-módszereket prediktív, kontrasztív és hibrid kategóriákba rendezi.
- **Szerep a `2026-ST-02`-ben:** Kiegészítő taxonómiai keret (a peer-reviewed REF-05..11 és REF-16..20 mellett).
- **Korlátok:** Preprint; ezért minden konkrét módszerválasztást peer-reviewed főművek támasztanak alá.

### REF-15 — Koukoulis, Syrigos & Korakis (2025)
- **Teljes hivatkozás:** Koukoulis, I., Syrigos, I., & Korakis, T. (2025). *Self-Supervised Transformer-based Contrastive Learning for Intrusion Detection Systems.* arXiv preprint.
- **Státusz:** **Preprint** (arXiv — nem lektorált folyóirat/konferencia).
- **Azonosító / link:** https://arxiv.org/abs/2505.08816
- **Fő módszer / eredmény:** Transformer-alapú kontrasztív SSL nyers csomagsorozatokon.
- **Szerep a `2026-ST-02`-ben:** Jövőbeli kutatási kitekintés (hatókörön kívüli nyers PCAP/szekvencia irány).
- **Korlátok:** Preprint; nyers csomagsorozatokra és nagyobb számítási kapacitásra épít.

### REF-16 — Yin, Qiao, Zhou, Wang & Yang (2024) — MCM
- **Teljes hivatkozás:** Yin, J., Qiao, Y., Zhou, Z., Wang, X., & Yang, J. (2024). *MCM: Masked Cell Modeling for Anomaly Detection in Tabular Data.* International Conference on Learning Representations (ICLR 2024).
- **Státusz:** Peer-reviewed (ICLR 2024 konferenciacikk).
- **Azonosító / link:** https://openreview.net/forum?id=lNZJyEDxy4 · kód: https://github.com/JXYin24/MCM
- **Fő módszer / eredmény:** One-class táblázatos anomáliadetektálásra $K$ tanulható, adatfüggő folytonos ($[0,1]$ szigmoid) maszkot generál ($M_1,\dots,M_K = G(X)$), diverzitás-veszteséggel kényszeríti ki a különböző jellemzőkorrelációk lefedését, és a $K$ maszkolt rekonstrukció átlagos hibáját használja anomáliapontszámként. 20 táblázatos benchmarkon erős AUC-PR eredményeket és feature/korreláció-szintű értelmezhetőséget mutat be.
- **Szerep a `2026-ST-02`-ben:** Legfontosabb modern maszkolt rekonstrukciós SSL referencia; azért nem cseréljük le rá a NeuTraL AD-t, mert akkor két maszkolás-rekonstrukciós variánst hasonlítanánk össze a két eltérő SSL-paradigma helyett. **Elsődleges 2. féléves SSL-bővítési / ablációs irány** a Masked DAE mellett (`ADR-003`).
- **Korlátok:** Több tanulható maszkgenerátor ($K$ db) és diverzitási súly ($\lambda$) további hiperparaméter-érzékenységet vezet be; saját CIC-IDS2017 kísérlet nélkül nem jelenthető ki fölénye.

### REF-17 — Thimonier, Popineau, Rimmel & Doan (2024) — NPT-AD
- **Teljes hivatkozás:** Thimonier, H., Popineau, F., Rimmel, A., & Doan, B.-L. (2024). *Beyond Individual Input for Deep Anomaly Detection on Tabular Data.* Proceedings of ICML 2024 (PMLR 235).
- **Státusz:** Peer-reviewed (ICML 2024).
- **Azonosító / link:** https://proceedings.mlr.press/v235/thimonier24a.html · https://arxiv.org/abs/2305.15121
- **Fő módszer / eredmény:** Non-Parametric Transformer (NPT) alapú maszkolt jellemző-rekonstrukció (Tabular Masked Feature Transformer), amely az oszlopok közötti (*Attention Between Attributes*, ABA) és a sorok közötti (*Attention Between Datapoints*, ABD) figyelmet váltakoztatja, és tesztidőben a referencia tanítóhalmazt is bevonja a rekonstrukcióba.
- **Szerep a `2026-ST-02`-ben:** A korszerű táblázatos Masked Feature Transformer irány képviselője az összehasonlító irodalomban (`docs/research-review.md`).
- **Korlátok:** A sorok közötti figyelem (ABD) kvadratikus/magas memória- és inferencia-költsége miatt több milliós CIC-IDS2017 flow-táblán hallgatói/MVP erőforrásokon nehezen skálázható, és a szerzők saját eredményei szerint is érzékeny $\ge 5\%$ szennyezettségre.

### REF-18 — Lu, Liu, Feng, Liu & Liu (2025) — MS-IDS
- **Teljes hivatkozás:** Lu, X., Liu, Y., Feng, F., Liu, Y., & Liu, Z. (2025). *Mask-based Self-supervised Network Intrusion Detection System.* Applied Soft Computing, 113498 (Published July 2025).
- **Státusz:** Peer-reviewed (Elsevier folyóiratcikk).
- **Azonosító / link:** https://doi.org/10.1016/j.asoc.2025.113498
- **Fő módszer / eredmény:** Kifejezetten hálózati behatolásdetektálásra tervezett maszk-alapú önfelügyelt reprezentációtanulási rendszer (MS-IDS), amely címkézett támadási minták nélkül tanul a normál hálózati forgalomból és az eltérések alapján azonosítja a behatolásokat.
- **Szerep a `2026-ST-02`-ben:** Közvetlen, 2025-ös NIDS-domain megerősítés arra, hogy a maszkolás-alapú önfelügyelt tanulás aktív és releváns kutatási irány hálózati forgalomra.
- **Korlátok:** A nyilvános reprodukálhatóság és a széles körű független benchmark-ellenőrzöttség még korlátozottabb, mint a kanonikus ICML/NeurIPS/ICLR alapműveknél (Masked DAE / VIME, NeuTraL AD, MCM), emellett ugyanabba a maszkolás-alapú családba tartozik, mint a Modell A.

### REF-19 — Wang, Jian, Tan, Wu & Huang (2023) — RUIDS
- **Teljes hivatkozás:** Wang, W., Jian, S., Tan, Y., Wu, Q., & Huang, C. (2023). *Robust unsupervised network intrusion detection with self-supervised masked context reconstruction.* Computers & Security, 128, 103131.
- **Státusz:** Peer-reviewed (Elsevier folyóiratcikk).
- **Azonosító / link:** https://jiansonglei.github.io/files/22RobustIDS.pdf
- **Fő módszer / eredmény:** Transformer-alapú önfelügyelt maszkolt kontextus-rekonstrukció (RUIDS), amely egymást követő hálózati események időbeli kontextusát és anomália-szennyezettséggel szembeni robusztusságát vizsgálja (többek között UNSW-NB15 és CICIDS-WED adaton).
- **Szerep a `2026-ST-02`-ben:** Támogatja a maszkolt rekonstrukciós NIDS-irányt, ugyanakkor megmutatja a szekvencia-ablakozás és a független táblázatos flow-pontozás közötti különbséget.
- **Korlátok:** Időbeli ablak-sorrendet feltételez (szekvencia-kontextus), ami nagyobb modellkomplexitást és érzékeny ablakméret-választást jelent a soronkénti flow MVP-hez képest.

### REF-20 — Ye, Zhao, Fan, Zhou, Guo & Chang (2025) — DRL
- **Teljes hivatkozás:** Ye, H., Zhao, H., Fan, W., Zhou, M., Guo, D., & Chang, Y. (2025). *DRL: Decomposed Representation Learning for Tabular Anomaly Detection.* International Conference on Learning Representations (ICLR 2025).
- **Státusz:** Peer-reviewed (ICLR 2025).
- **Azonosító / link:** https://proceedings.iclr.cc/paper_files/paper/2025/hash/3da45dddfc85d9c6e962ce95cff0d127-Abstract-Conference.html
- **Fő módszer / eredmény:** A normál minták látens reprezentációját adat- és tanításmentesen generált ortogonális bázisvektorok lineáris kombinációjává bontja fel a reprezentációs összefonódás (*entanglement*) csökkentésére.
- **Szerep a `2026-ST-02`-ben:** Friss 2025-ös táblázatos anomáliadetektálási kitekintés; mutatja, hogy a tisztán rekonstrukciós hálók összefonódási korlátai aktív kutatási téma.
- **Korlátok:** Új, specializált látens-dekompozíciós eljárás; az 1–2. féléves MVP-ben nem helyettesíti az értelmezhető Masked DAE vs kontrasztív NeuTraL AD alappárt.

### REF-21 — Guerra, Chapuis, Duc, Mozharovskyi & Nguyen (2025) — GraphIDS
- **Teljes hivatkozás:** Guerra, L., Chapuis, T., Duc, G., Mozharovskyi, P., & Nguyen, V.-T. (2025). *Self-Supervised Learning of Graph Representations for Network Intrusion Detection.* 39th Conference on Neural Information Processing Systems (NeurIPS 2025).
- **Státusz:** Peer-reviewed (NeurIPS 2025).
- **Azonosító / link:** https://arxiv.org/abs/2509.16625
- **Fő módszer / eredmény:** Induktív GNN-nel lokális hálózati topológiai embeddinget képez, majd 32 768 flow-s batch-eken futó Transformer maszkolt autoencoderrel (figyelem-maszkolással) rekonstruálja a normál kommunikációs mintákat.
- **Szerep a `2026-ST-02`-ben:** Jövőbeli (hatókörön kívüli) gráf+Transformer NIDS referencia.
- **Korlátok:** Kommunikációs gráfépítést és nagy GPU-kapacitást igényel (32k flow-s Transformer ablakok), továbbá IP-alapú topológiára épít, míg mi a szivárgás elkerülésére a táblázatos flow-jellemzőkre fókuszálunk (`BR-02`).

### REF-22 — Davis & Goadrich (2006)
- **Teljes hivatkozás:** Davis, J., & Goadrich, M. (2006). *The Relationship Between Precision-Recall and ROC Curves.* Proceedings of ICML 2006, pp. 233–240.
- **Státusz:** Peer-reviewed (ICML 2006).
- **Azonosító / link:** https://doi.org/10.1145/1143844.1143874
- **Fő módszer / eredmény:** Igazolja, hogy erősen kiegyensúlyozatlan adathalmazokon a Precision–Recall görbe informatívabb a ROC-nál, és a PR-térben a lineáris (trapezoid) interpoláció túlzottan optimista lehet az Average Precision (lépcsős összeg) becsléshez képest.
- **Szerep a `2026-ST-02`-ben:** Elméleti alapja az `ADR-004` metrikaválasztásának és az **Average Precision (AP)** vs **trapezoid PR-AUC** pontos megkülönböztetésének.
- **Korlátok:** Általános bináris osztályozási/rangsorolási elmélet; nem foglalkozik külön időbeli drift vagy küszöbkalibrálás kérdéseivel.
