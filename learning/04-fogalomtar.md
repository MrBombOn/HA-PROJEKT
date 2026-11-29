# 04 — Projekt-fogalomtár (L1–L3 tudásszintekkel)

Minden fogalom mellett szerepel a tudásszint: **L3** = védésen biztosan tudni kell szóban; **L2** = érteni és indokolni kell; **L1** = háttértudás.

| Fogalom | Szint | 1 mondatos szóbeli definíció (projekt-kontextusban) |
| --- | --- | --- |
| **Önfelügyelt tanulás (SSL)** | **L3** | Olyan tanulási paradigma, amely támadáscímkék nélkül, magából a normál forgalmi adatból képez segédfeladatot (*pretext task*) reprezentációtanuláshoz. |
| **Pretext task (előfeladat)** | **L3** | A modell által megoldott önfelügyelt segédfeladat (pl. kitakart oszlopok visszaépítése vagy transzformációk megkülönböztetése), amelynek nincs szüksége emberi címkére. |
| **Masked Denoising Autoencoder (Masked DAE)** | **L3** | Olyan rekonstrukciós SSL-modell, amely véletlenül maszkolt/korrumpált flow-vektorból építi vissza az eredeti tiszta flow-t, és a rekonstrukciós hibát adja anomáliapontszámként. |
| **NeuTraL AD** | **L3** | Qiu et al. (ICML 2021) táblázatos és idősoros SSL-anomáliadetektora, amely tanulható neurális transzformációkkal és Determinisztikus Kontrasztív Veszteséggel (DCL) pontoz. |
| **DCL (Deterministic Contrastive Loss)** | **L3** | A NeuTraL AD veszteségfüggvénye és egyben közvetlen anomáliapontszáma: egy minta tanult transzformált nézeteit közel húzza az eredetihez, de elválasztja a többi transzformációtól. |
| **Anomáliapontszám (Score)** | **L3** | Folytonos valós szám minden flow-hoz, ahol nálunk következetesen a **nagyobb érték jelent gyanúsabb forgalmat**. |
| **Anomália ≠ Támadás** | **L3** | Az anomália a megszokott normál mintázattól való eltérés; lehet támadás, de lehet hálózati hiba vagy új konfiguráció is. |
| **Normal-only tanítás (`train_normal`)** | **L3** | A modell tanítóhalmazában kizárólag `BENIGN` (normál) flow-k szerepelhetnek (`0` támadás), a támadáscímkék csak a kiértékelésben jelennek meg. |
| **Validációs halmaz (`val_normal`)** | **L3** | A tanításból kihagyott, kizárólag normál flow-kból álló részhalmaz, amelyen az early stopping és a küszöbkalibrálás történik. |
| **Validáció-alapú küszöb (`ADR-004`)** | **L3** | A riasztási határt (`tau`) a `val_normal` pontszámokból választjuk előre rögzített FPR-cél (pl. 1%) alapján, soha nem a teszthalmazon hangolva. |
| **Adatszivárgás (*Data Leakage*)** | **L3** | Amikor a teszthalmazból, jövőbeli időablakból vagy azonosító mezőkből (`Flow ID`, IP, `Timestamp`) származó információ beszivárog a tanításba vagy a skálázó illesztésébe. |
| **Threshold leakage** | **L3** | A kiértékelés eltorzítása azzal, hogy a riasztási küszöböt a címkézett teszthalmaz eredményeihez igazítjuk. |
| **`fit` vs `transform`** | **L3** | A skálázó és imputáló statisztikákat kizárólag a `train_normal` halmazon számoljuk ki (`fit`), a `val_normal` és a `test` csak megkapja ugyanezt az átalakítást (`transform`). |
| **PR-AUC** | **L3** | A Precision–Recall görbe alatti terület; erősen kiegyensúlyozatlan adathalmazon sokkal őszintébb rangsormutató, mint az accuracy vagy önmagában az AUROC. |
| **AUROC** | **L3** | A ROC-görbe alatti terület; azt méri, mennyire jól rangsorolja a modell a támadásokat a normál forgalom elé minden lehetséges küszöb mellett. |
| **FPR (False Positive Rate)** | **L3** | A tévesen riasztott normál flow-k aránya az összes normál flow között; az üzemeltetői terhelés (*alert fatigue*) mérőszáma. |
| **TPR @ rögzített FPR** | **L3** | Rögzített téves riasztási korlát (pl. 1% FPR) mellett a valódi támadások hány százalékát találja meg a rendszer. |
| **CIC-IDS2017** | **L3** | Jóváhagyott 5 napos hálózati flow benchmark (Sharafaldin et al., 2018), ~2,83M flow-val (hétfő tisztán `BENIGN`, kedd–péntek 14 támadáscsalád/osztály). |
| **TCP appendix (Engelen et al., 2021)** | **L3** | Az eredeti CICFlowMeter hibája miatt az első `FIN` csomagnál levágott, tartalmatlan 1–2 csomagos töredék flow (>25% az eredeti CIC-IDS2017-ben). |
| **Passzív hatókör (`ADR-001`)** | **L3** | A rendszer csak pontoz és listáz; nem hajt végre támadást, nem generál forgalmat és nem ír tűzfalszabályt. |
| **Isolation Forest / OCSVM / PCA tiltás** | **L3** | Klasszikus felügyelet nélküli / lineáris módszerek, amelyek `ADR-003` alapján nem használhatók aktív detektorként a kizárólagos SSL-újratervezésben. |
| **LOAFO (*Leave-One-Attack-Family-Out*)** | **L2** | Általánosítási teszt (`FR-15`), ahol egy teljes támadáscsaládot kizárunk minden fejlesztői finomhangolásból, és csak a végső teszten mérjük rajta a modellt. |
| **Distribution shift (eloszláseltolódás)** | **L2** | A forgalmi statisztikák eltérése eltérő napok (pl. hétfő vs kedd–péntek `BENIGN`) vagy eltérő hálózatok között. |
| **Class imbalance (osztályaránytalanság)** | **L2** | Amikor a normál forgalom többszöröse a ritka támadásoknak (pl. Web/Infiltration <1%), emiatt az accuracy félrevezető. |
| **SCARF** | **L2** | Bahri et al. (ICLR 2022) táblázatos kontrasztív SSL-módszere, amely a normál marginális eloszlásból cserél ki véletlen oszlopokat és InfoNCE-vel tanít (SSL-tartalék). |
| **SubTab** | **L2** | Uçar et al. (NeurIPS 2021) hibrid táblázatos SSL-módszere, amely oszlop-részhalmazokból rekonstruálja a teljes sort (SSL-bővítési opció). |
| **VIME** | **L2** | Yoon et al. (NeurIPS 2020) táblázatos SSL-módszere, amely maszkolt bemenetből becsüli a maszkot és rekonstruálja az eredeti jellemzőket (Masked DAE inspiráció). |
| **Oszlopreziduum (`FR-19`)** | **L2** | A Masked DAE-nél az egyes flow-jellemzők külön négyzetes hibája $(x_j - \hat{x}_j)^2$, amelyből a top-5 gyanús jellemző kiemelhető. |
| **Indukciós torzítás (*Inductive bias*)** | **L2** | Egy modell felépítéséből fakadó szerkezeti előfeltevés arról, milyen mintázatokat tekint normálnak (rekonstrukció vs transzformációs invariancia). |
| **Hőmérséklet ($\tau_{\text{DCL}}$)** | **L2** | A kontrasztív hasonlóság eloszlását skálázó hiperparaméter a DCL-ben és az InfoNCE-ben. |
| **Bottleneck** | **L2** | Az autoencoder szűkített központi látens rétege, amely kényszeríti a tömörítést. |
| **Flow** | **L2** | Ötös (`src_ip, dst_ip, src_port, dst_port, proto`) és időablak alapján összesített kétirányú csomagstatisztika egy sorban. |
| **Parquet** | **L2** | Oszlopos bináris adatformátum (`pyarrow`), gyorsabb és típustartóbb, mint a CSV. |
| **Streamlit MVP** | **L2** | Python-alapú interaktív webes felület a 2. félévhez (4 nézet: Dataset, Preprocess, Run/Compare, Alerts). |
| **GitHub Projects** | **L2** | A repóhoz integrált feladatkövető rendszerünk (a korábbi Trello-említés helyett). |
| **ADR (*Architecture Decision Record*)** | **L2** | Rövid, verziókezelt döntési napló (`docs/decisions/`), amely rögzíti a miérteket és az elvetett alternatívákat. |
| **Label noise (címkezaj)** | **L1** | A benchmark címkézési pontatlanságai (pl. CICFlowMeter időablak-tévedések, Attempted flow-k). |
| **Koukoulis et al. (2025) / Gráf-SSL** | **L1** | Nyers PCAP csomagsorozat- vagy IP-gráf alapú SSL-módszerek, amelyek a táblázatos flow MVP-n kívül esnek. |
| **Wall-clock idő és csúcs-RAM** | **L1** | A valós futási idő és memóriafogyasztás mérése ugyanazon a hardveren a két SSL-modell gyakorlati költségének összevetéséhez. |
