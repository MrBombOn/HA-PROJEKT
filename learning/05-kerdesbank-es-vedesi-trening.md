# 05 — Védési kérdésbank (30 kérdés) és 10 perces szóbeli tréning

---

## A. 30 védési kérdés és mintaválasz (témavezető, oktató, discussant)

### I. Önfelügyelt tanulás (SSL) és modellválasztás

1. **Miért vezettétek ki az Isolation Forestet, ha a P1-ben még szerepelt?**  
   *Válasz:* A projekt fókusza kizárólag az önfelügyelt tanulás (SSL). Az Isolation Forest klasszikus fa-alapú outlier detektor, nem tanul reprezentációt és más szoftveres keretrendszerben futna. A két eltérő SSL-irány (Masked DAE és NeuTraL AD) összevetése közös PyTorch alapon sokkal tisztább tudományos összehasonlítás.  
   *Ne mondd:* „Mert az Isolation Forest rossz.” (Nem rossz, hanem módszertanilag nem SSL.)

2. **Miben önfelügyelt (*self-supervised*) egy Masked Denoising Autoencoder, és miben különbözik egy sima PCA-tól vagy sima AE-től?**  
   *Válasz:* A PCA csak lineáris varianciairányokat keres és nem használ önfelügyelt pretext feladatot. A Masked DAE véletlenül kitakarja a flow-jellemzők egy részét, és a megmaradó oszlopokból építi vissza a tiszta vektort — így az adat maga generálja a korrupció–helyreállítás tanulójelét.

3. **Mi az a NeuTraL AD, és miért éppen ezt választottátok második modellnek?**  
   *Válasz:* Qiu et al. (ICML 2021) táblázatos és kiberbiztonsági anomáliadetektálásra tervezett módszere. Nem kézzel tippelt augmentációkat használ, hanem $K$ neurális transzformációt tanít meg az enkóderrel együtt Determinisztikus Kontrasztív Veszteséggel (DCL), és maga a DCL adja közvetlenül az anomáliapontszámot.

4. **Miért nehéz kontrasztív tanulást alkalmazni táblázatos flow-adaton a képekhez képest?**  
   *Válasz:* Képeknél a forgatás vagy kivágás megőrzi a szemantikát; táblázatos flow-soroknál nincs térbeli szomszédság, és egy rossz kézi oszlopmódosítás (pl. TCP flagek önkényes változtatása) valódi támadásnak látszó, érvénytelen flow-t csinálhat. Ezért értékes a NeuTraL AD tanult transzformációja (Wang et al., 2024).

5. **Miben különbözik a NeuTraL AD a SCARF-tól vagy a SimCLR-től?**  
   *Válasz:* A SimCLR/SCARF a batch többi elemét használja negatív mintaként (InfoNCE), és eredetileg downstream osztályozás előtanítására készült. A NeuTraL AD ugyanannak a mintának a $K$ tanult transzformált nézetét hasonlítja össze egymással és az eredetivel, ezért a tesztidőben nincs szüksége negatív mintákra vagy utólagos k-NN keresésre.

6. **Melyik modell lesz a jobb a CIC-IDS2017-en?**  
   *Válasz:* Nincs előre kihirdetett győztes (`ADR-003`). Eltérő indukciós torzításuk van: a Masked DAE az input-korrelációkra, a NeuTraL AD a látens invarianciára érzékeny. A rangsort a 2. félév egységes kísérletei döntik el.

7. **Miért nincs szükség emberi támadáscímkére a két modell tanításakor?**  
   *Válasz:* Mindkét modell csak a normál (`BENIGN`) forgalomból tanul önfelügyelt pretext feladattal. A támadáscímkék kizárólag a végső `test` és LOAFO kiértékeléshez kellenek.

8. **Hogyan ad magyarázatot az elemzőnek egy SSL-modell?**  
   *Válasz:* A Masked DAE minden bemeneti oszlopra kiszámolja a négyzetes rekonstrukciós hibát $(x_j - \hat{x}_j)^2$, így meg tudjuk jeleníteni a top-5 legjobban eltérő jellemzőt (`FR-19`). A NeuTraL AD alapból egyetlen globális DCL-pontszámot ad, ezt a UI külön jelzi, nem talál ki hamis magyarázatot.

9. **Mi történik, ha a 2. félévben a NeuTraL AD vagy a Masked DAE számításigénye túl nagy lesz CPU-n?**  
   *Válasz:* Csökkenthetjük a rejtett rétegek méretét, a batch-et, vagy dokumentált CIC-subsetet használunk. Ha mégis modellcserére lenne szükség, az új modell is **kizárólag SSL lehet** (pl. SCARF-InfoNCE vagy SubTab), külön ADR-módosítással és témavezetői jóváhagyással — klasszikus IF/OCSVM/PCA-ra sosem esünk vissza.

10. **Miért nem használtok Graph-SSL vagy nyers PCAP Transformer SSL modellt (pl. Koukoulis et al., 2025)?**  
    *Válasz:* A PCAP Transformer nyers csomagsorozatokat, a Gráf-SSL pedig teljes IP-gráfot igényel. A mi projektünk táblázatos CICFlowMeter flow-rekordokra épülő MVP, de a irodalmi térképben dokumentáltuk ezeket jövőbeli irányként.

### II. Adathalmaz (CIC-IDS2017) és adatminőség

11. **Milyen adathalmazt használtok és mi a státusza?**  
    *Válasz:* A **CIC-IDS2017** (Sharafaldin et al., 2018) a jóváhagyott primer benchmark (`ADR-002`). 5 napos forgalom (~2,83M flow, 80+ jellemző), hétfőn tisztán `BENIGN`, keddtől péntekig 14 támadásosztállyal.

12. **Mik a CIC-IDS2017 ismert hibái a szakirodalomban?**  
    *Válasz:* Engelen et al. (2021) és Liu et al. (2022) kimutatták, hogy az eredeti CICFlowMeter az első TCP `FIN`-nél lezárta a flow-t, így >25% tartalmatlan „TCP appendix” töredék jött létre, rosszul kezelte az `RST`-t, és időablakos címkézési hibák is voltak. Ezért az Engelen-javított kiadást preferáljuk, és szigorú tisztítást végzünk.

13. **Milyen konkrét szennyeződések vannak a CIC-IDS2017 CSV-kben, és hogyan kezeled?**  
    *Válasz:* Vezető szóközök az oszlopnevekben, `Infinity` és `NaN` értékek nulla időtartamú flow-knál, valamint duplikátumok. A pipeline whitespace-t tisztít, az `Inf`-et `NaN`-ná alakítja, majd kizárólag a `train_normal` mediánjával és kvantilis-határaival imputál/clippel.

14. **Miért kell eltávolítani a `Flow ID`, `Source IP`, `Destination IP` és `Timestamp` oszlopokat?**  
    *Válasz:* Mert közvetlen adatszivárgást okoznának: a modell nem a forgalmi viselkedést tanulná meg, hanem egyszerűen megtanulná a támadó labor-IP-t vagy a támadás időpontját.

15. **Milyen eloszláseltolódási (*distribution shift*) kockázat van a CIC-IDS2017-ben?**  
    *Válasz:* A hétfői `BENIGN` nap forgalmi profilja enyhén eltérhet a kedd–pénteki `BENIGN` forgalomtól. Ha csak hétfőn tanítunk és kedd–pénteken tesztelünk, a napi shift emelheti a téves riasztásokat — ezért ezt a 2. félév M2-ben kifejezetten mérjük, és időblokkos `BENIGN` validációval vizsgáljuk.

### III. Szivárgásvédelem, küszöb és metrikák

16. **Hogyan garantálod, hogy semmilyen támadás ne kerüljön a tanításba?**  
    *Válasz:* `FR-07` alapján a `train_normal` csak `BENIGN` címkéjű sorokat tartalmazhat, és futási időben hard assertion (`assert n_attack_in_train == 0`) állítja le a programot, ha egyetlen támadó vagy ismeretlen sor is bekerülne.

17. **Miért baj, ha a `StandardScaler.fit()` az egész adathalmazon fut le split előtt?**  
    *Válasz:* Mert akkor a `test` halmaz átlaga, szórása vagy kvantilisei beszivárognak a tanításba (*preprocessing leakage*), ami mesterségesen javítja a teszteredményt. Nálunk `fit` csak `train_normal`-on fut, `val_normal` és `test` csak `transform`-ot kap.

18. **Hogyan választjátok ki a riasztási küszöböt ($\tau$)? Miért nem mondjátok egyszerűen, hogy „99. percentilis”?**  
    *Válasz:* Az `ADR-004` szerint a tanítástól független `val_normal` pontszámokon előre rögzített FPR-célokat (pl. $0{,}5\%, 1\%, 2\%, 5\%$) vizsgálunk, és alapértelmezettként $\text{FPR}_{\text{val}} = 1\%$ mellett rögzítjük $\tau$-t. Így van mögötte üzemeltetői FPR-költségvetés, és a `test` halmazon egyáltalán nincs küszöbhangolás.

19. **Miért nem az Accuracy a fő metrika?**  
    *Válasz:* A ritka támadások (pl. Infiltration, Web, Heartbleed) aránya <1%. Egy mindenre normált jósló dummy modell is 99%+ accuracy-t ér el, nulla hasznossággal. Ezért **PR-AUC**, **AUROC** és **TPR @ rögzített FPR** (1%) a fő metrikánk.

20. **Mi az a LOAFO, és miért fontos?**  
    *Válasz:* *Leave-One-Attack-Family-Out* (`FR-15`): egy teljes támadáscsaládot kiveszünk minden fejlesztői döntésből és hiperparaméter-ellenőrzésből, és csak a végső jelentésben teszteljük rajta a modelleket. Ez mutatja meg a valódi, korábban nem látott támadásokra való általánosítást.

21. **Milyen mért CIC-eredményeitek vannak már?**  
    *Válasz:* Jelenleg még **nincsenek** mért CIC-IDS2017 benchmark-eredményeink (`BR-10`: tervezett ≠ mért). A teljes CIC-mérés a 2. félév M3–M4 mérföldköve; most egy szintetikus SSL füstteszt (`poc/`) igazolja a pipeline-logikát.

### IV. Technológiai stack, UI, hatókör és projektmenedzsment

22. **Miért PyTorch, ha a `scikit-learn` egyszerűbb?**  
    *Válasz:* A `scikit-learn` nem támogat modern önfelügyelt neurális architektúrákat (Masked DAE, NeuTraL AD). Nálunk a `scikit-learn` kizárólag a skálázásra és a metrikák kiszámítására szorítkozik.

23. **Miért Parquet a köztes adat tárolására?**  
    *Válasz:* Oszlopos bináris formátum, amely a 78+ oszlopos CIC-adatokat sokkal gyorsabban és kisebb helyen tárolja, mint a CSV, és megőrzi a numerikus típusokat.

24. **Miért Streamlit a tervezett UI, és mi a tartalék?**  
    *Válasz:* Egyfelhasználós elemzői MVP-hez a Streamlit adja a leggyorsabb, átlátható 4-lépéses munkafolyamatot (`Dataset → Preprocess → Run/Compare → Alerts`). Ha a UI veszélyeztetné a kötelező SSL-kísérleteket, CLI + CSV/JSON export a dokumentált tartalék.

25. **Tud-e a rendszer IP-t blokkolni vagy tűzfalszabályt írni, ha nagy az anomáliapontszám?**  
    *Válasz:* Nem, kifejezetten tiltott (`ADR-001`, `UC-06`, `FR-18`). Ez egy passzív elemzői döntéstámogató eszköz, nincs hálózati beavatkozási végpontja.

26. **Miért nem használtok céges (pl. gyakornoki) hálózati forgalmat?**  
    *Válasz:* Adatvédelmi és jogosultsági okokból (`BR-11`): a projekt reprodukálhatóan publikus benchmarkra (CIC-IDS2017) épül, érzékeny belső forgalom nem kerülhet a repóba.

27. **Hol követitek a feladatokat? Trello vagy GitHub Projects?**  
    *Válasz:* **GitHub Projects**-ben, mert közvetlenül integrálódik a repó issue-ival és pull requestjeivel (a korai jelentkezésben még Trello szerepelt, ezt később lecseréltük).

28. **Mi van a Git-repóban és mi marad kizárólag helyben?**  
    *Válasz:* A kód, specifikáció, ADR-ek, prezentációk és a `learning/` csomag a repóban van; a nyers/feldolgozott CIC-CSV/Parquet fájlok és a tanított `.pt` modellbinárisok `.gitignore` alatt maradnak.

29. **Hogyan biztosítjátok a kódminőséget és a reprodukálhatóságot a 2. félévben?**  
    *Válasz:* YAML-konfigurációk, rögzített seedek, több seedes futtatás, `ruff` lintelés és `pytest` automatizált szivárgásellenes / normal-only tesztek.

30. **Milyen hibákra figyelnél egy diáktársad munkájában *discussant*-ként?**  
    *Válasz:* Adatszivárgás (skálázó fit az egész adaton, ID/IP oszlop bent hagyása), accuracy használata ritka osztályokon, a teszthalmazon hangolt küszöb, vagy nem ellenőrzött/kitalált számok.

---

## B. 10 perces szóbeli főpróba (Presentation 2 — 13 dia)

| Idő | Diák | Fő üzenet (amit a közönségnek mondasz) |
| --- | --- | --- |
| **0:00–0:45** | 1–2 | Üdvözlés, 2026-ST-02 jóváhagyva, CIC-IDS2017 jóváhagyva, P1 óta kivezettük az IF-et → kizárólagos SSL. |
| **0:45–2:00** | 3–4 | Miért SSL táblázatos flow-n (Wang 2024), miért zártuk ki a klasszikus modelleket, irodalmi térkép. |
| **2:00–4:30** | 5–7 | **Masked DAE** (maszkolt rekonstrukció + top-5 reziduum) vs **NeuTraL AD** (tanult transzformációk + DCL). Nincs előre győztes! |
| **4:30–6:30** | 8–10 | CIC-IDS2017 + Engelen (2021) hibák, szivárgásmentes split, `val_normal` 1% FPR küszöb, PR-AUC + TPR@FPR + LOAFO. |
| **6:30–8:30** | 11–12 | Rendszerarchitektúra Mermaid végigkövetése, PyTorch + Parquet + Streamlit 4 lépése, nulla blokkolás. |
| **8:30–9:30** | 13 | Kockázatok (SSL-only tartalék!), M1–M6 ütemterv, GitHub Projects, lezárás és kérdések várása. |

---

## C. „5 perc indulás előtt” — Puskázó 2026-12-02 reggelre

1. **1 mondatos pitch:** *„Kizárólag önfelügyelt (SSL) hálózati flow-anomáliadetektáló architektúrát terveztem jóváhagyott CIC-IDS2017 adatra, két eltérő PyTorch modellel — Masked DAE-val és NeuTraL AD-vel —, szivárgásmentes validációs küszöbkalibrálással és zéró hálózati blokkolással.”*
2. **Tiltott szavak / állítások:** „Isolation Forest”, „PCA tartalék”, „van már 98%-os CIC-eredményünk”, „blokkolja a tűzfalat”, „99. percentilis hasraütéssel”, „Trello”.
3. **3 biztos aduász válasz:**
   - *Miért kizárólagos SSL?* Módszertani tisztaság + közös PyTorch reprezentációtanulás (`ADR-003`).
   - *Miért óvatosak vagyunk a CIC-IDS2017-tel?* Engelen et al. (2021) >25% TCP appendix hibát tárt fel; verziót rögzítünk, `Flow ID`/IP/`Timestamp`-ot tiltunk (`ADR-002`).
   - *Hogyan lesz küszöb és mérés?* `val_normal` 1% FPR cél (`ADR-004`), teszten PR-AUC + TPR@1%FPR + LOAFO holdout.
4. **Testtartás:** Nézz a teremre, ne olvasd fel a kivetítőt, a telefonos `@note` csak vázlatpont!
