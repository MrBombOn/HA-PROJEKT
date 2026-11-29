# 05 — Védési kérdésbank (45 kérdés) és 10 perces szóbeli tréning

Ez a dokumentum **45 ellenőrzött, témakörönként csoportosított védési kérdést és mintaválaszt** tartalmaz a `2026-ST-02` projekt (P1-revised + Presentation 2) védelméhez (AC-19).

---

## A. 45 védési kérdés és mintaválasz (témavezető, oktató, discussant)

### I. Önfelügyelt tanulás (SSL) és modellválasztás (1–12)

1. **Miért vezettétek ki az Isolation Forestet, ha a P1-ben még szerepelt?**  
   *Válasz:* A végleges projektirány kizárólag az önfelügyelt tanulásra (SSL) fókuszál (`ADR-003`). Az Isolation Forest klasszikus fa-alapú outlier detektor, nem tanul reprezentációt. Két eltérő SSL-paradigma (Masked DAE és NeuTraL AD) összevetése közös PyTorch alapon tisztább tudományos összehasonlítás.  
   *Ne mondd:* „Mert az Isolation Forest rossz.” (Nem rossz, hanem módszertanilag nem SSL.)

2. **Miben önfelügyelt (*self-supervised*) egy Masked Denoising Autoencoder, és miben különbözik egy sima PCA-tól vagy sima AE-től?**  
   *Válasz:* A PCA lineáris varianciairányokat keres és nem használ önfelügyelt pretext feladatot; egy sima AE túl nagy bottleneckkel egyszerűen bemásolhatja a bemenetet. A Masked DAE véletlenül kitakarja a flow-jellemzők egy részét, és a megmaradó oszlopokból építi vissza a tiszta vektort — így maga az adat generálja a korrupció–helyreállítás tanulójelét.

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
   *Válasz:* Csökkenthetjük a rejtett rétegek méretét, a $K$ transzformációk számát, a batch-et, vagy dokumentált CIC-subsetet használunk. Ha mégis modellcserére lenne szükség, az új modell is **kizárólag SSL lehet** (pl. SCARF-InfoNCE vagy SubTab), külön ADR-módosítással és témavezetői jóváhagyással — klasszikus IF/OCSVM/PCA-ra sosem esünk vissza.

10. **Miért nem használtok Graph-SSL vagy nyers PCAP Transformer SSL modellt (pl. Koukoulis et al., 2025)?**  
    *Válasz:* A PCAP Transformer nyers csomagsorozatokat, a Gráf-SSL pedig teljes IP-gráfot igényel. A mi projektünk táblázatos CICFlowMeter flow-rekordokra épülő MVP, de az irodalmi térképben dokumentáltuk ezeket jövőbeli irányként.

11. **Tesztidőben is maszkoljátok a bemenetet a Masked DAE esetén?**  
    *Válasz:* Nem. A maszkolás és zajosítás a tanítási pretext feladat része. Tesztidőben a tiszta normalizált bemeneten számoljuk az $\text{MSE}(x, \hat{x})$ értéket, hogy az anomáliapontszám teljesen determinisztikus és reprodukálható legyen.

12. **Mi akadályozza meg a NeuTraL AD-ben, hogy a $T_1 \dots T_K$ transzformációk az identitásra essenek össze (mode collapse)?**  
    *Válasz:* A DCL nevezőjében lévő $\sum_{l \neq k} h(x_k, x_l)$ tag kifejezetten bünteti, ha a különböző transzformált nézetek egymáshoz túl hasonló embeddinget adnak. Így a transzformációknak egyszerre kell szemantikailag közel maradniuk az eredeti $x$-hez és elkülönülniük egymástól.

### II. Adathalmaz (CIC-IDS2017) és adatminőség (13–21)

13. **Milyen adathalmazt használtok és mi a státusza?**  
    *Válasz:* A **CIC-IDS2017** (Sharafaldin et al., 2018) a jóváhagyott primer benchmark (`ADR-002`). 5 napos forgalom (~2,83M flow, 80+ jellemző), hétfőn tisztán `BENIGN`, keddtől péntekig 14 támadáscsalád/osztály.

14. **Mik a CIC-IDS2017 ismert hibái a szakirodalomban?**  
    *Válasz:* Engelen et al. (2021) és Liu et al. (2022) kimutatták, hogy az eredeti CICFlowMeter az első TCP `FIN`-nél lezárta a flow-t, így >25% tartalmatlan „TCP appendix” töredék jött létre (egyes támadásosztályokban ~50%), rosszul kezelte az `RST`-t, és időablakos címkézési / `Attempted` hibák is voltak. Ezért az Engelen-javított kiadást preferáljuk, és szigorú minőségjelentést készítünk.

15. **Miért használjátok mégis a CIC-IDS2017-et, ha ennyi ismert hibája van?**  
    *Válasz:* Egyrészt a projekt jóváhagyott primer benchmarkja (`ADR-002`), másrészt éppen a javított Engelen-kiadás preferálásával, a verziórögzítéssel és a szigorú szivárgásmentes tisztítással kezeljük ezeket a hibákat, miközben az eredmények összevethetők maradnak a nemzetközi NIDS-irodalommal.

16. **Milyen konkrét szennyeződések vannak a CIC-IDS2017 CSV-kben, és hogyan kezeled?**  
    *Válasz:* Vezető szóközök az oszlopnevekben, `Infinity` és `NaN` értékek nulla időtartamú flow-knál, negatív időtartamok, valamint duplikátumok. A pipeline whitespace-t tisztít, az `Inf`-et `NaN`-ná alakítja, majd kizárólag a `train_normal` mediánjával és kvantilis-határaival imputál/clippel.

17. **Miért kell eltávolítani a `Flow ID`, `Source IP`, `Destination IP` és `Timestamp` oszlopokat?**  
    *Válasz:* Mert közvetlen adatszivárgást okoznának: a modell nem a forgalmi viselkedést tanulná meg, hanem egyszerűen memorizálná a támadó labor-IP-t vagy a támadási időablakot (`BR-02`).

18. **Mi a helyzet a portszámokkal (`Source Port`, `Destination Port`)?**  
    *Válasz:* A `Source Port` (efemer kliensport) könnyen zajt vagy labor-specifikus torzítást vihet be, ezért ablációs teszttel vizsgáljuk a kizárását. A `Destination Port` szolgáltatás-információt hordoz, de nem szabad folytonos lineáris mennyiségként vakon kezelni — a 2. félév M2-ben dokumentáltan kezeljük (vagy abláljuk).

19. **Milyen eloszláseltolódási (*distribution shift*) kockázat van a CIC-IDS2017-ben?**  
    *Válasz:* A hétfői `BENIGN` nap forgalmi profilja enyhén eltérhet a kedd–pénteki `BENIGN` forgalomtól. Ha csak hétfőn tanítunk és kedd–pénteken tesztelünk, a napi shift megemelheti a teszt FPR-t — ezt az M2 fázisban kifejezetten mérjük és naplózzuk.

20. **Hogyan kezeled a duplikált flow-kat a CIC-IDS2017-ben?**  
    *Válasz:* `FR-09` alapján a duplikátumszabály a YAML-configban rögzített, a minőségjelentés pontosan kiírja az érintett sorok számát, és soha nem engedjük, hogy azonos sor egyszerre kerüljön `train_normal`-ba és `test`-be.

21. **Mit csinál a rendszer ismeretlen vagy hiányos címke esetén?**  
    *Válasz:* `FR-06` és `BR-07` szerint az ismeretlen kategória `unknown` jelölést kap (vagy elutasításra kerül), és **soha** nem sorolható automatikusan `BENIGN`-nek.

### III. Szivárgásvédelem, küszöbkalibrálás és metrikák (22–32)

22. **Hogyan garantálod, hogy semmilyen támadás ne kerüljön a tanításba?**  
    *Válasz:* `FR-07` alapján a `train_normal` csak `BENIGN` címkéjű sorokat tartalmazhat, és futási időben hard assertion (`assert n_attack_in_train == 0`) állítja le a programot, ha egyetlen támadó vagy ismeretlen sor is bekerülne. Ezt egységteszt is igazolja (`poc/tests/test_ssl_smoke.py`).

23. **Miért baj, ha a `RobustScaler.fit()` vagy `StandardScaler.fit()` az egész adathalmazon fut le split előtt?**  
    *Válasz:* Mert akkor a `test` halmaz mediánja/átlaga/szórása beszivárog a tanításba (*preprocessing leakage*), ami mesterségesen javítja a teszteredményt. Nálunk `fit` kizárólag `train_normal`-on fut (`FR-08`), `val_normal` és `test` csak `transform`-ot kap.

24. **Miért `RobustScaler` vagy `log1p + StandardScaler` a javasolt skálázó a sima `MinMaxScaler` helyett?**  
    *Válasz:* A hálózati flow-jellemzők (bájtszám, csomag/mp, időtartam) erősen jobbra ferde, nehéz farkú eloszlásúak. A `MinMaxScaler` egyetlen extrém kiugró értéktől összenyomja a teljes normál tartományt; a medián/IQR-alapú `RobustScaler` és a `log1p` transzformáció sokkal ellenállóbb az outlierekkel szemben.

25. **Hogyan választjátok ki a riasztási küszöböt ($\tau$)? Miért nem mondjátok egyszerűen, hogy „99. percentilis”?**  
    *Válasz:* Az `ADR-004` szerint a tanítástól független `val_normal` pontszámokon előre rögzített FPR-célokat ($0{,}5\%, 1\%, 2\%, 5\%$) vizsgálunk, és alapértelmezettként $\text{FPR}_{\text{val}} = 1\%$ mellett rögzítjük $\tau = Q_{0{,}99}(S(\text{val\_normal}))$ értékét. Így üzemeltetői FPR-költségvetéshez kötött, és nulla `test`-hangolás történik.

26. **Miért nem a `train_normal`-on, hanem külön `val_normal`-on kalibráljátok a küszöböt?**  
    *Válasz:* Mert a `train_normal`-on a neurális háló túlilleszkedése miatt szisztematikusan alacsonyabbak lehetnek a pontszámok. Ha ott vennénk a kvantilist, a küszöb túl alacsony lenne, és új normál forgalmon túl sok téves riasztást generálna.

27. **Miért nem az Accuracy a fő metrika?**  
    *Válasz:* A ritka támadások (pl. Infiltration, Web, Heartbleed) aránya <1%. Egy mindenre normált jósló dummy modell is 99%+ accuracy-t ér el nulla hasznossággal. Ezért **PR-AUC**, **AUROC** és **TPR @ rögzített FPR** (1%) a fő metrikánk.

28. **Mi a különbség az AUROC és a PR-AUC között, és miért a PR-AUC az elsődleges?**  
    *Válasz:* Az AUROC a TPR-t az FPR ellenében méri; nagyon sok negatív (normál) minta esetén egy kis FPR is rengeteg téves riasztást jelenthet, mégis magas maradhat az AUROC. A PR-AUC a Precision–Recall görbe alatti terület, amely közvetlenül bünteti a téves riasztásokat a valódi találatokhoz képest, ezért ritka anomáliáknál sokkal szigorúbb és őszintébb.

29. **Mi az a LOAFO, és miért fontos még normal-only tanítás mellett is?**  
    *Válasz:* *Leave-One-Attack-Family-Out* (`FR-15`): egy teljes támadáscsaládot kiveszünk minden fejlesztői döntésből, hiperparaméter- és architektúra-ellenőrzésből, és csak a végső jelentésben teszteljük rajta a modelleket. Így kizárjuk a „fejlesztői túlilleszkedést” (*researcher overfitting*) a látott támadásokra.

30. **Mi az a hőmérséklet ($\tau$) paraméter a NeuTraL AD DCL képletében, és hogyan hat a tanulásra?**  
    *Válasz:* A hőmérséklet a koszinusz-hasonlóságok élességét szabályozza a softmax/DCL kitevőjében ($\exp(\text{sim}/\tau)$). Túl kicsi $\tau$ numerikus instabilitást és túl éles gradienseket okozhat; túl nagy $\tau$ elsimítja a különbségeket a pozitív és negatív nézetek között.

31. **Miért futtattok több random seedet (pl. 42, 43, 44)?**  
    *Válasz:* A neurális hálók súlyinicializálása, a mini-batch sorrend és a Masked DAE véletlen maszkja sztochasztikus. Legalább 3 seed átlagának és szórásának jelentése mutatja meg, hogy a két modell közötti különbség valódi-e, vagy csak véletlen ingadozás (`FR-17`).

32. **Milyen mért CIC-eredményeitek vannak már?**  
    *Válasz:* Jelenleg még **nincsenek** mért CIC-IDS2017 benchmark-eredményeink (`BR-10`: tervezett ≠ mért). A teljes CIC-mérés a 2. félév M3–M4 mérföldköve; jelenleg egy szintetikus SSL füstteszt (`poc/ssl_smoke.py`) igazolja a szoftveres és statisztikai szerződést.

### IV. Technológiai stack, UI, hatókör és szoftvermérnökség (33–42)

33. **Miért PyTorch, ha a `scikit-learn` egyszerűbb?**  
    *Válasz:* A `scikit-learn` nem támogat modern önfelügyelt neurális architektúrákat (Masked DAE, NeuTraL AD). Nálunk a `scikit-learn` szigorúan a skálázásra és a metrikák kiszámítására korlátozódik (`ADR-005`).

34. **Miért Parquet a köztes adat tárolására CSV helyett?**  
    *Válasz:* Oszlopos bináris formátum, amely a 78+ oszlopos CIC-táblákat sokkal gyorsabban és kisebb méretben olvassa be, megőrzi a pontos numerikus adattípusokat, és támogatja az oszlopszelekciót.

35. **Miért Streamlit a tervezett UI, és miért nem React + FastAPI?**  
    *Válasz:* Egyfelhasználós kutatási és elemzői MVP-hez a Streamlit minimális UI-kódolással ad átlátható 4-lépéses munkafolyamatot (`Dataset → Preprocess → Run/Compare → Alerts`), így a fejlesztési energia a szigorú SSL-kísérletekre fordítható. CLI + CSV/JSON export dokumentált tartalék marad (`ADR-005`).

36. **Tud-e a rendszer IP-t blokkolni vagy tűzfalszabályt írni, ha nagy az anomáliapontszám?**  
    *Válasz:* Nem, kifejezetten tiltott (`ADR-001`, `UC-06`, `FR-18`). Ez egy passzív elemzői döntéstámogató eszköz, nincs hálózati beavatkozási végpontja.

37. **Miért nem használtok céges (pl. gyakornoki) hálózati forgalmat?**  
    *Válasz:* Adatvédelmi, biztonsági és reprodukálhatósági okokból (`BR-11`): a projekt nyilvános benchmarkra (CIC-IDS2017) épül, érzékeny belső forgalom nem kerülhet a repóba.

38. **Hol követitek a feladatokat? Trello vagy GitHub Projects?**  
    *Válasz:* **GitHub Projects**-ben (`ADR-005`), mert közvetlenül összeköthető a repó issue-ival, PR-jeivel és M1–M6 mérföldköveivel (a korai 2. körös jelentkezésben szereplő Trellót felváltotta).

39. **Mi van a Git-repóban és mi marad kizárólag helyben?**  
    *Válasz:* A kód, specifikáció, ADR-ek, prezentációk, a `learning/` csomag, a `reports/` és a szintetikus `poc/` a repóban van; a nyers/feldolgozott CIC CSV/Parquet fájlok, a tanított `.pt` modellbinárisok és a kurzus-referenciaanyagok `.gitignore` alatt maradnak (`BR-06`).

40. **Hogyan biztosítjátok, hogy hibás futás ne rontsa el a korábbi eredményeket?**  
    *Válasz:* Futásonként izolált kimeneti könyvtárba mentünk (`config.yaml`, `metrics.json`, checkpoint), és `NFR-02` szerint hibás bemenet vagy futáshiba esetén az előző sikeres artefaktok érintetlenek maradnak.

41. **Hogyan ellenőrzitek automatizáltan, hogy senki ne tegyen vissza véletlenül Isolation Forestet vagy adatszivárgást a kódba?**  
    *Válasz:* A `poc/tests/test_ssl_smoke.py` `pytest` csomagja AST-szinten ellenőrzi a tiltott klasszikus szimbólumok hiányát (`test_no_forbidden_classical_baselines_in_poc`), valamint teszteli az `FR-07` 0-támadásos assertet, az `FR-08` scaler-izolációt és az `ADR-004` `val_normal` küszöbkalibrációt; a kódstílust `ruff` ellenőrzi.

42. **Mi a különbség a jelenlegi `poc/ssl_smoke.py` és a 2. féléves teljes rendszer között?**  
    *Válasz:* A `poc/` csak kisméretű, szintetikus adaton futó szoftveres füstteszt a szerződések (Masked DAE, NeuTraL AD DCL, zero-leakage, `val_normal` küszöb) igazolására. A 2. félévben erre épül rá a CIC-IDS2017 adapter, a nagyléptékű Parquet-pipeline, a több-seedes LOAFO kiértékelés és a Streamlit UI.

### V. Tudományos kritika, irodalmi minőség és discussant szemlélet (43–45)

43. **Mely hivatkozásaitok lektoráltak (*peer-reviewed*), és melyek preprintek?**  
    *Válasz:* A mag-módszereink és dataset-kritikáink lektorált konferenciákból és folyóiratokból származnak: NeuTraL AD (ICML 2021), VIME (NeurIPS 2020), SCARF (ICLR 2022), SubTab (NeurIPS 2021), Vincent et al. (ICML 2008), Sharafaldin et al. (ICISSP 2018), Engelen et al. (IEEE SPW 2021), Liu et al. (IEEE CNS 2022), Liu et al. (IEEE TKDE 2023), CLAN (IEEE CSR 2025). A két háttér-áttekintés/kitekintés (Wang et al., 2024; Koukoulis et al., 2025) arXiv preprint, és ezt a `docs/references.md` nyíltan jelzi.

44. **Mit jelentenek az irodalomban említett `Attempted` címkék a CIC-IDS2017-ben?**  
    *Válasz:* Engelen et al. (2021) kimutatták, hogy több sikertelen vagy payload nélküli támadási kísérlet az eredeti kiadásban teljes támadásként szerepelt; a javított kiadás külön jelöli ezeket `Attempted`-ként, ami fontos a hamis negatívok értelmezésénél.

45. **Milyen hibákra figyelnél egy diáktársad munkájában *discussant*-ként?**  
    *Válasz:* Öt klasszikus hibára: (1) skálázó vagy imputáló `fit` a teljes adaton split előtt; (2) IP/Flow ID/Timestamp meghagyása feature-ként; (3) accuracy használata kiegyensúlyozatlan adaton; (4) a `test` halmazon hangolt küszöb; (5) tervezett számok mért eredményként való tálalása.

---

## B. 10 perces szóbeli főpróba (Presentation 2 — 13 dia)

| Idő | Diák | Fő üzenet (amit a közönségnek mondasz) |
| --- | --- | --- |
| **0:00–0:45** | 1–2 | Üdvözlés, 2026-ST-02 jóváhagyva, CIC-IDS2017 jóváhagyva, P1 óta kivezettük az IF-et → kizárólagos SSL. |
| **0:45–2:00** | 3–4 | Miért SSL táblázatos flow-n (Wang 2024 + peer-reviewed alapok), miért zártuk ki a klasszikus modelleket, irodalmi térkép. |
| **2:00–4:30** | 5–7 | **Masked DAE** (maszkolt rekonstrukció + top-5 reziduum) vs **NeuTraL AD** (tanult transzformációk + DCL). Nincs előre győztes! |
| **4:30–6:30** | 8–10 | CIC-IDS2017 + Engelen (2021) hibák, szivárgásmentes split, `val_normal` 1% FPR küszöb, PR-AUC + TPR@FPR + LOAFO. |
| **6:30–8:30** | 11–12 | Rendszerarchitektúra Mermaid végigkövetése, PyTorch + Parquet + Streamlit 4 lépése, nulla blokkolás. |
| **8:30–9:30** | 13 | Kockázatok (SSL-only tartalék!), M1–M6 ütemterv, GitHub Projects, lezárás és kérdések várása. |
