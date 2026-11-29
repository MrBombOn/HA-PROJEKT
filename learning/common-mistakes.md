# Gyakori védési és módszertani hibák (`common-mistakes.md`)

Ez a lista összegyűjti azokat a hibákat, amelyeket a témavezető, az oktató vagy a *discussant* azonnal kiszúr egy önfelügyelt hálózati anomáliadetektálási védésen — és megadja a pontos, védhető ellenlépést.

---

## 1. Módszertani és modellválasztási hibák

| # | Gyakori hiba (NE MONDD / NE TEDD) | Miért buktatja meg a védést? | Helyes megfogalmazás |
| --- | --- | --- | --- |
| 1 | „Az Isolation Forest a baseline-unk / tartalékunk.” | Ellentmond az `ADR-003` kizárólagos SSL-döntésének (`BR-03`). | „Kizárólag önfelügyelt (SSL) modellekkel dolgozunk: Masked DAE és NeuTraL AD. Tartalék esetén is csak SSL (SCARF/SubTab) jöhet szóba.” |
| 2 | „A NeuTraL AD biztosan jobb lesz, mint a Masked DAE.” | Előre kihirdetett győztes mérés nélkül (`ADR-003`). | „Nincs előre kihirdetett győztes; a két modell eltérő indukciós torzítást vizsgál, a rangsort a 2. félév CIC-IDS2017 mérései döntik el.” |
| 3 | „Már van 97%-os eredményünk a CIC-IDS2017-en!” | A `poc/ssl_smoke.py` **szintetikus** füstteszt, nem CIC-benchmark (`BR-10`). | „Mért CIC-IDS2017 számaink még nincsenek; a `poc/` kizárólag szintetikus szerződés-ellenőrző füstteszt.” |
| 4 | „Az SSL egyáltalán nem használ címkét sehol.” | Félrevezető: tanításnál tényleg nem, de a végső kiértékeléshez (`test`, LOAFO) kellenek a címkék. | „A tanítás kizárólag címke nélküli/normál (`BENIGN`) forgalmon zajlik; a támadáscímkék csak a szeparált végső méréshez kellenek.” |
| 5 | „A Masked DAE tesztidőben is maszkolja a flow-kat.” | Véletlen zajt vinne az inferenciába, nem lenne determinisztikus. | „A maszkolás csak tanítási pretext feladat; tesztidőben a tiszta normalizált bemeneten mérjük az MSE-t.” |

---

## 2. Adatkezelési és kiértékelési hibák

| # | Gyakori hiba (NE MONDD / NE TEDD) | Miért kritikus hiba? | Helyes gyakorlat |
| --- | --- | --- | --- |
| 6 | „A `RobustScaler`-t az egész adaton illesztjük split előtt.” | Klasszikus *preprocessing leakage* (`FR-08`). | „`fit` kizárólag `train_normal`-on; `val_normal` és `test` csak `transform`.” |
| 7 | „Bennmarad az IP-cím és a Timestamp, mert növeli a pontosságot.” | A modell a labor-IP-t és az időablakot tanulja meg, nem a forgalmi mintát (`BR-02`). | „`Flow ID`, `Source IP`, `Destination IP` és `Timestamp` tiltva a modell bemenetén.” |
| 8 | „A küszöböt a 99. percentilisre tesszük a teszten / hasraütéssel.” | *Threshold leakage* vagy indokolatlan küszöbválasztás (`ADR-004`). | „A küszöböt kizárólag a `val_normal` pontszámeloszlás 1%-os FPR-kvantiliséből rögzítjük; nulla `test`-hangolás.” |
| 9 | „99% accuracy-t célzunk meg.” | Ritka támadásoknál (<1%) a dummy modell is 99% accuracy-t kap. | „Elsődleges metrika a **PR-AUC**, mellette **AUROC**, **TPR @ 0,5%/1%/5% FPR** és **LOAFO**.” |
| 10 | „A CIC-IDS2017 hibátlan standard CSV.” | Engelen et al. (2021) és Liu et al. (2022) >25% TCP appendix és címkezajt tárt fel (`ADR-002`). | „Ismerjük az Engelen-féle hibákat, a javított kiadást preferáljuk, és nyers CSV-nél is verzió- és minőségjelentést készítünk.” |

---

## 3. Hatóköri, előadástechnikai és higiéniás hibák

| # | Gyakori hiba | Megoldás |
| --- | --- | --- |
| 11 | „A rendszer automatikusan blokkolja a gyanús IP-ket a tűzfalon.” | **Tilos!** Passzív elemzői detekció (`ADR-001`, `UC-06`, `FR-18`). |
| 12 | „Trellóban követjük a feladatokat.” | Elavult; hivatalos követő: **GitHub Projects** (`ADR-005`). |
| 13 | „Felolvasom a diákat, mert ott minden rajta van.” | A kivetített dián rövid vázlat van; beszélj a közönséghez a telefonos `@note` (`FŐ MONDAT` / `MONDD EL`) alapján. |
| 14 | „Minden hivatkozásunk peer-reviewed.” | Pontatlan: Wang et al. (2024) és Koukoulis et al. (2025) arXiv preprintek — lásd `docs/references.md`. |
| 15 | „A 2026-10-21-i P1-et felülírtuk.” | Nem: a `03-presentation-1.md` történeti rekordként érintetlen maradt; a frissítés a `03-presentation-1-revised.md`-ben van. |
