# Tudományos szakirodalmi áttekintés — Research Review (`2026-ST-02`)

Ez a dokumentum a `2026-ST-02` (*Hálózati anomáliák felismerése önfelügyelt gépi tanulással*) projekt módszertani megalapozását foglalja össze kizárólag ellenőrzött, valós publikációk alapján, világosan elkülönítve a **lektorált (*peer-reviewed*)** munkákat és az **arXiv preprint** áttekintéseket/friss irányokat. A forrásonkénti részletes adatlapok a [`docs/references.md`](references.md) fájlban találhatók.

---

## 1. Táblázatos önfelügyelt tanulás (Tabular SSL) taxonómiája

A képekhez (térbeli lokalitás) és szövegekhez (szekvenciális rend) képest a hálózati flow-táblázatok **heterogén, nem szekvenciális oszlopokból** állnak (időtartam, bájtszámok, TCP-zászlók, inter-arrival statisztikák), gyakran erős jobbra ferdüléssel és nagy skálakülönbségekkel (Grinsztajn et al., NeurIPS 2022, *peer-reviewed*).

Az önfelügyelt reprezentációtanulás általános elméleti keretét Liu et al. (IEEE TKDE 2023, *peer-reviewed*), kifejezetten a nem-szekvenciális táblázatos SSL-t pedig Wang et al. (arXiv:2402.01204, *preprint*, 2024) rendszerezi három fő ágra:

1. **Prediktív / rekonstrukciós SSL:** A bemenet egy részének maszkolása vagy zajosítása után a modell a hiányzó/tiszta jellemzőket állítja helyre. Alapművek: **Denoising Autoencoder** (Vincent et al., ICML 2008, *peer-reviewed*), nemlineáris AE-alapú anomáliadetektálás (Sakurada & Yairi, MLSDA 2014, *peer-reviewed*), és **VIME** (Yoon et al., NeurIPS 2020, *peer-reviewed*), amely táblázatos adaton bináris maszk- és jellemző-visszaállítást kombinál.
2. **Kontrasztív SSL:** Különböző nézetek (*views*) látens reprezentációinak hasonlóságát maximalizálja a negatív párokkal szemben. Táblázatos példák: **SCARF** (Bahri et al., ICLR 2022, *peer-reviewed* — marginális eloszlásból vett véletlen jellemzőcserével és InfoNCE veszteséggel), **CLAN** (Wilkie et al., IEEE CSR 2025, *peer-reviewed* — augmentált negatív párok hálózati IDS-hez), valamint a **NeuTraL AD** (Qiu et al., ICML 2021, *peer-reviewed*), amely **tanulható neurális transzformációkkal** és **Determinisztikus Kontrasztív Veszteséggel (DCL)** közvetlenül táblázatos és kiberbiztonsági anomáliadetektálásra optimalizál.
3. **Hibrid SSL:** A rekonstrukciós és kontrasztív elveket ötvözi, például **SubTab** (Uçar et al., NeurIPS 2021, *peer-reviewed*), amely oszloprészhalmazokból rekonstruálja a teljes sort kollaboratív inferenciával.

---

## 2. Miért a Masked DAE és a NeuTraL AD a két aktív modell?

A projekt egyik alapelve (`ADR-003`), hogy **nincs előre kihirdetett győztes**, és kizárólag két, módszertanilag független indukciós torzítású SSL-paradigmát vetünk össze azonos PyTorch protokollon:

- **Modell A — Masked Denoising Autoencoder (prediktív / rekonstrukciós SSL):**
  - Elméleti alap: Vincent et al. (2008), Sakurada & Yairi (2014), Yoon et al. (2020 — VIME rekonstrukciós ága).
  - Erősség: input-térbeli oszlopkorrelációk közvetlen modellezése, alacsony memóriaigény, természetes oszloponkénti reziduum-magyarázhatóság (`FR-19`, top-5 jellemző).
  - Kockázat: skálaérzékenység, illetve túl nagy bottleneck esetén az anomáliák „átengedése”.
- **Modell B — NeuTraL AD (tanulható transzformációs kontrasztív SSL):**
  - Elméleti alap: Qiu et al. (ICML 2021, PMLR 139:8703–8714).
  - Erősség: táblázatos flow-adaton elkerüli a kézzel kitalált, hálózati szemantikát sértő augmentációkat; a DCL $S(x)$ közvetlenül determinisztikus anomáliapontszám, tesztidőben **nem igényel negatív minibatch-et** vagy utólagos k-NN lépést.
  - Kockázat: $K$ transzformációs háló hangolása ($K$, hőmérséklet $\tau$), potenciális nézet-összeomlás helytelen regularizáció esetén.
- **Dokumentált SSL-tartalékok (csak szükség esetén, ADR-módosítással):** **SCARF** (ICLR 2022) és **SubTab** (NeurIPS 2021).
- **Hatókörön kívüli (jövőbeli) irány:** Nyers PCAP csomag-szekvenciákra épülő Transformer-SSL (pl. Koukoulis et al., arXiv:2505.08816, *preprint*, 2025) és IP-gráf alapú GNN-SSL, mivel a mi MVP-nk táblázatos CICFlowMeter flow-rekordokon dolgozik.

---

## 3. A CIC-IDS2017 benchmark kritikai irodalma

- **Eredeti publikáció:** Sharafaldin, Habibi Lashkari & Ghorbani (ICISSP 2018, *peer-reviewed*) — 5 napos laborhálózati forgalom (~2,83M flow, 80+ CICFlowMeter jellemző), hétfőn tisztán `BENIGN`, keddtől péntekig 14 támadásosztály (DoS, DDoS, PortScan, Brute Force, Web, Botnet, Infiltration, Heartbleed).
- **Feltárt hibák:** Engelen, Rimmer & Joosen (IEEE SPW 2021, *peer-reviewed*) és Liu et al. (IEEE CNS 2022, *peer-reviewed*) bizonyították, hogy az eredeti CICFlowMeter az első TCP `FIN` csomagnál lezárta a flow-t, így az adathalmaz **>25%-a** (egyes támadásosztályokban akár ~50%-a) tartalmatlan 2-csomagos **„TCP appendix”** töredék; ezen felül hibás `RST`-kezelés, flow-iránytévesztés és időablakos / payload nélküli (`Attempted`) címkezaj is jelen van. Hasonló újrafeldolgozást végzett a LYCOS-IDS2017 (Rosay et al., ACM 2021, *peer-reviewed*).
- **Módszertani konzekvencia (`ADR-002`, `ADR-004`):** A projekt a javított Engelen-kiadást preferálja, kötelezővé teszi a pontos kiadás- és minőségjelentést (`NaN`, `Inf`, duplikátumok), tiltja a szivárgó metaadatokat (`Flow ID`, IP, `Timestamp`), és a 2. félév M2-ben kifejezetten méri a hétfői vs. kedd–pénteki `BENIGN` eloszláseltolódást.

---

## 4. Hivatkozási minőségi összesítő

A [`docs/references.md`](references.md) jegyzékében szereplő **15 ellenőrzött forrásból**:
- **13 lektorált (*peer-reviewed*)** publikáció (ICML, NeurIPS, ICLR, ICISSP, IEEE SPW, IEEE CNS, IEEE TKDE, IEEE CSR, ACM MLSDA / SAC / Workshop).
- **2 arXiv preprint** (Wang et al., 2024; Koukoulis et al., 2025), amelyek kifejezetten preprintként vannak megjelölve, és kizárólag kiegészítő taxonómiai / jövőbeli kitekintési kontextust adnak, nem egyedüli alátámasztást.
