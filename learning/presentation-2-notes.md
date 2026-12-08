# Prezentáció 2 — Mobil előadói jegyzetek (16 dia)

> **Használat:** PowerMD Presenter Mode vagy ez a fájl telefonon. Csak három mező: ELMONDANDÓ SZÖVEG, FOGALMAK ÉS RÖVIDÍTÉSEK, ÁTVEZETÉS.
>
> **Teljes szöveg:** [`complete-presentation-2-script.md`](complete-presentation-2-script.md) · **Tananyag:** [`presentation-2-training.md`](presentation-2-training.md)

---

## 01. dia — Hálózati anomáliák felismerése önfelügyelt gépi tanulással

- **ELMONDANDÓ SZÖVEG:** Jó napot kívánok. Horváth Ádám vagyok, a projektem azonosítója 2026-ST-02. A témám a hálózati anomáliák felismerése önfelügyelt gépi tanulással. Ebben az előadásban a technikai megvalósítás tervét mutatom be: hogyan készítem elő az adatokat, hogyan tanítom a két modellt, hogyan ellenőrzöm az eredményeket, és hogyan épül fel a tervezett rendszer.
- **FOGALMAK ÉS RÖVIDÍTÉSEK:** SSL — Self-Supervised Learning — önfelügyelt tanulás
- **ÁTVEZETÉS:** Először azt mutatom meg, mi változott az első előadás óta.

---

## 02. dia — Változások az első előadás óta

- **ELMONDANDÓ SZÖVEG:** Az első előadás óta a témavezető három döntést rögzített: a projekt témája elfogadott, a rendszer kizárólag önfelügyelt tanulással dolgozik, és az Isolation Forest kikerült. A CIC-IDS2017 adathalmazt én választottam primer benchmarknak. Emellett én választottam a két SSL módszert, a Masked DAE-t és a NeuTraL AD-t, és ehhez készítettem el a technikai megvalósítási tervet.
- **FOGALMAK ÉS RÖVIDÍTÉSEK:** SSL — Self-Supervised Learning — önfelügyelt tanulás · Isolation Forest — klasszikus fa-alapú anomáliadetektor · CIC-IDS2017 — nyilvános hálózati forgalmi adathalmaz
- **ÁTVEZETÉS:** Nézzük az aktualizált specifikáció bemenetét, feldolgozását és kimenetét.

---

## 03. dia — Aktualizált specifikáció

- **ELMONDANDÓ SZÖVEG:** A specifikációm szerint a rendszer CSV vagy Parquet formátumú flow-adatot kap. A feldolgozás során ellenőrzöm és tisztítom az adatot, csak normál mintákon tanítok, majd két SSL modellt futtatok. A kimenet soronkénti anomáliapontszám, megjelölt eseménylista, összehasonlító metrikák és exportálható eredmény. A rendszer passzív: nem blokkol forgalmat.
- **FOGALMAK ÉS RÖVIDÍTÉSEK:** FR — Functional Requirement — funkcionális követelmény · NFR — Non-Functional Requirement — nem-funkcionális követelmény · Parquet — oszlopalapú táblázatos fájlformátum
- **ÁTVEZETÉS:** Most a konkrét adatfeldolgozási lépéseket mutatom meg.

---

## 04. dia — Technikai adatfeldolgozási folyamat

- **ELMONDANDÓ SZÖVEG:** Az adatokat hat lépésben dolgozom fel. Először ellenőrzöm az oszlopokat, majd tisztítom a hiányzó és érvénytelen értékeket. Ezután felosztom a halmazokat, és csak a normál tanítóadatból illesztem a skálázót. A címkéket és az azonosítókat, például IP-címet vagy időbélyeget, nem adom modellbemenetnek. Így csökkentem a szivárgás kockázatát, és csak a tényleges forgalmi jellemzők maradnak.
- **FOGALMAK ÉS RÖVIDÍTÉSEK:** Leakage — adatszivárgás a tanításba · RobustScaler — medián és IQR alapú skálázó · fit — paraméterillesztés a tanítóadaton
- **ÁTVEZETÉS:** Ehhez meg kell érteni, mit jelent az önfelügyelt tanulás a gyakorlatban.

---

## 05. dia — Önfelügyelt tanulás

- **ELMONDANDÓ SZÖVEG:** Az önfelügyelt tanulásban a modell a saját adatából kap feladatot. Egy flow-nál például az időtartam, a csomagszám és az átlagos csomagméret összefüggéseiből tanulok. A benchmark címkéit a normál tanító- és validációs minták kiválasztásához, valamint a teszt kiértékeléséhez használom. A címke nem a SSL célfüggvényének jósolt kimenete.
- **FOGALMAK ÉS RÖVIDÍTÉSEK:** SSL — Self-Supervised Learning — önfelügyelt tanulás · Flow — hálózati kapcsolat összefoglalója · Label — címke a felosztáshoz és kiértékeléshez
- **ÁTVEZETÉS:** Az első konkrét modellem a Masked Denoising Autoencoder.

---

## 06. dia — Masked Denoising Autoencoder

- **ELMONDANDÓ SZÖVEG:** Az első modellként egy Masked Denoising Autoencodert választottam. A tanítás során a normális hálózati adatok bizonyos értékeit szándékosan eltakarom vagy módosítom. A modell megtanulja helyreállítani az eredeti adatokat. Ehhez először egy belső leírást készít a bemenetről, majd ebből próbálja visszaállítani az eredeti értékeket. A tanítás után már teljes adatokat adok a modellnek. Egy számpéldán mutatom be a helyreállítást: ha a helyreállított és az eredeti adat között nagy az eltérés, az eseményt gyanúsként jelölhetem meg. A hibát átlagos négyzetes hibával mérem.
- **FOGALMAK ÉS RÖVIDÍTÉSEK:** AE — Autoencoder — automatikus kódoló · Masked DAE — Masked Denoising Autoencoder — maszkolt zajálló autoencoder · MSE — Mean Squared Error — átlagos négyzetes hiba · Enkóder / Dekóder — tömörítő / visszaállító háló
- **ÁTVEZETÉS:** A második modellem egészen más elven dolgozik.

---

## 07. dia — NeuTraL AD

- **ELMONDANDÓ SZÖVEG:** A második modellként a NeuTraL AD módszert választottam. Az eredeti flow-adatból több tanulható átalakítást készítek, majd egy közös enkóderrel belső reprezentációkat számolok. A modell azt tanulja meg, hogy az eredeti minta és a saját átalakításai hasonlóak maradjanak, miközben a különböző átalakítások megkülönböztethetők legyenek. Egy számpéldán mutatom be a nézeteket. Ha egy új esemény megsérti ezt a viszonyrendszert, magas anomáliapontszámot kap. Ez nem támadáscímkéken tanuló osztályozó, és nem autoencoderes helyreállítás.
- **FOGALMAK ÉS RÖVIDÍTÉSEK:** NeuTraL AD — Neural Transformation Learning for Anomaly Detection — neurális átalakítás-tanulás anomáliadetektáláshoz · DCL — Deterministic Contrastive Loss — determinisztikus kontrasztív veszteség · Cosine similarity — koszinusz-hasonlóság
- **ÁTVEZETÉS:** Nézzük meg, miért pont ezt a két módszert hasonlítom össze.

---

## 08. dia — Modellválasztás és összehasonlítás

- **ELMONDANDÓ SZÖVEG:** A Masked DAE-t azért választottam, mert a helyreállítási hiba közvetlenül értelmezhető. A NeuTraL AD-t azért, mert tanult átalakításokkal, címke nélküli összehasonlítással dolgozik. A két megközelítést ugyanazon az adaton és ugyanazokkal a szabályokkal fogom összehasonlítani. Nem hirdetek előre győztest. A várható tulajdonságokat a szakirodalmi áttekintés alapján rögzítettem; a tényleges sorrendet csak a 2. féléves mérések dönthetik el.
- **FOGALMAK ÉS RÖVIDÍTÉSEK:** SSL — Self-Supervised Learning — önfelügyelt tanulás · POC — Proof of Concept — működési elvet igazoló prototípus
- **ÁTVEZETÉS:** Most a konkrét adathalmazt és a skálázást mutatom meg.

---

## 09. dia — CIC-IDS2017 és konkrét adatok

- **ELMONDANDÓ SZÖVEG:** Primer benchmarknak a CIC-IDS2017 adathalmazt választottam. Egy sor egy kapcsolat összefoglalója: időtartam, csomagszám, bájtmennyiség és átlagos csomagméret. A modellbe csak a numerikus jellemzők mennek be. A címkét a felosztáshoz és a kiértékeléshez használom. A skálázást RobustScalerrel végzem, és a paramétereket csak a normál tanítóhalmazon illesztem. Az adathalmaz ismert korlátait dokumentálom; a javított kiadás szakmai javaslat, nem külön témavezetői jóváhagyás.
- **FOGALMAK ÉS RÖVIDÍTÉSEK:** CIC-IDS2017 — nyilvános IDS benchmark adathalmaz · RobustScaler — medián/IQR skálázó · Feature — bemeneti jellemző
- **ÁTVEZETÉS:** A pontszámból döntési küszöböt kell képeznem.

---

## 10. dia — Anomáliapontszám és küszöbérték

- **ELMONDANDÓ SZÖVEG:** Mindkét modellhez saját anomáliapontszámot számolok. A Masked DAE-nél a helyreállítási hiba, a NeuTraL AD-nél a kontrasztív pontszám a döntés alapja. A két skála különböző, ezért mindkét modellhez külön küszöböt kalibrálok a normál validációs mintákon. Egy számpéldán mutatom be: az A és B esemény a 0.50-es küszöb alatt marad, a C felette van, ezért megjelölöm. A pontszám nem támadási valószínűség. A cél-FPR a validációs beállítás, a mért FPR pedig a teszthalmazon derül ki.
- **FOGALMAK ÉS RÖVIDÍTÉSEK:** FPR — False Positive Rate — téves pozitív arány · Threshold — küszöbérték · val_normal — külön normál validációs halmaz
- **ÁTVEZETÉS:** Nézzük, hogyan ellenőrzöm tudományosan a teljesítményt.

---

## 11. dia — Tudományos kiértékelés

- **ELMONDANDÓ SZÖVEG:** A tanítóhalmazon tanítom a modelleket, a validációs halmazon állítom a küszöböt, és a független teszthalmazon mérek. Ha például 100 támadásból 80-at találok meg, a recall 80 százalék. Emellett nézem a téves pozitív arányt, az AUROC-ot és az Average Precisiont. Az accuracy önmagában félrevezető lehet ritka támadásnál. A teszthalmaz nem befolyásolhatja a modellválasztást vagy a küszöbkalibrálást.
- **FOGALMAK ÉS RÖVIDÍTÉSEK:** TPR — True Positive Rate — valódi pozitív arány · AP — Average Precision — átlagos precision · AUROC — Area Under ROC Curve — ROC-görbe alatti terület · PR-AUC — Precision–Recall AUC — PR-görbe alatti terület
- **ÁTVEZETÉS:** Most a moduláris rendszerarchitektúrát mutatom meg.

---

## 12. dia — Moduláris rendszerarchitektúra

- **ELMONDANDÓ SZÖVEG:** A tervezett rendszer moduláris. Az adatok CSV vagy Parquet tárból jönnek, majd validálom és előkészítem őket. Ezután párhuzamosan futtatható a két PyTorch modell. A pontszámokat, küszöböket és metrikákat külön kiértékelő modul kezeli, végül a Streamlit felületen jelennek meg az eredmények. Elmentem az előfeldolgozási konfigurációt, a modellparamétereket és a kalibrált küszöböket. A tanítás és a következtetés felelősségét szétválasztom.
- **FOGALMAK ÉS RÖVIDÍTÉSEK:** UI — User Interface — felhasználói felület · PyTorch — mélytanuló keretrendszer · Streamlit — Python webes felületkészítő
- **ÁTVEZETÉS:** Nézzük, milyen technológiákat és miért választottam.

---

## 13. dia — Technológiák és indoklásuk

- **ELMONDANDÓ SZÖVEG:** A Python azért alkalmas, mert az egész folyamatot egy nyelven tartom. A pandas és a NumPy a táblás és numerikus műveletekhez kell. A Parquet hatékonyan tárolja a nagy flow-táblákat. A PyTorchot azért választottam, mert mindkét SSL modell ugyanazon a kereten megvalósítható. A scikit-learn csak skálázásra és metrikákra szolgál, nem Isolation Forest vagy hasonló detektorra. A Streamlit gyors elemzői felületet ad, a pytest a szerződéseket ellenőrzi, a GitHub pedig a verziókezelést.
- **FOGALMAK ÉS RÖVIDÍTÉSEK:** UI — User Interface — felhasználói felület · pytest — automatikus tesztkeretrendszer · NumPy — numerikus tömbkönyvtár
- **ÁTVEZETÉS:** Mutatom a tervezett felhasználói felület tényleges vázlatát.

---

## 14. dia — Tényleges felületi vázlat

- **ELMONDANDÓ SZÖVEG:** A tervezett felületen oldalsávból választom az adatkészletet, az előfeldolgozást, a modellfuttatást és a riasztásokat. A fő nézeten látom a betöltött fájlt, a pontszámtáblát, a szűrést és a rövid összefoglaló metrikákat. Ezt egy számpéldán mutatom be. A Streamlit alkalmazást a 2. félévben készítem el.
- **FOGALMAK ÉS RÖVIDÍTÉSEK:** UI — User Interface — felhasználói felület · MVP — Minimum Viable Product — első használható változat · AP — Average Precision — átlagos precision
- **ÁTVEZETÉS:** Nézzük a második féléves fejlesztési tervet.

---

## 15. dia — Második féléves fejlesztési terv

- **ELMONDANDÓ SZÖVEG:** A következő félévben hat mérföldkő mentén dolgozom. Először beszerzem és auditálom az adatot, majd reprodukálható előfeldolgozást készítek. Ezután implementálom és tanítom a modelleket, lefuttatom a kísérleteket, majd integrálom az alkalmazást. Végül tesztelést és dokumentációt készítek. A lépések egymásra épülnek. Pontos naptári dátumokat most nem találok ki.
- **FOGALMAK ÉS RÖVIDÍTÉSEK:** Milestone — mérföldkő · Roadmap — megvalósítási ütemterv
- **ÁTVEZETÉS:** Zárásként a kockázatokat és az összefoglalót mondom el.

---

## 16. dia — Kockázatok és összefoglalás

- **ELMONDANDÓ SZÖVEG:** A fő kockázatokat már most kezelem a tervben: az adatminőséget auditálással, a szivárgást független felosztással, a téves riasztásokat validációs küszöbbel, a gyenge általánosítást külön támadásértékeléssel, a számítást pedig méret- és időméréssel. A specifikáció és a technikai terv elkészült. A szintetikus POC a működési elvet igazolta. A teljes CIC-IDS2017 kísérlet és a felhasználói felület a 2. félév feladata. Köszönöm a figyelmet.
- **FOGALMAK ÉS RÖVIDÍTÉSEK:** POC — Proof of Concept — működési elvet igazoló prototípus · FPR — False Positive Rate — téves pozitív arány
- **ÁTVEZETÉS:** Várom a kérdéseket.
