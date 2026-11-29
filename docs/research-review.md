# Tudományos szakirodalmi áttekintés és kibővített modell-összehasonlítás — Research Review (`2026-ST-02`)

Ez a dokumentum a `2026-ST-02` (*Hálózati anomáliák felismerése önfelügyelt gépi tanulással*) projekt módszertani megalapozását foglalja össze kizárólag eredeti kiadói forrásból ellenőrzött publikációk alapján, világosan elkülönítve a **lektorált (*peer-reviewed*)** munkákat és az **arXiv preprint** forrásokat. A részletes forrás-adatlapok a [`docs/references.md`](references.md) fájlban találhatók.

---

## 1. Táblázatos és NIDS önfelügyelt tanulás (SSL) taxonómiája

A képekhez és szövegekhez képest a hálózati flow-táblázatok **heterogén, nem szekvenciális oszlopokból** állnak (időtartam, bájtszámok, TCP-zászlók, inter-arrival statisztikák), gyakran erős jobbra ferdüléssel és nagy skálakülönbségekkel (Grinsztajn et al., NeurIPS 2022, *peer-reviewed*).

Az önfelügyelt reprezentációtanulás elméleti keretét Liu et al. (IEEE TKDE 2023, *peer-reviewed*), a nem-szekvenciális táblázatos SSL-t Wang et al. (arXiv:2402.01204, *preprint*, 2024) rendszerezi három fő ágra, kiegészítve a 2023–2025-ös táblázatos anomáliadetektálási és NIDS-specifikus áttörésekkel:

1. **Prediktív / maszkolt rekonstrukciós SSL:** A bemenet egy részének maszkolása vagy korrupciója után a modell a tiszta jellemzőket állítja helyre.
   - Alapművek: **Denoising Autoencoder** (Vincent et al., ICML 2008), nemlineáris AE anomáliadetektálás (Sakurada & Yairi, ACM MLSDA 2014), **VIME** (Yoon et al., NeurIPS 2020 — táblázatos maszk- és jellemző-visszaállítás).
   - 2023–2025-ös fejlemények: **MCM** (Yin et al., ICLR 2024 — $K$ tanulható szigmoid maszk + diverzitási veszteség), **NPT-AD** (Thimonier et al., ICML 2024 — Non-Parametric Transformer maszkolt jellemző-rekonstrukció ABA+ABD figyelemmel), **MS-IDS** (Lu et al., Applied Soft Computing 2025 — maszk-alapú önfelügyelt NIDS), **RUIDS** (Wang et al., Computers & Security 2023 — időbeli kontextusú maszkolt Transformer NIDS).
2. **Kontrasztív / transzformációs SSL:** Nézetek (*views*) látens reprezentációinak összhangját maximalizálja.
   - Táblázatos és NIDS példák: **NeuTraL AD** (Qiu et al., ICML 2021 — $K$ tanulható neurális transzformáció + Determinisztikus Kontrasztív Veszteség, kifejezetten táblázatos/kiberbiztonsági anomáliadetektálásra), **SCARF** (Bahri et al., ICLR 2022 — marginális jellemzőcsere + InfoNCE), **CLAN** (Wilkie et al., IEEE CSR 2025 — augmentált negatív párok NIDS-hez).
3. **Hibrid, dekomponált és gráf/szekvencia SSL:**
   - **SubTab** (Uçar et al., NeurIPS 2021 — oszloprészhalmazos rekonstrukció + kontrasztív/távolság cél), **DRL** (Ye et al., ICLR 2025 — ortogonális bázisú dekomponált látens reprezentáció), **GraphIDS** (Guerra et al., NeurIPS 2025 — GNN + Transformer MAE hálózati gráfokon), illetve nyers PCAP szekvencia-Transformer (Koukoulis et al., *preprint*, 2025).

---

## 2. Kilencszempontú összehasonlító mátrix (Aktív jelöltek vs. 2023–2025-ös SSL alternatívák)

> **Tudományos óvatosság (`BR-10`):** Az alábbi táblázat **architekturális, elméleti és megvalósíthatósági** összevetés a publikált eredeti cikkek alapján. **Nem jelent empirikus fölény-kijelentést** a CIC-IDS2017 adathalmazon — a valós teljesítményrangsort kizárólag a 2. félév egységes kísérletei dönthetik el.

| Módszer (Forrás, státusz) | 1. CIC-IDS2017 flow illeszkedés | 2. SSL célfüggvény | 3. Anomáliapontszám | 4. Számítási igény (CPU/GPU) | 5. Nem látott anomáliák (LOAFO elméleti) | 6. Reprodukálhatóság | 7. Tudományos alátámasztás | 8. 2. féléves MVP megvalósíthatóság | 9. Értelmezhetőség (`FR-19`) | Döntés |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Masked DAE** (REF-05..07, *peer-reviewed*) | **Magas** (közvetlenül táblázatos flow-vektorra) | Maszkolt + zajos bemenet MSE rekonstrukciója | Tiszta inferencia MSE $\frac{1}{d}\|x-\hat{x}\|_2^2$ | **Alacsony** (MLP, CPU-n is gyors) | Jó jellemző-korrelációs töréseknél; bottleneck-érzékeny | **Nagyon magas** (egyszerű, determinisztikus PyTorch) | Klasszikus ICML + NeurIPS (VIME) alap | **Kiváló** | **Közvetlen:** oszloponkénti reziduum $(x_j-\hat{x}_j)^2$ (top-5) | **AKTÍV · Modell A (megtartva)** |
| **NeuTraL AD** (REF-08, ICML 2021, *peer-reviewed*) | **Magas** (kifejezetten nem-képi, kiberbiztonsági AD-ra) | $K$ tanult transzformáció + DCL (hőmérséklet $\tau$) | Közvetlenül a DCL $S(x)$ (negatív batch nélkül) | **Közepes** ($K$ MLP transzformáció + enkóder) | Erős invariancia-sértésnél; nincs kézi augmentációs torzítás | **Magas** (kanonikus képlet, nyílt irodalom) | ICML 2021 (PMLR 139), széles független hivatkozottság | **Jó** | Alapból globális pontszám (érzékenység-analízist igényel) | **AKTÍV · Modell B (megtartva)** |
| **MCM** (REF-16, ICLR 2024, *peer-reviewed*) | **Magas** (one-class táblázatos AD) | $K$ tanulható szigmoid maszk + rekonstrukció + maszk-diverzitás | Átlagolt MSE a $K$ tanult maszkon | **Közepes** ($K$ maszkgenerátor + AE) | Ígéretes többkorrelációs lefedés (20 táblázatos adaton) | **Magas** (hivatalos GitHub kód: `JXYin24/MCM`) | ICLR 2024 *peer-reviewed* | **Jó**, de több hiperparaméter ($K$, diverzitás-súly) | **Magas** (maszk- és feature-szintű elemzés a cikkben) | **Dokumentált 2. féléves SSL-bővítés** (lásd 3. §) |
| **NPT-AD** (REF-17, ICML 2024, *peer-reviewed*) | Közepes (táblázatos, de nagy $N$-nél korlátozott) | Maszkolt jellemző-rekonstrukció Transformerrel (ABA + ABD) | Átlagolt maszkolt rekonstrukciós veszteség referencia-halmazzal | **Nagyon magas** (sorok közti ABD figyelem + referencia-készlet inferenciánál) | Erős korreláció + szomszédság, de $\ge 5\%$ szennyezettségre érzékeny | Közepes–magas (összetett Transformer/batching) | ICML 2024 *peer-reviewed* | **Gyenge** ~2,83M CIC-flow-n MVP erőforrással | Közepes (figyelemsúly + reziduum) | **Kizárva az MVP-ből (skálázási költség)** |
| **MS-IDS** (REF-18, Appl. Soft Comput. 2025, *peer-reviewed*) | **Magas** (kifejezetten NIDS flow-forgalomra) | Maszk-alapú önfelügyelt NIDS reprezentációtanulás | Rekonstrukciós / eltérés-alapú anomáliapontszám | Közepes | Ígéretes NIDS-specifikus irány | Közepes (friss 2025-ös cikk, kevesebb független replikáció) | 2025-ös *peer-reviewed* folyóiratcikk | Közepes (egyedi implementációs kockázat) | Közepes–magas (maszkolt jellemzők) | **Irodalmi referencia (Modell A családban)** |
| **RUIDS** (REF-19, Comput. & Secur. 2023, *peer-reviewed*) | Közepes–magas (időbeli flow-ablakokra épít) | Maszkolt időbeli kontextus-rekonstrukció (Transformer) | Kontextus-rekonstrukciós hiba | Közepes–magas (szekvencia Transformer) | Jó kontextuális/szennyezett forgalomra | Közepes | 2023-as *peer-reviewed* folyóiratcikk | Közepes (ablakméret- és sorrendfüggés) | Közepes | **Hatókörön kívüli szekvencia-irány** |
| **SCARF** (REF-09, ICLR 2022, *peer-reviewed*) | Magas (táblázatos) | Marginális feature-csere + InfoNCE | Külön látens centroid/távolság-fej kell (eredetileg osztályozáshoz) | Közepes (minibatch negatívok kellenek) | Kézi korrupciós aránytól és scoring-fejtől függ | Magas | ICLR 2022 *peer-reviewed* | Jó | Alacsony (globális embedding-távolság) | **Dokumentált SSL-tartalék** (`ADR-003`) |
| **SubTab** (REF-10, NeurIPS 2021, *peer-reviewed*) | Magas (táblázatos) | Részhalmaz-rekonstrukció + kontrasztív/távolság veszteség | Átlagolt subset rekonstrukció | Közepes–magas ($K$ részhalmaz enkódolása) | Jó többnézetes redundancia | Magas | NeurIPS 2021 *peer-reviewed* | Közepes | Közepes (részhalmaz-szintű) | **Dokumentált SSL-tartalék** (`ADR-003`) |
| **DRL** (REF-20, ICLR 2025, *peer-reviewed*) | Magas (táblázatos AD) | Ortogonális bázisú látens dekompozíció | Dekompozíciós / eltérési pontszám | Közepes | Új elméleti védelem összefonódás ellen | Közepes–magas (nagyon friss) | ICLR 2025 *peer-reviewed* | Közepes | Alacsony–közepes | **Kitekintés (2025-ös TAD irány)** |
| **GraphIDS** (REF-21, NeurIPS 2025, *peer-reviewed*) | Alacsony MVP-hez (IP-gráf + 32k flow ablak kell) | Induktív GNN + Transformer figyelem-maszkolt AE | Embedding négyzetes rekonstrukciós hiba | **Nagyon magas** (GNN + 32 768 flow-s Transformer batch) | Erős topológiai támadásoknál | Közepes–nehéz | NeurIPS 2025 *peer-reviewed* | **Nem megvalósítható** táblázatos/IP-mentes MVP-ben | Alacsony (embedding-tér) | **Hatókörön kívül (jövőbeli irány)** |

> **Klasszikus felügyelet nélküli detektorok (Isolation Forest, One-Class SVM, LOF, PCA, k-means):** A projekt kizárólagos SSL-irányelve (`ADR-003`, `BR-03`) alapján továbbra is **szigorúan kizárva** az aktív és tartalék modellkörből.

---

## 3. Miért tartjuk meg a Masked DAE + NeuTraL AD párost? (Erősített tudományos indoklás)

Az új 2023–2025-ös publikációk (MCM, NPT-AD, MS-IDS, RUIDS, DRL, GraphIDS) áttekintése **megerősíti** a **Masked DAE + NeuTraL AD** pár megtartását az 1. féléves technikai javaslatban és a 2. féléves alapkísérletben, négy objektív érv alapján:

1. **Valódi kétparadigmás kontraszt (nem két maszkolt rekonstrukció):** Ha a NeuTraL AD helyére az MCM-et vagy az MS-IDS-t tennénk, két egymáshoz közeli *maszkolt rekonstrukciós* modellt hasonlítanánk össze. A **Masked DAE** (input-térbeli maszkolt rekonstrukció) és a **NeuTraL AD** (látens térbeli, tanult transzformációs determinisztikus kontrasztív invariancia) viszont **két gyökeresen eltérő indukciós torzítást** mér ugyanazon a protokollon.
2. **Skálázhatóság és megvalósíthatóság CIC-IDS2017-en:** A táblázatos Masked Feature Transformerek (NPT-AD) a sorok közötti ABD figyelem miatt, a GraphIDS pedig a GNN + 32k flow-s ablakok és IP-topológia miatt (amely nálunk szivárgásvédelmi okból ki van zárva, `BR-02`) irreálisan nagy számítási/architekturális komplexitást jelentenének az MVP-ben.
3. **Kanonikus reprodukálhatóság és védhetőség:** Mind a Masked DAE (Vincent 2008 / VIME 2020), mind a NeuTraL AD (Qiu et al., ICML 2021) egzakt, kompakt matematikai képletekkel és determinisztikus, soronkénti (negatív minibatch nélküli) inferenciával bír — így hallgatói kutatási projektben megbízhatóan implementálható és matematikailag tisztán védhető.
4. **Tiszta 2. féléves bővítési út:** Az **MCM (ICLR 2024)** tanulható szigmoid többmaszkos megoldása közvetlen, szakmailag dokumentált **opcionális 2. féléves ablációs bővítés** a Masked DAE továbbfejlesztéseként (SCARF és SubTab mellett), előre kihirdetett győztes nélkül.

---

## 4. A CIC-IDS2017 benchmark kritikai irodalma és státusza

- **Jóváhagyott alapbenchmark (`ADR-002`):** A témavezető a **CIC-IDS2017** (Sharafaldin et al., ICISSP 2018, *peer-reviewed*) adathalmazt hagyta jóvá primer benchmarkként (~2,83M flow, 5 nap, 80+ jellemző; hétfő tisztán `BENIGN`, kedd–péntek 14 támadásosztály).
- **Feltárt hibák:** Engelen, Rimmer & Joosen (IEEE SPW 2021, *peer-reviewed*) és Liu et al. (IEEE CNS 2022, *peer-reviewed*) bizonyították, hogy az eredeti CICFlowMeter az első TCP `FIN` csomagnál lezárta a flow-t, így az adathalmaz **>25%-a** (egyes osztályokban ~50%-a) tartalmatlan 2-csomagos **„TCP appendix”** töredék, továbbá hibás `RST`-kezelés, flow-iránytévesztés és payload nélküli (`Attempted`) címkezaj is előfordul. Hasonló újrafeldolgozás a LYCOS-IDS2017 (Rosay et al., 2021).
- **Ajánlott, nem előzetesen jóváhagyott kiadás-pontosítás:** A javított Engelen et al. (2021/2022) kiadás használata **szakmailag ajánlott**, de nem állítjuk róla, hogy a témavezető külön előzetesen jóváhagyta volna; a 2. félév M1 szakaszában pontosan dokumentáljuk a használt kiadást (hash, minőségjelentés, szükség esetén összehasonlítás az eredeti `MachineLearningCSV`-vel).

---

## 5. Hivatkozási minőségi összesítő

A [`docs/references.md`](references.md) jegyzékében szereplő **22 ellenőrzött forrásból**:
- **20 lektorált (*peer-reviewed*)** publikáció (ICML, NeurIPS, ICLR, ICISSP, IEEE SPW, IEEE CNS, IEEE TKDE, IEEE CSR, ACM MLSDA, Applied Soft Computing, Computers & Security).
- **2 arXiv preprint** (Wang et al., 2024; Koukoulis et al., 2025), amelyek kifejezetten preprintként vannak jelölve, és kizárólag kiegészítő taxonómiai / jövőbeli kitekintési szerepet töltenek be.
