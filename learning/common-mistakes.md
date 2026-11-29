# Gyakori védési és módszertani hibák (`common-mistakes.md`)

Ez a lista összegyűjti azokat a hibákat, amelyeket a témavezető, az oktató vagy a *discussant* azonnal kiszúr egy önfelügyelt hálózati anomáliadetektálási védésen — és megadja a pontos, védhető ellenlépést.

---

## 1. Módszertani és modellválasztási hibák

| # | Gyakori hiba (NE MONDD / NE TEDD) | Miért buktatja meg a védést? | Helyes megfogalmazás |
| --- | --- | --- | --- |
| 1 | „Az Isolation Forest a baseline-unk / tartalékunk.” | Ellentmond az `ADR-003` kizárólagos SSL-döntésének (`BR-03`). | „Kizárólag önfelügyelt (SSL) modellekkel dolgozunk: Masked DAE és NeuTraL AD. Tartalék esetén is csak SSL (MCM / SCARF / SubTab) jöhet szóba.” |
| 2 | „A NeuTraL AD biztosan jobb lesz, mint a Masked DAE.” | Előre kihirdetett győztes mérés nélkül (`ADR-003`). | „Nincs előre kihirdetett győztes; a két modell eltérő indukciós torzítást vizsgál, a rangsort a 2. félév CIC-IDS2017 mérései döntik el.” |
| 3 | „Már van 97%-os eredményünk a CIC-IDS2017-en!” | A `poc/ssl_smoke.py` **szintetikus** füstteszt, nem CIC-benchmark (`BR-10`). | „Mért CIC-IDS2017 számaink még nincsenek; a `poc/` kizárólag szintetikus szerződés-ellenőrző füstteszt (13/13 zöld teszt).” |
| 4 | „Az SSL egyáltalán nem használ címkét sehol.” | Félrevezető: tanításnál tényleg nem, de a végső kiértékeléshez (`test`, LOAFO) kellenek a címkék. | „A tanítás kizárólag címke nélküli/normál (`BENIGN`) forgalmon zajlik; a támadáscímkék csak a szeparált végső méréshez kellenek.” |
| 5 | „A Masked DAE tesztidőben is maszkolja a flow-kat.” | Véletlen zajt vinne az inferenciába, nem lenne determinisztikus. | „A maszkolás ($\tilde{x}=(1-m)\odot x+\epsilon$) csak tanítási pretext feladat; tesztidőben a tiszta normalizált bemeneten mérjük az MSE-t.” |

---

## 2. Adatkezelési, matematikai és kiértékelési hibák

| # | Gyakori hiba (NE MONDD / NE TEDD) | Miért kritikus hiba? | Helyes gyakorlat |
| --- | --- | --- | --- |
| 6 | „A `RobustScaler`-t az egész adaton illesztjük split előtt.” | Klasszikus *preprocessing leakage* (`FR-08`). | „`fit` kizárólag `train_normal`-on; `val_normal` és `test` csak `transform`.” |
| 7 | „Bennmarad az IP-cím és a Timestamp, mert növeli a pontosságot.” | A modell a labor-IP-t és az időablakot tanulja meg, nem a forgalmi mintát (`BR-02`). | „`Flow ID`, `Source IP`, `Destination IP`, `Timestamp` és a címkeoszlop tiltva a modell bemenetén.” |
| 8 | „A $\tau$ a küszöbünk, és garantálja a pontosan 1% teszt FPR-t.” | Két hiba egyszerre: $\tau$ a NeuTraL AD hőmérséklete (a küszöb **$\gamma$**!), és drift miatt a megfigyelt teszt FPR eltérhet a validációs $\alpha$-tól! | „A döntési küszöb $\gamma = Q_{1-\alpha}(S(\text{val\_normal}))$ ($\alpha=1\%$ validációs cél), és külön riportáljuk a ténylegesen megfigyelt teszt FPR-t.” |
| 9 | „99% accuracy-t célzunk / az AP és a trapezoid PR-AUC ugyanaz.” | Accuracy ritka támadásoknál torzít; AP és trapezoid PR-AUC pedig eltérő képletű (Davis & Goadrich, ICML 2006). | „Elsődleges rangsormetrika az **Average Precision (AP)**, mellette külön **trapezoid PR-AUC**, **AUROC**, **$\text{TPR}(\gamma)$**, **ROC TPR@FPR** és **LOAFO**.” |
| 10 | „Az Engelen-kiadás már külön előjóváhagyott / a >25% saját mérés.” | A témavezető a **CIC-IDS2017**-et hagyta jóvá; az Engelen-kiadás ajánlott, a >25% pedig Engelen et al. (2021) irodalmi ténye (`ADR-002`). | „A CIC-IDS2017 jóváhagyott benchmark; az Engelen et al. (2021/2022) javított kiadást ajánljuk a >25% TCP appendix hiba kezelésére.” |

---

## 3. Hatóköri, projektmenedzsment- és higiéniás hibák

| # | Gyakori hiba | Megoldás |
| --- | --- | --- |
| 11 | „A rendszer automatikusan blokkolja a gyanús IP-ket a tűzfalon.” | **Tilos!** Passzív elemzői detekció (`ADR-001`, `UC-06`, `FR-18`). |
| 12 | „Már van élő GitHub Projects táblánk, ami hivatalosan kiváltotta a Trellót.” | **Nem igaz!** Élő tábla még nincs, a Trello kiváltása oktatói megerősítésre vár; a kész feladatszerkezet (`WP-01..16`) a `00-project/05-project-2-roadmap.md`-ben van. |
| 13 | „Felolvasom a diákat, mert ott minden rajta van.” | A kivetített dián rövid vázlat van; beszélj a közönséghez a telefonos `@note` (`FŐ MONDAT` / `MONDD EL`) alapján. |
| 14 | „Minden hivatkozásunk peer-reviewed.” | Pontatlan: 20 hivatkozásunk lektorált, 2 háttér-preprint (Wang et al., 2024; Koukoulis et al., 2025) — a `docs/references.md` nyíltan különválasztja őket. |
| 15 | „A 2026-10-21-i P1-et vagy a round-2 jelentkezést felülírtuk.” | Nem: mindkét történeti fájl érintetlen maradt; a frissítés a `03-presentation-1-revised.md`-ben és az `00-application.md`-ben érhető el. |
