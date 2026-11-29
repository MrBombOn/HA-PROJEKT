# 05 — Védési kérdésbank (45 kérdés) és 10 perces szóbeli tréning

Ez a dokumentum **45 ellenőrzött, témakörönként csoportosított védési kérdést és mintaválaszt** tartalmaz a `2026-ST-02` projekt (P1-revised + Presentation 2) védelméhez.

---

## A. 45 védési kérdés és mintaválasz (témavezető, oktató, discussant)

### I. Önfelügyelt tanulás (SSL) és modellválasztás (1–12)

1. **Miért vezettétek ki az Isolation Forestet, ha a P1-ben még szerepelt?**  
   *Válasz:* A végleges projektirány kizárólag az önfelügyelt tanulásra (SSL) fókuszál (`ADR-003`). Az Isolation Forest klasszikus fa-alapú outlier detektor, nem tanul reprezentációt. Két eltérő SSL-paradigma (Masked DAE és NeuTraL AD) összevetése közös PyTorch alapon tisztább tudományos összehasonlítás.  
   *Ne mondd:* „Mert az Isolation Forest rossz.” (Nem rossz, hanem módszertanilag nem SSL.)

2. **Miben önfelügyelt (*self-supervised*) egy Masked Denoising Autoencoder, és miben különbözik egy sima PCA-tól vagy sima AE-től?**  
   *Válasz:* A PCA lineáris varianciairányokat keres és nem használ önfelügyelt pretext feladatot; egy sima AE túl nagy bottleneckkel egyszerűen bemásolhatja a bemenetet. A Masked DAE véletlenül kitakarja a flow-jellemzők egy részét ($\tilde{x}=(1-m)\odot x+\epsilon$, $m_j \sim \text{Bernoulli}(p)$), és a megmaradó oszlopokból építi vissza a tiszta vektort — így maga az adat generálja a tanulójelet.

3. **Mi az a NeuTraL AD, és miért éppen ezt választottátok második modellnek?**  
   *Válasz:* Qiu et al. (ICML 2021) táblázatos és kiberbiztonsági anomáliadetektálásra tervezett módszere. Nem kézzel tippelt augmentációkat használ, hanem $K \ge 2$ neurális transzformációt tanít meg az enkóderrel együtt Determinisztikus Kontrasztív Veszteséggel (DCL, hőmérséklet $\tau > 0$), és maga a DCL adja közvetlenül az anomáliapontszámot.

4. **Miért nehéz kontrasztív tanulást alkalmazni táblázatos flow-adaton a képekhez képest?**  
   *Válasz:* Képeknél a forgatás vagy kivágás megőrzi a szemantikát; táblázatos flow-soroknál nincs térbeli szomszédság, és egy rossz kézi oszlopmódosítás (pl. TCP flagek önkényes változtatása) valódi támadásnak látszó, érvénytelen flow-t csinálhat. Ezért értékes a NeuTraL AD tanult transzformációja (Wang et al., 2024 preprint; Qiu et al., ICML 2021).

5. **Miben különbözik a NeuTraL AD a SCARF-tól vagy a SimCLR-től?**  
   *Válasz:* A SimCLR/SCARF a batch többi elemét használja negatív mintaként (InfoNCE), és eredetileg downstream osztályozás előtanítására készült. A NeuTraL AD ugyanannak a mintának a $K$ tanult transzformált nézetét hasonlítja össze egymással és az eredetivel, ezért tesztidőben nincs szüksége negatív mintákra vagy utólagos k-NN keresésre.

6. **Melyik modell lesz a jobb a CIC-IDS2017-en?**  
   *Válasz:* Nincs előre kihirdetett győztes (`ADR-003`). Eltérő indukciós torzításuk van: a Masked DAE az input-korrelációkra, a NeuTraL AD a látens invarianciára érzékeny. A rangsort a 2. félév egységes kísérletei döntik el.

7. **Miért nincs szükség emberi támadáscímkére a két modell tanításakor?**  
   *Válasz:* Mindkét modell csak a normál (`BENIGN`) forgalomból tanul önfelügyelt pretext feladattal. A támadáscímkék kizárólag a végső `test` és LOAFO kiértékeléshez kellenek.

8. **Hogyan ad magyarázatot az elemzőnek egy SSL-modell?**  
   *Válasz:* A Masked DAE minden bemeneti oszlopra kiszámolja a négyzetes rekonstrukciós hibát $r_j(x) = (x_j - \hat{x}_j)^2$, így meg tudjuk jeleníteni a top-5 legjobban eltérő jellemzőt (`FR-19`). A NeuTraL AD alapból egyetlen globális DCL-pontszámot ad, ezt a UI külön jelzi, nem talál ki hamis magyarázatot.

9. **Mi történik, ha a 2. félévben a NeuTraL AD vagy a Masked DAE számításigénye túl nagy lesz CPU-n, és miért nem a 2024-es MCM-et vagy NPT-AD-t választottátok?**  
   *Válasz:* Először hiperparaméter-/subset-optimalizálást alkalmazunk; modellcsere esetén is kizárólag SSL jöhet szóba (pl. **MCM** [ICLR 2024], SCARF vagy SubTab, külön ADR-rel). Az NPT-AD (ICML 2024) referenciakészlet- és cross-sample figyelemköltsége túl magas CIC-IDS2017 CPU-futtatásra, míg az MCM tanult maszkolási ablációs kiegészítésként nyitva marad a 2. félévre (`docs/research-review.md`).

10. **Miért nem használtok Graph-SSL (pl. GraphIDS, NeurIPS 2025) vagy nyers PCAP Transformer SSL modellt?**  
    *Válasz:* A PCAP Transformer nyers csomagsorozatokat (Koukoulis et al., 2025 preprint), a GraphIDS (Guerra et al., NeurIPS 2025) pedig teljes IP-gráf topológiát igényel. A mi projektünk táblázatos CICFlowMeter flow-rekordokra épülő MVP, de az irodalmi térképben dokumentáltuk ezeket jövőbeli irányként.

11. **Tesztidőben is maszkoljátok a bemenetet a Masked DAE esetén?**  
    *Válasz:* Nem. A maszkolás és zajosítás a tanítási pretext feladat része. Tesztidőben a tiszta normalizált bemeneten számoljuk az $S_{\text{DAE}}(x) = \frac{1}{d}\sum (x_j - \hat{x}_j)^2$ értéket, hogy az anomáliapontszám teljesen determinisztikus és reprodukálható legyen.

12. **Mi akadályozza meg a NeuTraL AD-ben, hogy a $T_1 \dots T_K$ transzformációk az identitásra essenek össze (mode collapse)?**  
    *Válasz:* A DCL nevezőjében lévő $\sum_{l \neq k} h(x_k, x_l)$ tag kifejezetten bünteti, ha a különböző transzformált nézetek egymáshoz túl hasonló embeddinget adnak. Így a transzformációknak egyszerre kell szemantikailag közel maradniuk az eredeti $x$-hez és elkülönülniük egymástól.

### II. Adathalmaz (CIC-IDS2017) és adatminőség (13–21)

13. **Milyen adathalmazt használtok és mi a jóváhagyási státusza?**  
    *Válasz:* A **CIC-IDS2017** (Sharafaldin et al., 2018) a témavezető által jóváhagyott primer benchmark (`ADR-002`). 5 napos forgalom (~2,83M flow, 80+ jellemző), hétfőn tisztán `BENIGN`, keddtől péntekig 14 támadáscsalád/osztály. Az Engelen et al. (2021/2022) javított kiadás szakmailag ajánlott, de külön nem előjóváhagyott.

14. **Mik a CIC-IDS2017 ismert hibái a szakirodalomban?**  
    *Válasz:* Engelen et al. (2021) és Liu et al. (2022) kimutatták, hogy az eredeti CICFlowMeter az első TCP `FIN`-nél lezárta a flow-t, így >25% tartalmatlan „TCP appendix” töredék jött létre (egyes támadásosztályokban ~50%), rosszul kezelte az `RST`-t, és időablakos címkézési / `Attempted` hibák is voltak. Ezért az Engelen-javított kiadást ajánljuk, és minden esetben kötelező minőségjelentést készítünk.

15. **Miért használjátok mégis a CIC-IDS2017-et, ha ennyi ismert hibája van?**  
    *Válasz:* Egyrészt a témavezető által jóváhagyott primer benchmark (`ADR-002`), másrészt éppen a javított Engelen-kiadás ajánlásával, a verziórögzítéssel és a szigorú szivárgásmentes tisztítással kezeljük ezeket a hibákat, miközben az eredmények összevethetők maradnak a nemzetközi NIDS-irodalommal.

16. **Milyen konkrét szennyeződések vannak a CIC-IDS2017 CSV-kben, és hogyan kezeled?**  
    *Válasz:* Vezető szóközök az oszlopnevekben, `Infinity` és `NaN` értékek nulla időtartamú flow-knál, negatív időtartamok, valamint duplikátumok. A pipeline whitespace-t tisztít, az `Inf`-et `NaN`-ná alakítja, majd kizárólag a `train_normal` mediánjával és kvantilis-határaival imputál/clippel.

17. **Miért kell eltávolítani a `Flow ID`, `Source IP`, `Destination IP`, `Timestamp` és a címkeoszlopokat?**  
    *Válasz:* Mert közvetlen adatszivárgást okoznának: a modell nem a forgalmi viselkedést tanulná meg, hanem egyszerűen memorizálná a támadó labor-IP-t, a támadási időablakot vagy magát a célcímkét (`BR-02`).

18. **Mi a helyzet a portszámokkal (`Source Port`, `Destination Port`)?**  
    *Válasz:* A `Source Port` (efemer kliensport) könnyen zajt vagy labor-specifikus torzítást vihet be, ezért ablációs teszttel vizsgáljuk a kizárását. A `Destination Port` szolgáltatás-információt hordoz, de nem szabad folytonos lineáris mennyiségként vakon kezelni — a 2. félév M2-ben dokumentáltan kezeljük (vagy abláljuk).

19. **Milyen eloszláseltolódási (*distribution shift*) kockázat van a CIC-IDS2017-ben?**  
    *Válasz:* A hétfői `BENIGN` nap forgalmi profilja enyhén eltérhet a kedd–pénteki `BENIGN` forgalomtól. Ha csak hétfőn tanítunk és kedd–pénteken tesztelünk, a napi shift eltolhatja a megfigyelt teszt FPR-t a validációs $\alpha$ célhoz képest — ezt az M2 fázisban kifejezetten mérjük és naplózzuk.

20. **Hogyan kezeled a duplikált flow-kat a CIC-IDS2017-ben?**  
    *Válasz:* `FR-09` alapján a duplikátumszabály a YAML-configban rögzített, a minőségjelentés pontosan kiírja az érintett sorok számát, és soha nem engedjük, hogy azonos sor egyszerre kerüljön `train_normal`-ba és `test`-be.

21. **Mit csinál a rendszer ismeretlen vagy hiányos címke esetén?**  
    *Válasz:* `FR-06` és `BR-07` szerint az ismeretlen kategória `unknown` jelölést kap (vagy elutasításra kerül), és **soha** nem sorolható automatikusan `BENIGN`-nek.

### III. Szivárgásvédelem, $\gamma$ küszöbkalibrálás és metrikák (22–32)

22. **Hogyan garantálod, hogy semmilyen támadás ne kerüljön a tanításba vagy a validációs küszöbkalibrálásba?**  
    *Válasz:* `FR-07` alapján mind a `train_normal`, mind a `val_normal` csak `BENIGN` címkéjű sorokat tartalmazhat, és futási időben hard guard (`assert n_attack == 0`) állítja le a programot, ha egyetlen támadó vagy érvénytelen sor is bekerülne. Ezt egységtesztek is igazolják (`poc/tests/test_ssl_smoke.py`).

23. **Miért baj, ha a `RobustScaler.fit()` vagy `StandardScaler.fit()` az egész adathalmazon fut le split előtt?**  
    *Válasz:* Mert akkor a `test` halmaz mediánja/átlaga/szórása beszivárog a tanításba (*preprocessing leakage*), ami eltorzítja a skálát és mesterségesen javítja a teszteredményt. Nálunk `fit` kizárólag `train_normal`-on fut (`FR-08`), `val_normal` és `test` csak `transform`-ot kap.

24. **Miért `RobustScaler` vagy `log1p + StandardScaler` a javasolt skálázó a sima `MinMaxScaler` helyett?**  
    *Válasz:* A hálózati flow-jellemzők (bájtszám, csomag/mp, időtartam) erősen jobbra ferde, nehéz farkú eloszlásúak. A `MinMaxScaler` egyetlen extrém kiugró értéktől összenyomja a teljes normál tartományt; a medián/IQR-alapú `RobustScaler` és a `log1p` transzformáció sokkal ellenállóbb az outlierekkel szemben.

25. **Hogyan választjátok ki a riasztási $\gamma$ küszöböt? Miért külön jelölitek $\gamma$-val $\tau$ helyett?**  
    *Válasz:* A $\tau$ a NeuTraL AD DCL hőmérséklete, ezért az ütközés elkerülésére a küszöb jele $\gamma$. Az `ADR-004` szerint a független `val_normal` pontszámokon előre rögzített validációs cél-FPR-eket ($\alpha \in \{0{,}5\%, 1\%, 2\%, 5\%\}$) vizsgálunk, alapértelmezettként $\alpha = 1\%$ mellett $\gamma = Q_{0{,}99}(S(\text{val\_normal}))$ (riasztás ha $S(x) \ge \gamma$), nulla `test`-hangolással. Külön riportáljuk a teszten ténylegesen megfigyelt FPR-t is!

26. **Miért nem a `train_normal`-on, hanem külön `val_normal`-on kalibráljátok a $\gamma$ küszöböt?**  
    *Válasz:* Mert a `train_normal`-on a neurális háló túlilleszkedése miatt szisztematikusan alacsonyabbak lehetnek a pontszámok. Ha ott vennénk a kvantilist, a $\gamma$ küszöb túl alacsony lenne, és új normál forgalmon túl sok téves riasztást generálna.

27. **Miért nem az Accuracy a fő metrika?**  
    *Válasz:* A ritka támadások (pl. Infiltration, Web, Heartbleed) aránya <1%. Egy mindenre normált jósló dummy modell is 99%+ accuracy-t ér el nulla hasznossággal. Ezért **Average Precision (AP)**, külön **trapezoid PR-AUC**, **AUROC**, **$\text{TPR}(\gamma)$** és **ROC-alapú TPR@FPR** a fő metrikakészletünk.

28. **Mi a különbség az Average Precision (AP), a trapezoid PR-AUC és az AUROC között?**  
    *Válasz:* Az AUROC sok negatív minta mellett elnéző a téves riasztásokkal szemben, míg a PR-tér közvetlenül bünteti a hamis pozitívokat. A PR-téren belül Davis & Goadrich (ICML 2006) megmutatta, hogy a trapezoid lineáris interpoláció (`auc(recall, precision)`) torzíthat, ezért a nem interpolált, lépcsős **Average Precision (`average_precision_score`)** az elsődleges metrikánk, a trapezoid PR-AUC-t pedig külön néven riportáljuk.

29. **Mi az a LOAFO, és miért fontos még normal-only tanítás mellett is?**  
    *Válasz:* *Leave-One-Attack-Family-Out* (`FR-15`): egy teljes támadáscsaládot kiveszünk minden fejlesztői döntésből, hiperparaméter- és architektúra-ellenőrzésből, és csak a végső jelentésben teszteljük rajta a modelleket. Így kizárjuk a „fejlesztői túlilleszkedést” (*researcher overfitting*) a látott támadásokra.

30. **Mi az a hőmérséklet ($\tau > 0$) paraméter a NeuTraL AD DCL képletében, és hogyan hat a tanulásra?**  
    *Válasz:* A $\tau$ hőmérséklet a koszinusz-hasonlóságok élességét szabályozza a DCL exponenciális tagjában ($h(x_a,x_b) = \exp(\mathrm{sim}(f_\phi(x_a),f_\phi(x_b))/\tau)$). Túl kicsi $\tau$ numerikus instabilitást és túl éles gradienseket okozhat; túl nagy $\tau$ elsimítja a különbségeket a pozitív és negatív nézetek között.

31. **Miért futtattok több random seedet (pl. 42, 43, 44)?**  
    *Válasz:* A neurális hálók súlyinicializálása, a mini-batch sorrend és a Masked DAE véletlen maszkja sztochasztikus. Legalább 3 seed átlagának és szórásának jelentése mutatja meg, hogy a két modell közötti különbség valódi-e, vagy csak véletlen ingadozás (`FR-17`).

32. **Milyen mért CIC-eredményeitek vannak már?**  
    *Válasz:* Jelenleg még **nincsenek** mért CIC-IDS2017 benchmark-eredményeink (`BR-10`: 3 külön kategória — irodalom ≠ szintetikus POC ≠ tervezett CIC-mérés). A teljes CIC-mérés a 2. félév M3–M4 mérföldköve; jelenleg egy szintetikus SSL füstteszt (`poc/ssl_smoke.py`) igazolja a szoftveres és statisztikai szerződést.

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
    *Válasz:* **GitHub Projects**-et javaslunk (`ADR-005`), mert közvetlenül összeköthető a repó issue-ival, PR-jeivel és M1–M6 mérföldköveivel (`00-project/05-project-2-roadmap.md`, `WP-01..16`). Őszintén jelezzük: élő tábla még nincs létrehozva, és a korábbi kurzusanyagban szereplő Trello kiváltása oktatói megerősítésre vár.

39. **Mi van a Git-repóban és mi marad kizárólag helyben?**  
    *Válasz:* A kód, specifikáció, ADR-ek, prezentációk, a `learning/` csomag, a `reports/` és a szintetikus `poc/` a repóban van; a nyers/feldolgozott CIC CSV/Parquet fájlok, a tanított `.pt` modellbinárisok és a kurzus-referenciaanyagok `.gitignore` alatt maradnak (`BR-06`).

40. **Hogyan biztosítjátok, hogy hibás futás ne rontsa el a korábbi eredményeket?**  
    *Válasz:* Futásonként izolált kimeneti könyvtárba mentünk (`config.yaml`, `metrics.json`, checkpoint), és `NFR-02` szerint hibás bemenet vagy futáshiba esetén az előző sikeres artefaktok érintetlenek maradnak.

41. **Hogyan ellenőrzitek automatizáltan, hogy senki ne tegyen vissza véletlenül Isolation Forestet vagy adatszivárgást a kódba?**  
    *Válasz:* A `poc/tests/test_ssl_smoke.py` **13/13 zöld `pytest`** csomagja AST-szinten ellenőrzi a tiltott klasszikus szimbólumok hiányát, valamint teszteli az `FR-07` 0-támadásos őrt, a címkeoszlop-szivárgás és duplikált feature-ök elutasítását, az `FR-08` scaler-izolációt, a hiperparaméter-validációt, az `ADR-004` `val_normal` $\gamma$ küszöböt és az AP vs trapezoid PR-AUC szétválasztást; a kódstílust `ruff` ellenőrzi (0 hiba).

42. **Mi a különbség a jelenlegi `poc/ssl_smoke.py` és a 2. féléves teljes rendszer között?**  
    *Válasz:* A `poc/` csak kisméretű, szintetikus adaton futó szoftveres füstteszt a szerződések (Masked DAE, NeuTraL AD DCL, zero-leakage, `val_normal` $\gamma$ küszöb) igazolására. A 2. félévben erre épül rá a CIC-IDS2017 adapter, a nagyléptékű Parquet-pipeline, a több-seedes LOAFO kiértékelés és a Streamlit UI.

### V. Tudományos kritika, irodalmi minőség és discussant szemlélet (43–45)

43. **Mely hivatkozásaitok lektoráltak (*peer-reviewed*), és melyek preprintek?**  
    *Válasz:* A `docs/references.md` 22 ellenőrzött hivatkozásából **20 lektorált** (köztük NeuTraL AD [ICML 2021], VIME [NeurIPS 2020], SCARF [ICLR 2022], SubTab [NeurIPS 2021], MCM [ICLR 2024], NPT-AD [ICML 2024], DRL [ICLR 2025], GraphIDS [NeurIPS 2025], MS-IDS [Applied Soft Computing 2025], RUIDS [Computers & Security 2023], CLAN [IEEE CSR 2025], Davis & Goadrich [ICML 2006], Sharafaldin [ICISSP 2018], Engelen [IEEE SPW 2021], Liu [IEEE CNS 2022]), míg **2 háttér-áttekintés/kitekintés arXiv preprint** (Wang et al., 2024; Koukoulis et al., 2025), amit nyíltan jelzünk.

44. **Mit jelentenek az irodalomban említett `Attempted` címkék a CIC-IDS2017-ben?**  
    *Válasz:* Engelen et al. (2021) kimutatták, hogy több sikertelen vagy payload nélküli támadási kísérlet az eredeti kiadásban teljes támadásként szerepelt; a javított kiadás külön jelöli ezeket `Attempted`-ként, ami fontos a hamis negatívok értelmezésénél.

45. **Milyen hibákra figyelnél egy diáktársad munkájában *discussant*-ként?**  
    *Válasz:* Öt klasszikus hibára: (1) skálázó vagy imputáló `fit` a teljes adaton split előtt; (2) IP/Flow ID/Timestamp/címke meghagyása feature-ként; (3) accuracy használata kiegyensúlyozatlan adaton vagy AP és trapezoid PR-AUC összemosása; (4) a `test` halmazon hangolt küszöb; (5) tervezett számok mért eredményként való tálalása.

---

## B. 10 perces szóbeli főpróba (Presentation 2 — 16 dia)

| Idő | Diák | Fő üzenet (amit a közönségnek mondasz) |
| --- | --- | --- |
| **0:00–1:50** | 01–04 | Üdvözlés (`2026-ST-02`), változások P1 óta (CIC jóváhagyva, IF kivezetve, saját javaslatok külön), frissített passzív specifikáció és 4-lépéses folyamat + kulcs FR/NFR garanciák. |
| **1:50–4:35** | 05–08 | Mi az SSL (kitakart szavas példa) és miért 2 eltérő modell; **Masked DAE** ($\tilde{x}=(1-m)\odot x+\epsilon$, tiszta inferencia + top-5 reziduum) vs **NeuTraL AD** ($K$ nézet + DCL, $\tau$ hőmérséklet); összehasonlító tábla — **nincs előre győztes!** |
| **4:35–6:30** | 09–11 | CIC-IDS2017 (jóváhagyott) + Engelen-kiadás (javasolt, >25% irodalmi hiba), `val_normal` $\gamma$ küszöb (nulla `test`-hangolás), szivárgásmentes split, AP vs trapezoid PR-AUC, cél vs mért FPR, `TPR(γ)` vs ROC `TPR@FPR`, LOAFO. |
| **6:30–8:40** | 12–14 | 5-modulos rendszerarchitektúra, letisztult stack (`scikit-learn` detektor tiltva; 13/13 zöld szintetikus POC), tervezett 4-füles Streamlit MVP wireframe (helykitöltőkkel!). |
| **8:40–9:50** | 15–16 | 2. féléves `M1`–`M6` / `WP-01`–`WP-16` ütemterv (kitalált dátum nélkül), fő kockázatok (SSL-only tartalék!), kulcshivatkozások (`docs/references.md`, 22 forrás) és tiszta lezárás. |
