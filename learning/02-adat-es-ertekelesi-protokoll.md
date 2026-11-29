# 02 — CIC-IDS2017 adathalmaz, hibakezelés és értékelési protokoll

## 1. A jóváhagyott benchmark: CIC-IDS2017

- **Eredeti publikáció:** Sharafaldin, Habibi Lashkari & Ghorbani (ICISSP 2018).
- **Méret és szerkezet:** 5 nap (2017. július 3–7., hétfő–péntek) hálózati forgalma, ~2,83 millió kétirányú flow, 80+ CICFlowMeter statisztikai jellemző.
- **Időbeli eloszlás:**
  - **Hétfő:** kizárólag `BENIGN` (normál háttérforgalom).
  - **Kedd–Péntek:** `BENIGN` + 14 támadásosztály (Brute Force: FTP/SSH-Patator; DoS/Heartbleed: Hulk, GoldenEye, Slowloris, Slowhttptest, Heartbleed; Web Attacks: Brute Force, XSS, SQL Injection; Infiltration; Botnet; DDoS; PortScan).

---

## 2. A CIC-IDS2017 ismert szakirodalmi hibái (ezt kérdezhetik a védésen!)

**Engelen, Rimmer & Joosen (IEEE SPW 2021)** és **Liu et al. (IEEE CNS 2022)** alaposan megvizsgálták a CIC-IDS2017-et és súlyos hibákat találtak az eredeti `CICFlowMeter` eszközben:
1. **„TCP appendices” (>25% az egész adathalmazban, egyes támadásoknál ~50%):** Az eredeti CICFlowMeter az **első** TCP `FIN` csomagnál lezárta a flow-t, holott a TCP-kapcsolat csak kétoldali FIN után ér véget. A fennmaradó 1–2 `ACK`/`FIN` csomag külön, tartalmatlan töredék-flow-ként jelent meg, és örökölte az eredeti támadócímkét.
2. **Figyelmen kívül hagyott `RST` és hibás flow-irány:** Timeout után felcserélődhetett a forrás és cél irány, ami a támadó/áldozat IP alapú címkézést is elronthatta.
3. **Payload nélküli támadási kísérletek:** A javított Engelen-kiadás külön `X - Attempted` címkével jelöli azokat a flow-kat, amelyek támadó IP-ről jöttek az időablakban, de tényleges payload nélkül.
4. **Technikai CSV-szennyeződések:** Vezető szóközök az oszlopnevekben (pl. `' Destination Port'`, `' Label'`), `Infinity` és `NaN` értékek (pl. `Flow Bytes/s` nulla `Flow Duration` esetén), pontos duplikátumok.

**Hogyan kezeljük ezt a projektben (`ADR-002`)?**
- Elsődlegesen az **Engelen et al. (2021/2022) javított CIC-IDS2017** kiadását preferáljuk (és ha összehasonlítjuk az eredeti CSV-vel, pontosan naplózzuk a verziót).
- Automatikus minőségjelentés: oszlopnevek trimmelése, `Inf`/`NaN`/duplikátum riport, fájlverzió rögzítése.

---

## 3. Adatszivárgás (*Data Leakage*) elleni 5 aranyszabály

1. **Metaadat-eltávolítás (`BR-02`):** `Flow ID`, `Source IP`, `Destination IP`, `Timestamp` **soha** nem lehet bemeneti feature! (Különben a modell egyszerűen megtanulja, hogy melyik IP-ről jött a támadás július 5-én délután — ez teljesen hamis eredmény.)
2. **Normal-only edzés (`FR-07`):** A `train_normal` halmazban a támadó sorok száma kötelezően `0` (`assert` a kódban).
3. **Idő- és nap-tudatos split (`BR-04`):** Nem keverjük össze vakon az összes nap sorait véletlen mintavétellel; időrendi/napi blokkokat használunk (`Monday BENIGN` + elkülönített normál ablakok → `train_normal` / `val_normal`, későbbi napok → `test`).
   - *Fontos szakmai árnyalat:* A hétfői `BENIGN` és a kedd–pénteki `BENIGN` között is lehet eloszláseltolódás (*Monday vs Tue–Fri distribution shift*), amit a 2. félév M2-ben külön mérünk!
4. **Skálázó és imputáló szigetelés (`FR-08`):** A medián-imputálás, a kvantilis-clipping határai és a `RobustScaler` / `StandardScaler` paraméterei **kizárólag a `train_normal` halmazon** számolhatók ki (`.fit()`), a `val_normal` és a `test` csak `.transform()`-ot kap.
5. **Küszöb-szigetelés (`ADR-004`):** A `test` halmazon tilos küszöböt vagy hiperparamétert hangolni.

---

## 4. Validációs küszöbválasztás (`ADR-004`)

- Miért rossz a „tippelek egy 95%-os vagy 99%-os percentilist” magyarázat? Mert nincs mögötte üzemeltetői FPR-költségvetés és dokumentált döntési szabály.
- **Nálunk:**
  1. A `train_normal`-tól független `val_normal` (`BENIGN`) halmazon kiszámítjuk a modell anomáliapontszámait.
  2. Megvizsgálunk előre rögzített validációs FPR-célokat ($\alpha \in \{0{,}5\%, 1\%, 2\%, 5\%\}$).
  3. Alapértelmezett szabályként $\alpha = 1\%$ validációs FPR mellett rögzítjük a küszöböt: $\tau = \text{Quantile}_{1-\alpha}(S(\text{val\_normal}))$.
  4. Ezzel a rögzített $\tau$-val értékeljük ki a `test` halmazt.

---

## 5. Miért PR-AUC és TPR@1%FPR az Accuracy helyett? + LOAFO

- **Osztályaránytalanság:** Ha a teszthalmaz 99%-a normál és 1%-a ritka támadás (pl. Web Attack vagy Infiltration), egy buta modell, amely mindenre `BENIGN`-t mond, **99% accuracy**-t kap — miközben 0 támadást talál meg!
- **PR-AUC (Precision–Recall görbe alatti terület):** Közvetlenül bünteti a sok téves riasztást ritka pozitív osztály mellett, ezért sokkal őszintébb, mint az accuracy (és gyakran informatívabb, mint az AUROC).
- **AUROC:** Küszöbfüggetlen rangsorolási mutató (milyen valószínűséggel kap magasabb pontszámot egy véletlen támadás, mint egy véletlen normál flow).
- **TPR @ rögzített FPR (pl. 1%):** Üzemeltetői mutató — 1% elfogadott téves riasztási ráta mellett a támadások hány százalékát észleli a rendszer.
- **LOAFO (*Leave-One-Attack-Family-Out*, `FR-15`):** Egy teljes támadáscsaládot (pl. Infiltration vagy egy DoS/PortScan variánst) teljesen félreteszünk minden fejlesztői hiperparaméter-döntéstől és korai leállítástól, és kizárólag a végső teszten mérjük rajta a két SSL-modell általánosítási képességét.
