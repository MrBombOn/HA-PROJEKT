---
title: "Presentation 2 — Kezdeti technikai javaslat (2026-ST-02)"
text-scale: 76%
h1-scale: 84%
h2-scale: 78%
h3-scale: 78%
table-scale: 68%
code-scale: 72%
quote-scale: 78%
math-scale: 82%
---

<!-- @slide 01 Címdia -->
<!-- @slide-theme slate cyan zinc -->
<!-- @set-align center -->
<!-- @set-width 88% -->

<!-- @space -->

# Hálózati anomáliák felismerése önfelügyelt gépi tanulással

<!-- @gap 2 -->

**Kezdeti technikai javaslat — Presentation 2**

<!-- @gap 1 -->

Horváth Ádám (`DJLZI4`) · Projekt: **2026-ST-02**  
Témavezető: Tamás STORCZ *(brief szerint)*

<!-- @gap 1 -->

1. prezentáció leadva: **2026-10-21** · Ma: a technikai megvalósítás terve

<!-- @space -->

<!-- @note -->
> **ELMONDANDÓ SZÖVEG:** Jó napot kívánok. Horváth Ádám vagyok, a projektem azonosítója 2026-ST-02. A témám a hálózati anomáliák felismerése önfelügyelt gépi tanulással. Ebben az előadásban a technikai megvalósítás tervét mutatom be: hogyan készítem elő az adatokat, hogyan tanítom a két modellt, hogyan ellenőrzöm az eredményeket, és hogyan épül fel a tervezett rendszer.
> **FOGALMAK ÉS RÖVIDÍTÉSEK:** SSL — Self-Supervised Learning — önfelügyelt tanulás
> **ÁTVEZETÉS:** Először azt mutatom meg, mi változott az első előadás óta.

---

<!-- @slide 02 Változások -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BB/BB/CD/CD/CD collapse -->
<!-- @set-align left -->

## Változások az első előadás óta

***

<!-- @contain -->
<!-- @set-align center -->

<!-- @scale 82% -->

| Korábbi terv | Jelenlegi terv |
| --- | --- |
| Isolation Forest is | Csak önfelügyelt modellek |
| Általános funkcionális kép | Konkrét adat- és modellterv |

***

<!-- @bg emerald-950/30 -->
<!-- @set-align left -->

### Témavezetői döntések

- Elfogadott projekt téma
- Kizárólagos önfelügyelt tanulás
- Isolation Forest eltávolítása

***

<!-- @bg cyan-950/30 -->
<!-- @set-align left -->

### Saját technikai döntéseim

- **CIC-IDS2017** primer benchmark
- Masked DAE + NeuTraL AD
- Teljes technikai megvalósítási terv

<!-- @note -->
> **ELMONDANDÓ SZÖVEG:** Az első előadás óta a témavezető három döntést rögzített: a projekt témája elfogadott, a rendszer kizárólag önfelügyelt tanulással dolgozik, és az Isolation Forest kikerült. A CIC-IDS2017 adathalmazt én választottam primer benchmarknak. Emellett én választottam a két SSL módszert, a Masked DAE-t és a NeuTraL AD-t, és ehhez készítettem el a technikai megvalósítási tervet.
> **FOGALMAK ÉS RÖVIDÍTÉSEK:** SSL — Self-Supervised Learning — önfelügyelt tanulás · Isolation Forest — klasszikus fa-alapú anomáliadetektor · CIC-IDS2017 — nyilvános hálózati forgalmi adathalmaz
> **ÁTVEZETÉS:** Nézzük az aktualizált specifikáció bemenetét, feldolgozását és kimenetét.

---

<!-- @slide 03 Specifikáció -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AAA/BCD/BCD/BCD collapse -->
<!-- @set-align left -->

## Aktualizált specifikáció

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

### Bemenet

- CSV / Parquet flow-tábla
- Numerikus forgalmi jellemzők
- Címkeoszlop a felosztáshoz

***

<!-- @bg cyan-950/30 -->
<!-- @set-align left -->

### Feldolgozás

- Ellenőrzés és tisztítás
- Normal-only tanítás
- Két betanított SSL modell

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

### Kimenet

- Anomáliapontszámok
- Megjelölt események
- Összehasonlító metrikák
- Exportálható eredmények

<!-- @note -->
> **ELMONDANDÓ SZÖVEG:** A specifikációm szerint a rendszer CSV vagy Parquet formátumú flow-adatot kap. A feldolgozás során ellenőrzöm és tisztítom az adatot, csak normál mintákon tanítok, majd két SSL modellt futtatok. A kimenet soronkénti anomáliapontszám, megjelölt eseménylista, összehasonlító metrikák és exportálható eredmény. A rendszer passzív: nem blokkol forgalmat.
> **FOGALMAK ÉS RÖVIDÍTÉSEK:** FR — Functional Requirement — funkcionális követelmény · NFR — Non-Functional Requirement — nem-funkcionális követelmény · Parquet — oszlopalapú táblázatos fájlformátum
> **ÁTVEZETÉS:** Most a konkrét adatfeldolgozási lépéseket mutatom meg.

---

<!-- @slide 04 Adatfeldolgozás -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BB/BB/CC/CC collapse -->
<!-- @set-align left -->

## Technikai adatfeldolgozási folyamat

***

<!-- @contain -->
<!-- @set-align center -->

<!-- @scale 82% -->
```mermaid
flowchart LR
  A[Nyers adatok] --> B[Oszlopellenőrzés]
  B --> C[Adattisztítás]
  C --> D[Felosztás]
  D --> E[Skálázás]
  E --> F[Modellbemenet]
```

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

- Hiányzó / érvénytelen értékek kezelése
- Duplikátumok szűrése
- Címke és azonosítók kizárása a modellbemenetből
- Csak numerikus jellemzők maradnak
- Skálázó `fit` csak a normál tanítóhalmazon

<!-- @note -->
> **ELMONDANDÓ SZÖVEG:** Az adatokat hat lépésben dolgozom fel. Először ellenőrzöm az oszlopokat, majd tisztítom a hiányzó és érvénytelen értékeket. Ezután felosztom a halmazokat, és csak a normál tanítóadatból illesztem a skálázót. A címkéket és az azonosítókat, például IP-címet vagy időbélyeget, nem adom modellbemenetnek. Így csökkentem a szivárgás kockázatát, és csak a tényleges forgalmi jellemzők maradnak.
> **FOGALMAK ÉS RÖVIDÍTÉSEK:** Leakage — adatszivárgás a tanításba · RobustScaler — medián és IQR alapú skálázó · fit — paraméterillesztés a tanítóadaton
> **ÁTVEZETÉS:** Ehhez meg kell érteni, mit jelent az önfelügyelt tanulás a gyakorlatban.

---

<!-- @slide 05 SSL -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BC/BC/BC collapse -->
<!-- @set-align left -->

## Önfelügyelt tanulás

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

### Hálózati példa

- Egy flow: időtartam, csomagszám, átlagos csomagméret
- A modell a jellemzők közti összefüggést tanulja
- A tanulójel az adatból keletkezik, nem támadáscímkéből

***

<!-- @bg cyan-950/30 -->
<!-- @set-align left -->

### Három irány röviden

- **Felügyelt:** támadáscímkét jósol
- **Klasszikus felügyelet nélküli:** sűrűség / izoláció
- **Önfelügyelt (SSL):** saját feladat az adatból
- Itt az SSL-t választom, mert a tanítási cél a forgalomból jön

<!-- @note -->
> **ELMONDANDÓ SZÖVEG:** Az önfelügyelt tanulásban a modell a saját adatából kap feladatot. Egy flow-nál például az időtartam, a csomagszám és az átlagos csomagméret összefüggéseiből tanulok. A benchmark címkéit a normál tanító- és validációs minták kiválasztásához, valamint a teszt kiértékeléséhez használom. A címke nem a SSL célfüggvényének jósolt kimenete.
> **FOGALMAK ÉS RÖVIDÍTÉSEK:** SSL — Self-Supervised Learning — önfelügyelt tanulás · Flow — hálózati kapcsolat összefoglalója · Label — címke a felosztáshoz és kiértékeléshez
> **ÁTVEZETÉS:** Az első konkrét modellem a Masked Denoising Autoencoder.

---

<!-- @slide 06 Masked DAE -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BB/BB/CD/CD/CD collapse -->
<!-- @set-align left -->

## Masked Denoising Autoencoder

***

<!-- @contain -->
<!-- @set-align center -->

<!-- @scale 78% -->
```mermaid
flowchart LR
  A[Eredeti] --> B[Maszk / zaj]
  B --> C[Enkóder]
  C --> D[Belső rep.]
  D --> E[Dekóder]
  E --> F[Helyreállítás]
```

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

### Illusztratív példa

| | Értékek |
| --- | --- |
| Eredeti | `[12, 80, 34]` |
| Korrumpált | `[12, 0, 34]` |
| Helyreállított | `[13, 78, 33]` |

***

<!-- @bg cyan-950/30 -->
<!-- @set-align left -->

### Tanítás vs következtetés

- Tanítás: rontott bemenet, tiszta cél
- Következtetés: tiszta bemenet
- Pontszám: helyreállítási hiba
- Teljes vektor visszaállítása

<!-- @note -->
> **ELMONDANDÓ SZÖVEG:** Az első modellként egy Masked Denoising Autoencodert választottam. A tanítás során a normális hálózati adatok bizonyos értékeit szándékosan eltakarom vagy módosítom. A modell megtanulja helyreállítani az eredeti adatokat. Ehhez először egy belső leírást készít a bemenetről, majd ebből próbálja visszaállítani az eredeti értékeket. A tanítás után már teljes adatokat adok a modellnek. Ha a helyreállított és az eredeti adat között nagy az eltérés, az eseményt gyanúsként jelölhetem meg. A hibát átlagos négyzetes hibával mérem.
> **FOGALMAK ÉS RÖVIDÍTÉSEK:** AE — Autoencoder — automatikus kódoló · Masked DAE — Masked Denoising Autoencoder — maszkolt zajálló autoencoder · MSE — Mean Squared Error — átlagos négyzetes hiba · Enkóder / Dekóder — tömörítő / visszaállító háló
> **ÁTVEZETÉS:** A második modellem egészen más elven dolgozik.

---

<!-- @slide 07 NeuTraL AD -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BB/BB/CD/CD/CD collapse -->
<!-- @set-align left -->

## NeuTraL AD

***

<!-- @contain -->
<!-- @set-align center -->

<!-- @scale 78% -->
```mermaid
flowchart LR
  A[Eredeti x] --> B[Tanult átalakítások]
  B --> C[Közös enkóder]
  C --> D[Reprezentációk]
  D --> E[Hasonlóság]
  E --> F[Pontszám]
```

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

### Illusztratív nézetek

| Nézet | Példa vektor |
| --- | --- |
| Eredeti | `[0.2, 0.8]` |
| Átalakítás 1 | `[0.3, 0.7]` |
| Átalakítás 2 | `[0.1, 0.9]` |

***

<!-- @bg cyan-950/30 -->
<!-- @set-align left -->

### Működési elv

- Több tanulható átalakítás
- Közös neurális kódoló
- Eredeti és változatok összevetése
- Pontszám a hasonlóságokból
- Nem rekonstrukciós modell

<!-- @note -->
> **ELMONDANDÓ SZÖVEG:** A második modellként a NeuTraL AD módszert választottam. Az eredeti flow-adatból több tanulható átalakítást készítek, majd egy közös enkóderrel belső reprezentációkat számolok. A modell azt tanulja meg, hogy az eredeti minta és a saját átalakításai hasonlóak maradjanak, miközben a különböző átalakítások megkülönböztethetők legyenek. Ha egy új esemény megsérti ezt a viszonyrendszert, magas anomáliapontszámot kap. Ez nem támadáscímkéken tanuló osztályozó, és nem autoencoderes helyreállítás.
> **FOGALMAK ÉS RÖVIDÍTÉSEK:** NeuTraL AD — Neural Transformation Learning for Anomaly Detection — neurális átalakítás-tanulás anomáliadetektáláshoz · DCL — Deterministic Contrastive Loss — determinisztikus kontrasztív veszteség · Cosine similarity — koszinusz-hasonlóság
> **ÁTVEZETÉS:** Nézzük meg, miért pont ezt a két módszert hasonlítom össze.

---

<!-- @slide 08 Modellválasztás -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AB/CC collapse -->
<!-- @set-align left -->

## Modellválasztás és összehasonlítás

***

<!-- @contain -->
<!-- @set-align center -->

<!-- @scale 80% -->

| Szempont | Masked DAE | NeuTraL AD |
| --- | --- | --- |
| Tanulási cél | helyreállítás | átalakítás + hasonlóság |
| Pontszám | rekonstrukciós hiba | kontrasztív pontszám |
| Magyarázhatóság | jellemzőnkénti eltérés | geometriai illeszkedés |
| Várható költség | közepes | közepes–magasabb |
| Fő korlát | maszkérzékenység | több nézet tanítása |

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

### Összehasonlítási szabály

- Két eltérő SSL-elv, azonos adat és szabályok
- Nincs előre győztes; a mérés dönt
- Bonyolultabb architektúrát nem választok automatikusan

<!-- @note -->
> **ELMONDANDÓ SZÖVEG:** A Masked DAE-t azért választottam, mert a helyreállítási hiba közvetlenül értelmezhető. A NeuTraL AD-t azért, mert tanult átalakításokkal, címke nélküli összehasonlítással dolgozik. A két megközelítést ugyanazon az adaton és ugyanazokkal a szabályokkal fogom összehasonlítani. Nem hirdetek előre győztest. A várható tulajdonságokat a szakirodalmi áttekintés alapján rögzítettem; a tényleges sorrendet csak a 2. féléves mérések dönthetik el.
> **FOGALMAK ÉS RÖVIDÍTÉSEK:** SSL — Self-Supervised Learning — önfelügyelt tanulás · POC — Proof of Concept — működési elvet igazoló prototípus
> **ÁTVEZETÉS:** Most a konkrét adathalmazt és a skálázást mutatom meg.

---

<!-- @slide 09 CIC-IDS2017 -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BB/BB/CD/CD/CD collapse -->
<!-- @set-align left -->

## CIC-IDS2017 és konkrét adatok

***

<!-- @contain -->
<!-- @set-align center -->

<!-- @scale 68% -->

| Jellemző | Példa | Egység |
| --- | --- | --- |
| Flow Duration | `120000` | µs |
| Total Packets | `48` | db |
| Total Bytes | `3200` | B |

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

### Modellbemenet

- Numerikus jellemzők
- Címke: felosztás / kiértékelés
- IP, Flow ID, Timestamp: kizárva

***

<!-- @bg cyan-950/30 -->
<!-- @set-align left -->

### Skálázás

- **RobustScaler**
- Paraméterek csak `train_normal`-on
- Ismert adatkorlátok dokumentálva

<!-- @note -->
> **ELMONDANDÓ SZÖVEG:** Primer benchmarknak a CIC-IDS2017 adathalmazt választottam. Egy sor egy kapcsolat összefoglalója: időtartam, csomagszám, bájtmennyiség és átlagos csomagméret. A modellbe csak a numerikus jellemzők mennek be. A címkét a felosztáshoz és a kiértékeléshez használom. A skálázást RobustScalerrel végzem, és a paramétereket csak a normál tanítóhalmazon illesztem. Az adathalmaz ismert korlátait dokumentálom; a javított kiadás szakmai javaslat, nem külön témavezetői jóváhagyás.
> **FOGALMAK ÉS RÖVIDÍTÉSEK:** CIC-IDS2017 — nyilvános IDS benchmark adathalmaz · RobustScaler — medián/IQR skálázó · Feature — bemeneti jellemző
> **ÁTVEZETÉS:** A pontszámból döntési küszöböt kell képeznem.

---

<!-- @slide 10 Pontszám és küszöb -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BB/BB/CD/CD/CD collapse -->
<!-- @set-align left -->

## Anomáliapontszám és küszöbérték

***

<!-- @contain -->
<!-- @set-align center -->

<!-- @scale 84% -->

| Esemény | Pontszám | Küszöb `0.50` | Döntés |
| --- | --- | --- | --- |
| A | `0.12` | alatt | normál |
| B | `0.24` | alatt | normál |
| C | `0.83` | felett | **megjelölve** |

*Minden érték illusztratív*

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

### Kétféle pontszám

- DAE: helyreállítási hiba
- NeuTraL: kontrasztív pontszám
- Külön skála → külön küszöb

***

<!-- @bg cyan-950/30 -->
<!-- @set-align left -->

### Kalibrálás

- Küszöb: külön `val_normal`
- Tervezett cél-FPR a validáción
- Mért FPR a független teszten
- A pontszám nem valószínűség

<!-- @note -->
> **ELMONDANDÓ SZÖVEG:** Mindkét modellhez saját anomáliapontszámot számolok. A Masked DAE-nél a helyreállítási hiba, a NeuTraL AD-nél a kontrasztív pontszám a döntés alapja. A két skála különböző, ezért mindkét modellhez külön küszöböt kalibrálok a normál validációs mintákon. A dián az A és B esemény a 0.50-es illusztratív küszöb alatt marad, a C felette van, ezért megjelölöm. A pontszám nem támadási valószínűség. A cél-FPR a validációs beállítás, a mért FPR pedig a teszthalmazon derül ki.
> **FOGALMAK ÉS RÖVIDÍTÉSEK:** FPR — False Positive Rate — téves pozitív arány · Threshold — küszöbérték · val_normal — külön normál validációs halmaz
> **ÁTVEZETÉS:** Nézzük, hogyan ellenőrzöm tudományosan a teljesítményt.

---

<!-- @slide 11 Kiértékelés -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AAA/BCD/BCD/BCD collapse -->
<!-- @set-align left -->

## Tudományos kiértékelés

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

### Adatszerepek

- **Tanítóhalmaz** → modelltanítás
- **Validáció** → küszöbkalibrálás
- **Független teszt** → végső mérés

***

<!-- @bg cyan-950/30 -->
<!-- @set-align left -->

### Metrikák

- Recall / TPR
- FPR
- AUROC
- Average Precision

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

### Szabályok

- Teszt ≠ hangolás
- Accuracy kevés
- AP ≠ trapéz PR-AUC
- Időalapú split tervezett

<!-- @note -->
> **ELMONDANDÓ SZÖVEG:** A tanítóhalmazon tanítom a modelleket, a validációs halmazon állítom a küszöböt, és a független teszthalmazon mérek. Ha például 100 támadásból 80-at találok meg, a recall 80 százalék. Emellett nézem a téves pozitív arányt, az AUROC-ot és az Average Precisiont. Az accuracy önmagában félrevezető lehet ritka támadásnál. A teszthalmaz nem befolyásolhatja a modellválasztást vagy a küszöbkalibrálást.
> **FOGALMAK ÉS RÖVIDÍTÉSEK:** TPR — True Positive Rate — valódi pozitív arány · AP — Average Precision — átlagos precision · AUROC — Area Under ROC Curve — ROC-görbe alatti terület · PR-AUC — Precision–Recall AUC — PR-görbe alatti terület
> **ÁTVEZETÉS:** Most a moduláris rendszerarchitektúrát mutatom meg.

---

<!-- @slide 12 Architektúra -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AB/CC collapse -->
<!-- @set-align left -->

## Moduláris rendszerarchitektúra

***

<!-- @contain -->
<!-- @set-align center -->

<!-- @scale 70% -->
```mermaid
flowchart LR
  A[CSV/Parquet] --> B[Validáció]
  B --> C[Preprocess]
  C --> D[Masked DAE]
  C --> E[NeuTraL AD]
  D --> F[Score / küszöb]
  E --> F
  F --> G[Streamlit UI]
```

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

### Mentett artefaktok · **TERVEZETT**

- Előfeldolgozási konfiguráció
- Modellparaméterek (PyTorch)
- Kalibrált küszöbök
- Tanítás ≠ következtetés
- Eredményexport

<!-- @note -->
> **ELMONDANDÓ SZÖVEG:** A tervezett rendszer moduláris. Az adatok CSV vagy Parquet tárból jönnek, majd validálom és előkészítem őket. Ezután párhuzamosan futtatható a két PyTorch modell. A pontszámokat, küszöböket és metrikákat külön kiértékelő modul kezeli, végül a Streamlit felületen jelennek meg az eredmények. Elmentem az előfeldolgozási konfigurációt, a modellparamétereket és a kalibrált küszöböket. A tanítás és a következtetés felelősségét szétválasztom.
> **FOGALMAK ÉS RÖVIDÍTÉSEK:** UI — User Interface — felhasználói felület · PyTorch — mélytanuló keretrendszer · Streamlit — Python webes felületkészítő
> **ÁTVEZETÉS:** Nézzük, milyen technológiákat és miért választottam.

---

<!-- @slide 13 Technológiák -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BC/BC/BC collapse -->
<!-- @set-align left -->

## Technológiák és indoklásuk

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

### Adat és tanulás

- **Python** — egységes fő nyelv
- **pandas / NumPy** — tábla- és tömbműveletek
- **Parquet** — hatékony tárolás
- **PyTorch** — mindkét SSL modell
- **scikit-learn** — skálázás és metrikák

***

<!-- @bg cyan-950/30 -->
<!-- @set-align left -->

### Felület és minőség

- **Streamlit** — gyors elemzői UI
- **pytest** — automatikus tesztek
- **GitHub** — verziókezelés
- scikit-learn: **nem** klasszikus detektor

<!-- @note -->
> **ELMONDANDÓ SZÖVEG:** A Python azért alkalmas, mert az egész folyamatot egy nyelven tartom. A pandas és a NumPy a táblás és numerikus műveletekhez kell. A Parquet hatékonyan tárolja a nagy flow-táblákat. A PyTorchot azért választottam, mert mindkét SSL modell ugyanazon a kereten megvalósítható. A scikit-learn csak skálázásra és metrikákra szolgál, nem Isolation Forest vagy hasonló detektorra. A Streamlit gyors elemzői felületet ad, a pytest a szerződéseket ellenőrzi, a GitHub pedig a verziókezelést.
> **FOGALMAK ÉS RÖVIDÍTÉSEK:** UI — User Interface — felhasználói felület · pytest — automatikus tesztkeretrendszer · NumPy — numerikus tömbkönyvtár
> **ÁTVEZETÉS:** Mutatom a tervezett felhasználói felület tényleges vázlatát.

---

<!-- @slide 14 Felületi vázlat -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AB/CC collapse -->
<!-- @set-align left -->

## Tényleges felületi vázlat

***

<!-- @bg slate-950/40 -->
<!-- @set-align left -->

### Menü

- Adatkészlet
- Előfeldolgozás
- Modellek
- Riasztások
- Export

***

<!-- @bg cyan-950/25 -->
<!-- @set-align left -->

### TERVEZETT FELHASZNÁLÓI FELÜLET

`CIC-IDS2017_sample.parquet` · 2 modell · illusztratív

<!-- @scale 74% -->

| ID | Pontszám | Jelölés |
| --- | --- | --- |
| 1042 | 0.83 | gyanús |
| 1043 | 0.21 | normál |
| 1044 | 0.77 | gyanús |

<!-- @note -->
> **ELMONDANDÓ SZÖVEG:** A tervezett felületen oldalsávból választom az adatkészletet, az előfeldolgozást, a modellfuttatást és a riasztásokat. A fő nézeten látom a betöltött fájlt, a pontszámtáblát, a szűrést és a rövid összefoglaló metrikákat. Ez egy tényleges képernyővázlat, nem folyamatábra. Minden szám csak illusztráció. A Streamlit alkalmazás a 2. félévben készül el.
> **FOGALMAK ÉS RÖVIDÍTÉSEK:** UI — User Interface — felhasználói felület · MVP — Minimum Viable Product — első használható változat · AP — Average Precision — átlagos precision
> **ÁTVEZETÉS:** Nézzük a második féléves fejlesztési tervet.

---

<!-- @slide 15 Fejlesztési terv -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BC/BC/BC collapse -->
<!-- @set-align left -->

## Második féléves fejlesztési terv

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

### Mérföldkövek

1. **M1** Adatbeszerzés és audit
2. **M2** Reprodukálható előfeldolgozás
3. **M3** Modellimplementáció és tanítás
4. **M4** Kísérletek és kiértékelés
5. **M5** Alkalmazásintegráció
6. **M6** Tesztelés és dokumentáció

***

<!-- @bg cyan-950/30 -->
<!-- @set-align left -->

### Függőségek

- M2 ← M1
- M3 ← M2
- M4 ← M3
- M5 ← M3 + M4
- M6 ← M5
- Nincs kitalált naptári határidő

<!-- @note -->
> **ELMONDANDÓ SZÖVEG:** A következő félévben hat mérföldkő mentén dolgozom. Először beszerzem és auditálom az adatot, majd reprodukálható előfeldolgozást készítek. Ezután implementálom és tanítom a modelleket, lefuttatom a kísérleteket, majd integrálom az alkalmazást. Végül tesztelést és dokumentációt készítek. A lépések egymásra épülnek. Pontos naptári dátumokat most nem találok ki.
> **FOGALMAK ÉS RÖVIDÍTÉSEK:** Milestone — mérföldkő · Roadmap — megvalósítási ütemterv
> **ÁTVEZETÉS:** Zárásként a kockázatokat és az összefoglalót mondom el.

---

<!-- @slide 16 Kockázatok -->
<!-- @slide-theme slate cyan zinc -->
<!-- @layout AA/BC/BC/BC collapse -->
<!-- @set-align left -->

## Kockázatok és összefoglalás

***

<!-- @bg rose-950/25 -->
<!-- @set-align left -->

### Kockázat → válasz

- Adatminőség → audit és tisztítás
- Szivárgás → független felosztás
- Téves riasztás → validációs küszöb
- Gyenge általánosítás → külön támadásértékelés
- Számítás → méret- és időmérés

***

<!-- @bg slate-900/25 -->
<!-- @set-align left -->

### Állapot

- Kész: specifikáció és technikai terv
- Igazolva: szintetikus POC
- Hátra: CIC-kísérlet és UI
- Források: `docs/references.md`

<!-- @note -->
> **ELMONDANDÓ SZÖVEG:** A fő kockázatokat már most kezelem a tervben: az adatminőséget auditálással, a szivárgást független felosztással, a téves riasztásokat validációs küszöbbel, a gyenge általánosítást külön támadásértékeléssel, a számítást pedig méret- és időméréssel. A specifikáció és a technikai terv elkészült. A szintetikus POC a működési elvet igazolta. A teljes CIC-IDS2017 kísérlet és a felhasználói felület a 2. félév feladata. Köszönöm a figyelmet.
> **FOGALMAK ÉS RÖVIDÍTÉSEK:** POC — Proof of Concept — működési elvet igazoló prototípus · FPR — False Positive Rate — téves pozitív arány
> **ÁTVEZETÉS:** Várom a kérdéseket.
