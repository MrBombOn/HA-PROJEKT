# 04 — Projekt-fogalomtár (L1–L3 tudásszintekkel)

Minden fogalom mellett szerepel a tudásszint: **L3** = védésen biztosan tudni kell szóban; **L2** = érteni és indokolni kell; **L1** = háttértudás.

| Fogalom | Szint | 1 mondatos szóbeli definíció (projekt-kontextusban) |
| --- | --- | --- |
| **Önfelügyelt tanulás (SSL)** | **L3** | Olyan tanulási paradigma, amely támadáscímkék nélkül, magából a normál forgalmi adatból képez segédfeladatot (*pretext task*) reprezentációtanuláshoz. |
| **Pretext task (előfeladat)** | **L3** | A modell által megoldott önfelügyelt segédfeladat (pl. kitakart oszlopok visszaépítése vagy transzformációk megkülönböztetése), amelynek nincs szüksége emberi címkére. |
| **Masked Denoising Autoencoder (Masked DAE)** | **L3** | Olyan rekonstrukciós SSL-modell, amely tanításkor maszkolt/zajos flow-vektorból ($\tilde{x}=(1-m)\odot x+\epsilon$) építi vissza az eredeti tiszta flow-t, tesztidőben pedig maszk nélküli MSE-vel pontoz. |
| **NeuTraL AD** | **L3** | Qiu et al. (ICML 2021) táblázatos és idősoros SSL-anomáliadetektora, amely $K$ tanulható neurális transzformációval és Determinisztikus Kontrasztív Veszteséggel (DCL, hőmérséklet $\tau$) pontoz. |
| **DCL (Deterministic Contrastive Loss)** | **L3** | A NeuTraL AD veszteségfüggvénye és egyben közvetlen anomáliapontszáma $S_{\text{NeuTraL}}(x)$: egy minta transzformált nézeteit közel húzza az eredetihez, de elválasztja a többi transzformációtól. |
| **Anomáliapontszám ($S(x)$)** | **L3** | Folytonos valós szám minden flow-hoz, ahol nálunk következetesen a **nagyobb érték jelent gyanúsabb forgalmat**. |
| **Anomália ≠ Támadás** | **L3** | Az anomália a megszokott normál mintázattól való eltérés; lehet támadás, de lehet hálózati hiba vagy új konfiguráció is. |
| **Normal-only tanítás (`train_normal`)** | **L3** | A modell tanítóhalmazában kizárólag `BENIGN` (normál) flow-k szerepelhetnek (`0` támadás), a támadáscímkék csak a kiértékelésben jelennek meg. |
| **Validációs halmaz (`val_normal`)** | **L3** | A tanításból kihagyott, kizárólag normál flow-kból álló részhalmaz, amelyen az early stopping és a $\gamma$ küszöbkalibrálás történik. |
| **Validáció-alapú $\gamma$ küszöb (`ADR-004`)** | **L3** | A riasztási határt ($\gamma = Q_{1-\alpha}(S(\text{val\_normal}))$) a `val_normal` pontszámokból választjuk előre rögzített validációs cél-FPR ($\alpha = 1\%$) alapján, riasztás ha $S(x) \ge \gamma$; soha nem hangoljuk `test`-en. |
| **Hőmérséklet ($\tau > 0$)** | **L3** | A NeuTraL AD DCL koszinusz-hasonlóságát élesítő hiperparaméter ($h(a,b)=\exp(\mathrm{sim}/\tau)$) — szigorúan megkülönböztetve a $\gamma$ döntési küszöbtől! |
| **Adatszivárgás (*Data Leakage*)** | **L3** | Amikor a teszthalmazból, jövőbeli időablakból, címkeoszlopból vagy azonosító mezőkből (`Flow ID`, IP, `Timestamp`) származó információ beszivárog a tanításba vagy a skálázó illesztésébe. |
| **Threshold leakage** | **L3** | A kiértékelés eltorzítása azzal, hogy a riasztási $\gamma$ küszöböt a címkézett teszthalmaz eredményeihez igazítjuk. |
| **`fit` vs `transform`** | **L3** | A skálázó és imputáló statisztikákat kizárólag a `train_normal` halmazon számoljuk ki (`fit`), a `val_normal` és a `test` csak megkapja ugyanezt az átalakítást (`transform`). |
| **Average Precision (AP)** | **L3** | Elsődleges rangsorolási metrikánk (`average_precision_score`, lépcsős PR-összeg); Davis & Goadrich (ICML 2006) alapján nem használ torzító lineáris interpolációt. |
| **Trapezoid PR-AUC** | **L2** | A Precision–Recall görbe alatti terület trapezoid szabállyal (`auc(recall, precision)`); eltér az AP-tól, ezért külön oszlopban riportáljuk. |
| **AUROC** | **L3** | A ROC-görbe alatti terület; azt méri, mennyire jól rangsorolja a modell a támadásokat a normál forgalom elé minden lehetséges küszöb mellett. |
| **Validációs cél-FPR ($\alpha$) vs. Megfigyelt teszt FPR** | **L3** | Az $\alpha$ a `val_normal`-on beállított cél (pl. 1%); a teszten drift miatt a ténylegesen mért $\text{FPR}_{\text{test}}(\gamma)$ eltérhet ettől, ezért mindkettőt riportáljuk. |
| **$\text{TPR}(\gamma)$ vs. ROC-alapú TPR@FPR** | **L2** | Az előbbi a kalibrált $\gamma$ küszöbnél mért találati arány; az utóbbi a teszt ROC-görbéről olvasott ideális TPR az adott FPR-szinten. |
| **CIC-IDS2017** | **L3** | Témavezető által jóváhagyott 5 napos hálózati flow benchmark (Sharafaldin et al., 2018), ~2,83M flow-val; az Engelen et al. (2021/2022) javított kiadás szakmailag ajánlott. |
| **TCP appendix (Engelen et al., 2021)** | **L3** | Az eredeti CICFlowMeter hibája miatt az első `FIN` csomagnál levágott, tartalmatlan 1–2 csomagos töredék flow (>25% az eredeti CIC-IDS2017-ben). |
| **Passzív hatókör (`ADR-001`)** | **L3** | A rendszer csak pontoz és listáz; nem hajt végre támadást, nem generál forgalmat és nem ír tűzfalszabályt. |
| **Isolation Forest / OCSVM / PCA tiltás** | **L3** | Klasszikus felügyelet nélküli / lineáris módszerek, amelyek `ADR-003` és `BR-03` alapján nem használhatók aktív detektorként. |
| **LOAFO (*Leave-One-Attack-Family-Out*)** | **L2** | Általánosítási teszt (`FR-15`), ahol egy teljes támadáscsaládot kizárunk minden fejlesztői finomhangolásból, és csak a végső teszten mérjük rajta a modellt. |
| **Distribution shift (eloszláseltolódás)** | **L2** | A forgalmi statisztikák eltérése eltérő napok (pl. hétfő vs kedd–péntek `BENIGN`) vagy eltérő hálózatok között. |
| **MCM (ICLR 2024)** | **L2** | Yin et al. (ICLR 2024) *Masked Cell Modeling* — tanult maszkolású modern táblázatos SSL AD, nálunk elsődleges 2. féléves opcionális bővítés. |
| **NPT-AD (ICML 2024)** | **L2** | Thimonier et al. (ICML 2024) nem-parametrikus transformer AD; nagy inferencia- és referenciakészlet-költsége miatt kizártuk a 2. féléves MVP-ből. |
| **SCARF / SubTab / VIME** | **L2** | Meghatározó táblázatos SSL-módszerek (ICLR 2022 / NeurIPS 2021 / NeurIPS 2020); SCARF és SubTab dokumentált SSL-tartalékok, VIME a Masked DAE előfutára. |
| **Oszlopreziduum $r_j(x)$ (`FR-19`)** | **L2** | A Masked DAE-nél az egyes flow-jellemzők külön négyzetes hibája $(x_j - \hat{x}_j)^2$, amelyből a top-5 gyanús jellemző kiemelhető. |
| **Indukciós torzítás (*Inductive bias*)** | **L2** | Egy modell felépítéséből fakadó szerkezeti előfeltevés arról, milyen mintázatokat tekint normálnak (rekonstrukció vs transzformációs invariancia). |
| **Bottleneck** | **L2** | Az autoencoder szűkített központi látens rétege, amely kényszeríti a tömörítést. |
| **Flow** | **L2** | Ötös (`src_ip, dst_ip, src_port, dst_port, proto`) és időablak alapján összesített kétirányú csomagstatisztika egy sorban. |
| **Parquet** | **L2** | Oszlopos bináris adatformátum (`pyarrow`), gyorsabb és típustartóbb, mint a CSV. |
| **Streamlit MVP** | **L2** | Python-alapú interaktív webes felület a 2. félévhez (4 nézet: Dataset, Preprocess, Run/Compare, Alerts). |
| **GitHub Projects** | **L2** | Javasolt feladatkövető rendszerünk (`05-project-2-roadmap.md` `WP-01..16` sablonnal; élő tábla még nincs létrehozva, Trello-csere oktatói egyeztetésre vár). |
| **ADR (*Architecture Decision Record*)** | **L2** | Rövid, verziókezelt döntési napló (`docs/decisions/`), amely rögzíti a miérteket és az elvetett alternatívákat. |
| **Label noise (címkezaj)** | **L1** | A benchmark címkézési pontatlanságai (pl. CICFlowMeter időablak-tévedések, `Attempted` flow-k). |
| **GraphIDS (NeurIPS 2025) / MS-IDS (2025)** | **L1** | Friss NIDS SSL kutatások: GraphIDS (gráf-alapú, hatókörön kívül), MS-IDS (maszkolt flow SSL, megerősíti a Masked DAE irányát). |
| **Wall-clock idő és csúcs-RAM** | **L1** | A valós futási idő és memóriafogyasztás mérése ugyanazon a hardveren a két SSL-modell gyakorlati költségének összevetéséhez. |
