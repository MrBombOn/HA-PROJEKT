# Védési kérdésbank — 45+ kérdés három szinten

> Minden válasznál: **A RÖVID VÁLASZ** · **B EGYSZERŰ MAGYARÁZAT** · **C SZAKMAI KIEGÉSZÍTÉS**.
> A szóbeli A/B válaszokat **egyes szám első személyben** gyakorold.
>
> Kapcsolódó anyagok: [`presentation-2-training.md`](presentation-2-training.md), [`complete-presentation-2-script.md`](complete-presentation-2-script.md), [`04-fogalomtar.md`](04-fogalomtar.md).

## Prioritásos mag kérdések

### 1. Pontosan mit készítesz?

- **A RÖVID VÁLASZ:** Passzív anomáliadetektort két önfelügyelt modellel.
- **B EGYSZERŰ MAGYARÁZAT:** Olyan rendszert tervezek, amely a normál hálózati forgalomból tanul, és listában jelzi a gyanús eseményeket. Nem blokkol automatikusan.
- **C SZAKMAI KIEGÉSZÍTÉS:** A 2026-ST-02 projekt kizárólagos SSL irányt követ: Masked DAE + NeuTraL AD, CIC-IDS2017 benchmarkon, passzív hatókörben.

### 2. Miért fontos ez a projekt?

- **A RÖVID VÁLASZ:** Mert új mintákhoz nem mindig van kész támadáscímke.
- **B EGYSZERŰ MAGYARÁZAT:** A merev szabályok és a csak felügyelt modellek nehezen követik az ismeretlen eseteket. Ezért a megszokott forgalomból tanulunk.
- **C SZAKMAI KIEGÉSZÍTÉS:** A cél elemzői döntéstámogatás: pontszám és rangsorolt lista, nem IPS.

### 3. Mi az önfelügyelt tanulás?

- **A RÖVID VÁLASZ:** A modell a saját adatából készít tanulófeladatot.
- **B EGYSZERŰ MAGYARÁZAT:** Olyan, mintha egy mondatból hiányozna egy szó, és a környezetből kellene kitalálni.
- **C SZAKMAI KIEGÉSZÍTÉS:** Self-Supervised Learning (SSL): a céljel az inputból jön. Tanításkor nincs szükség támadáscímkére.

### 4. Miben különbözik a felügyelt tanulástól?

- **A RÖVID VÁLASZ:** Felügyeltnél ember ad címkét; SSL-nél az adat adja a feladatot.
- **B EGYSZERŰ MAGYARÁZAT:** Felügyelt példában minden sorhoz ott van, hogy támadás-e. Nálunk a modell tanításkor ezt nem kapja meg.
- **C SZAKMAI KIEGÉSZÍTÉS:** A címkéket a teszten használom kiértékeléshez, nem a tanítás célváltozójaként.

### 5. Miért normális forgalomból tanulsz?

- **A RÖVID VÁLASZ:** Hogy a megszokott viselkedést tanulja meg.
- **B EGYSZERŰ MAGYARÁZAT:** Ami ettől eltér, magasabb pontszámot kaphat. Így nem kell előre minden támadást felcímkézni a tanításhoz.
- **C SZAKMAI KIEGÉSZÍTÉS:** A train_normal hard guard: 0 támadás a tanítóhalmazban.

### 6. Hogyan működik az első modell?

- **A RÖVID VÁLASZ:** Hiányos adatot állít helyre.
- **B EGYSZERŰ MAGYARÁZAT:** Tanuláskor szándékosan hiányossá tesszük az adatot. Ellenőrzéskor azt nézem, mennyire tudja visszaadni.
- **C SZAKMAI KIEGÉSZÍTÉS:** Masked Denoising Autoencoder: tanítási korrupció vs inferencia tiszta bemeneten; nagyobb rekonstrukciós eltérés = nagyobb gyanú.

### 7. Hogyan működik a második modell?

- **A RÖVID VÁLASZ:** Tanult változatokat hasonlít össze.
- **B EGYSZERŰ MAGYARÁZAT:** Az eredeti adatból módosításokat készít, majd megnézi, mennyire illeszkednek. Ha egy új minta nem illik, magas pontszámot kap.
- **C SZAKMAI KIEGÉSZÍTÉS:** NeuTraL AD: Neural Transformation Learning for Anomaly Detection; DCL-alapú pontszám. A teljes képlet a tananyagban van.

### 8. Miért két modell?

- **A RÖVID VÁLASZ:** Két különböző tanulási elv, azonos mérési szabályokkal.
- **B EGYSZERŰ MAGYARÁZAT:** Így nem egyetlen módszerre teszünk mindent. A sorrendet a mérések döntik el.
- **C SZAKMAI KIEGÉSZÍTÉS:** Nincs előre kihirdetett győztes; a szintetikus POC nem döntés.

### 9. Miért nem Isolation Forest?

- **A RÖVID VÁLASZ:** Mert nem önfelügyelt tanulás.
- **B EGYSZERŰ MAGYARÁZAT:** A végleges irány kizárólag SSL modelleket vár el, ezért nem ezt választom. Az Isolation Forest klasszikus fa-alapú detektor.
- **C SZAKMAI KIEGÉSZÍTÉS:** ADR-003 / BR-03: IF, OCSVM, LOF, PCA kizárva.

### 10. Mi a CIC-IDS2017?

- **A RÖVID VÁLASZ:** A primer benchmarknak választott nyilvános hálózati forgalmi adathalmazom.
- **B EGYSZERŰ MAGYARÁZAT:** Egy sor egy kapcsolat összefoglalója: időtartam, bájtok, csomagok és hasonló jellemzők. Ezt az adathalmazt én választottam primer benchmarknak.
- **C SZAKMAI KIEGÉSZÍTÉS:** A prezentációban saját technikai döntésként mutatom. Az Engelen-féle javított kiadás szakmai javaslat. A történeti ADR-002 rekord változatlan.

### 11. Mi az anomáliapontszám?

- **A RÖVID VÁLASZ:** A gyanú mértékét jelző szám.
- **B EGYSZERŰ MAGYARÁZAT:** Minél magasabb, annál gyanúsabb lehet az esemény. Önmagában nem bizonyít támadást.
- **C SZAKMAI KIEGÉSZÍTÉS:** S(x) modellfüggő; a Masked DAE-nél rekonstrukciós hiba, a NeuTraL AD-nél DCL-alapú érték.

### 12. Mi a küszöbérték?

- **A RÖVID VÁLASZ:** A vonal, amely felett riasztunk.
- **B EGYSZERŰ MAGYARÁZAT:** Külön normál validációs adatból állítom be, nem a teszthalmazból.
- **C SZAKMAI KIEGÉSZÍTÉS:** γ = Q_{1-α}(S(val_normal)); riasztás ha S(x) ≥ γ.

### 13. Mi a téves riasztás?

- **A RÖVID VÁLASZ:** Normál esemény gyanúsként jelölése.
- **B EGYSZERŰ MAGYARÁZAT:** Ez zavaró lehet az elemzőnek, ezért mérem és kontrollálom.
- **C SZAKMAI KIEGÉSZÍTÉS:** FPR = false positive rate; elválasztjuk a cél-FPR-t a mért FPR-től.

### 14. Hogyan ellenőrzöd a rendszert?

- **A RÖVID VÁLASZ:** Külön tanító-, validációs és teszthalmazon.
- **B EGYSZERŰ MAGYARÁZAT:** Tanít, küszöböt állít, majd független teszten mér találatot és téves riasztást.
- **C SZAKMAI KIEGÉSZÍTÉS:** AP elsődleges; AUROC, TPR, FPR; tervezett LOAFO.

### 15. Mi készült el eddig?

- **A RÖVID VÁLASZ:** Specifikáció, technikai terv, tananyag és szintetikus POC.
- **B EGYSZERŰ MAGYARÁZAT:** A prezentációk és a learning csomag készen állnak. A teljes CIC-kísérlet még nem.
- **C SZAKMAI KIEGÉSZÍTÉS:** Élő PM-tábla és Discussant 2 peer/dátum még külső/manuális függőség.

### 16. Mi lesz a következő félévben?

- **A RÖVID VÁLASZ:** Adatelőkészítés, modellek, tanítás, mérés, alkalmazás, dokumentáció.
- **B EGYSZERŰ MAGYARÁZAT:** Hat lépésben épül fel a megvalósítás. Pontos naptári dátumot nem találok ki.
- **C SZAKMAI KIEGÉSZÍTÉS:** M1–M6 / WP-01–WP-16 a roadmapben.


## További gyakori kérdések

### 17. Blokkolja a rendszer a forgalmat?

- **A RÖVID VÁLASZ:** Nem.
- **B EGYSZERŰ MAGYARÁZAT:** Passzív elemző: pontszámot és listát ad.
- **C SZAKMAI KIEGÉSZÍTÉS:** ADR-001 / FR-18: nincs automatikus IPS-blokkolás.

### 18. Mi a különbség a funkcionális és nem-funkcionális követelmény között?

- **A RÖVID VÁLASZ:** FR = mit csinál; NFR = milyen minőségben.
- **B EGYSZERŰ MAGYARÁZAT:** Például FR: adjon gyanús listát. NFR: fusson hallgatói gépen is.
- **C SZAKMAI KIEGÉSZÍTÉS:** A specifikáció FR-01..20 és NFR-01..07 szerint dokumentálva.

### 19. Mi az AP?

- **A RÖVID VÁLASZ:** Average Precision, rangsorolási mutató.
- **B EGYSZERŰ MAGYARÁZAT:** Azt nézi, mennyire kerülnek előre a valódi támadások a listában.
- **C SZAKMAI KIEGÉSZÍTÉS:** Ritka támadásnál jobb, mint az accuracy; nem azonos a trapéz PR-AUC-val.

### 20. Mi az FPR és a TPR?

- **A RÖVID VÁLASZ:** FPR: téves riasztási arány; TPR: találati arány.
- **B EGYSZERŰ MAGYARÁZAT:** Azt nézem, mennyit téved normálon, és mennyit talál meg a támadásokból.
- **C SZAKMAI KIEGÉSZÍTÉS:** Cél-FPR a küszöbállításnál, mért FPR a teszten.

### 21. Mi a validációs adat szerepe?

- **A RÖVID VÁLASZ:** A küszöb beállítása.
- **B EGYSZERŰ MAGYARÁZAT:** Külön normál adatokból választjuk ki a riasztási vonalat.
- **C SZAKMAI KIEGÉSZÍTÉS:** val_normal; a test nem vesz részt küszöbállításban.

### 22. Miért kell tisztítani az adatot?

- **A RÖVID VÁLASZ:** Mert lehetnek hibák és zajos mezők.
- **B EGYSZERŰ MAGYARÁZAT:** Rossz adatból rossz tanulság születik.
- **C SZAKMAI KIEGÉSZÍTÉS:** CICFlowMeter hibák / Engelen et al. dokumentált korlátok.

### 23. Mi a flow?

- **A RÖVID VÁLASZ:** Egy hálózati kapcsolat összefoglalója.
- **B EGYSZERŰ MAGYARÁZAT:** Nem nyers csomagfolyamként nézem, hanem statisztikai sorokként.
- **C SZAKMAI KIEGÉSZÍTÉS:** Időtartam, bájt, csomag, inter-packet time jellemzők.

### 24. Mi a Masked DAE magyarázhatósága?

- **A RÖVID VÁLASZ:** Megmondja, mely jellemzők tértek el leginkább.
- **B EGYSZERŰ MAGYARÁZAT:** Ha a helyreállítás rossz, látszik, mely oszlopok voltak gyanúsak.
- **C SZAKMAI KIEGÉSZÍTÉS:** Top-k reziduum / FR-19.

### 25. Mi a NeuTraL AD előnye táblázatos adatnál?

- **A RÖVID VÁLASZ:** Nem kell kézi képszerű augmentáció.
- **B EGYSZERŰ MAGYARÁZAT:** A háló maga tanulja a módosításokat.
- **C SZAKMAI KIEGÉSZÍTÉS:** Tanult transzformációk + DCL; részletek a learning anyagban.

### 26. Mi a POC?

- **A RÖVID VÁLASZ:** Kis ellenőrző próba.
- **B EGYSZERŰ MAGYARÁZAT:** Azt nézi, hogy a kód szerződése helyes-e, nem a teljes CIC eredményt.
- **C SZAKMAI KIEGÉSZÍTÉS:** poc/ szintetikus smoke; SYNTHETIC_SMOKE_ONLY_NOT_CICIDS2017.

### 27. Mi a Streamlit szerepe?

- **A RÖVID VÁLASZ:** Tervezett felhasználói felület.
- **B EGYSZERŰ MAGYARÁZAT:** Négy nézet: betöltés, előkészítés, futtatás, eredmények.
- **C SZAKMAI KIEGÉSZÍTÉS:** 2. féléves MVP; a dián wireframe.

### 28. Mi a PyTorch szerepe?

- **A RÖVID VÁLASZ:** A neurális modellek keretrendszere.
- **B EGYSZERŰ MAGYARÁZAT:** Mindkét SSL modell ugyanazon a stacken valósítható meg.
- **C SZAKMAI KIEGÉSZÍTÉS:** ADR-005 egységes stack.

### 29. Mi a leakage?

- **A RÖVID VÁLASZ:** Olyan információ, ami csaláshoz vezet a mérésben.
- **B EGYSZERŰ MAGYARÁZAT:** Például ha azonosító vagy tesztinfo beszivárog a tanításba.
- **C SZAKMAI KIEGÉSZÍTÉS:** Flow ID / IP / Timestamp és label oszlopok kizárása.

### 30. Mi az accuracy baja ritka támadásnál?

- **A RÖVID VÁLASZ:** Félrevezetően magas lehet.
- **B EGYSZERŰ MAGYARÁZAT:** Ha minden sort normálnak mondunk, és a támadás ritka, az accuracy akkor is magas.
- **C SZAKMAI KIEGÉSZÍTÉS:** Ezért AP, TPR/FPR fontosabb.

### 31. Mi a LOAFO?

- **A RÖVID VÁLASZ:** Ismeretlen támadáscsalád általánosítási tesztje.
- **B EGYSZERŰ MAGYARÁZAT:** Egy családot kihagyunk a hangolásból, és azon mérünk.
- **C SZAKMAI KIEGÉSZÍTÉS:** 2. félévre tervezett protokoll; még nincs kész CIC-eredmény.

### 32. Mi a különbség a cél-FPR és a mért FPR között?

- **A RÖVID VÁLASZ:** A cél a beállítás, a mért az eredmény.
- **B EGYSZERŰ MAGYARÁZAT:** A küszöböt cél-FPR alapján állítjuk; a teszten megnézem a tényleges FPR-t.
- **C SZAKMAI KIEGÉSZÍTÉS:** ADR-004 szerinti szétválasztás.

### 33. Mi a τ és a γ különbsége?

- **A RÖVID VÁLASZ:** τ hőmérséklet, γ küszöb.
- **B EGYSZERŰ MAGYARÁZAT:** A τ a NeuTraL AD tanulásának élességét állítja. A γ a riasztási vonal.
- **C SZAKMAI KIEGÉSZÍTÉS:** Soha nem cserélhetők fel.

### 34. Van előre győztes modell?

- **A RÖVID VÁLASZ:** Nincs.
- **B EGYSZERŰ MAGYARÁZAT:** A mérések döntik el a sorrendet.
- **C SZAKMAI KIEGÉSZÍTÉS:** Tudományos semlegesség ADR-003 szerint.

### 35. Mit nem szabad állítani a védésen?

- **A RÖVID VÁLASZ:** Kész CIC-eredményt vagy automatikus blokkolást.
- **B EGYSZERŰ MAGYARÁZAT:** Ne mondd, hogy a pontszám támadási valószínűség, és ne hirdess győztest.
- **C SZAKMAI KIEGÉSZÍTÉS:** Evidenciák: szakirodalom / szintetikus POC / tervezett CIC külön.

### 36. Mi a passzív hatókör?

- **A RÖVID VÁLASZ:** Csak figyel és jelez.
- **B EGYSZERŰ MAGYARÁZAT:** Nem indít támadást és nem kapcsol le forgalmat.
- **C SZAKMAI KIEGÉSZÍTÉS:** ADR-001.

### 37. Miért kell külön teszthalmaz?

- **A RÖVID VÁLASZ:** Hogy függetlenül ellenőrizzünk.
- **B EGYSZERŰ MAGYARÁZAT:** A modell ne lássa előre a vizsgát.
- **C SZAKMAI KIEGÉSZÍTÉS:** train/val/test szerepek élesen elválasztva.

### 38. Mi a wireframe?

- **A RÖVID VÁLASZ:** Vázlatos felületi terv.
- **B EGYSZERŰ MAGYARÁZAT:** Megmutatja a nézeteket, de nem kész termék.
- **C SZAKMAI KIEGÉSZÍTÉS:** 14. dia: TERVEZETT FELÜLET.

### 39. Mi készült a tanulóanyagban?

- **A RÖVID VÁLASZ:** 16 fejezet, teljes szöveg, fogalomtár, 45+ kérdés.
- **B EGYSZERŰ MAGYARÁZAT:** Nulláról építkezik, és három szinten ad választ.
- **C SZAKMAI KIEGÉSZÍTÉS:** training + script + notes + Q&A szinkronban a 16 diával.

### 40. Mi az ADR?

- **A RÖVID VÁLASZ:** Rögzített architektúra-döntés.
- **B EGYSZERŰ MAGYARÁZAT:** Leírja, mit döntöttünk és miért.
- **C SZAKMAI KIEGÉSZÍTÉS:** ADR-001..005.

### 41. Mi a GitHub szerepe?

- **A RÖVID VÁLASZ:** Verziókezelés és publikálás.
- **B EGYSZERŰ MAGYARÁZAT:** Itt van a kód, a dokumentáció és a prezentáció.
- **C SZAKMAI KIEGÉSZÍTÉS:** main ágon elérhető raw PowerMD linkekkel.

### 42. Mi a pandas és a Parquet szerepe?

- **A RÖVID VÁLASZ:** Adatkezelés és hatékony tárolás.
- **B EGYSZERŰ MAGYARÁZAT:** pandas a táblákhoz, Parquet a mentéshez.
- **C SZAKMAI KIEGÉSZÍTÉS:** Nagy CIC tábláknál fontos a hatékonyság.

### 43. Mi a pytest szerepe?

- **A RÖVID VÁLASZ:** Automatikus ellenőrzés.
- **B EGYSZERŰ MAGYARÁZAT:** A POC szerződéseit teszteli.
- **C SZAKMAI KIEGÉSZÍTÉS:** 13 szintetikus teszt a poc/tests alatt.

### 44. Mi a különbség a publikált eredmény és a saját mérés között?

- **A RÖVID VÁLASZ:** A publikált másoké; a saját még részben tervezett.
- **B EGYSZERŰ MAGYARÁZAT:** A szakirodalmi szám nem a mi CIC-eredményünk.
- **C SZAKMAI KIEGÉSZÍTÉS:** Három evidenciakategória kötelezően elválasztva.

### 45. Mi a Discussant 2?

- **A RÖVID VÁLASZ:** Technikai opponensi feladat.
- **B EGYSZERŰ MAGYARÁZAT:** Peer, dátum és rubrika egy része még UNKNOWN.
- **C SZAKMAI KIEGÉSZÍTÉS:** docs/discussant-2-checklist.md.

### 46. Mi a legnagyobb kockázat?

- **A RÖVID VÁLASZ:** Rossz adat és téves riasztások.
- **B EGYSZERŰ MAGYARÁZAT:** Ha az adat zajos, vagy túl sok a téves jelzés, az elemző nem bízik a listában.
- **C SZAKMAI KIEGÉSZÍTÉS:** Emellett ismeretlen események és számítási korlátok.

## Rövid 10–12 perces főpróba-időzítés (opcionális)

| Perc | Diák | Fókusz |
| --- | --- | --- |
| 0:00–0:40 | 01–02 | Bemutatkozás + változások |
| 0:40–2:00 | 03–04 | Mit tud / hogyan használom |
| 2:00–5:00 | 05–08 | SSL + két modell + miért kettő |
| 5:00–7:30 | 09–11 | Adat + pontszám + ellenőrzés |
| 7:30–9:30 | 12–14 | Architektúra + stack + UI |
| 9:30–11:00 | 15–16 | Terv + kockázatok + zárás |
| 11:00+ | — | Kérdések |

> A pontos időtartam kurzusfüggő. Ez csak gyakorló keret, nem kötelező limit.