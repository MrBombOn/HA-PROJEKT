# Reális kétnapos felkészülési ütemterv — 2026-12-02 szerda reggelig (`study-plan.md`)

**Cél:** Nulláról indulva is biztos, saját szavas felkészülés a **16 diás Presentation 2** (`2026-12-02` szerda reggel) előadására és a tanári kérdésekre.

**Kötelező 6-lépéses prioritási sorrend:**
1. **A projekt megértése** (01–04. dia)
2. **A két választott SSL modell megértése** (05–08. dia)
3. **Az adat és a kiértékelés megértése** (09–11. dia)
4. **Az architektúra, stack, UI és ütemterv megértése** (12–16. dia)
5. **Mind a 16 dia hangos főpróbája**
6. **Tanári kérdések gyakorlása**

---

## 1. nap (hétfő, 2026-11-30) — Megértés nulláról: 1–4. prioritás (~2 óra)

| Időblokk | Prioritás | Anyag | Konkrét feladat és önellenőrzés |
| --- | --- | --- | --- |
| **0–25. perc** | 1. Projekt megértése | [`presentation-2-training.md`](presentation-2-training.md) **(01–04. fejezet)** | Olvasd el a 01–04. fejezet A–J részeit! **Teszt:** mondd el fejből 1 mondatban a projekt célját, mi jóváhagyott vs javasolt, és miért tilos a blokkolás. |
| **25–65. perc** | 2. SSL modellek | [`presentation-2-training.md`](presentation-2-training.md) **(05–08. fejezet)** + [`01-ssl-alapok-es-modellek.md`](01-ssl-alapok-es-modellek.md) | Értsd meg a kitakart szavas hasonlatot, a Masked DAE-t (maszk csak tanításkor!) és a NeuTraL AD-t ($K$ nézet, DCL, $\tau$ hőmérséklet). **Teszt:** 30 mp/modell fejből! |
| **65–95. perc** | 3. Adat és kiértékelés | [`presentation-2-training.md`](presentation-2-training.md) **(09–11. fejezet)** + [`mathematical-foundations.md`](mathematical-foundations.md) | Rögzítsd: CIC-IDS2017 jóváhagyott, Engelen javasolt (>25% irodalmi tény), `val_normal` $\gamma$ küszöb (nem $\tau$!), AP vs trapezoid PR-AUC, `TPR(γ)` vs ROC `TPR@FPR`, LOAFO. |
| **95–120. perc** | 4. Architektúra és hibák | [`presentation-2-training.md`](presentation-2-training.md) **(12–16. fejezet)** + [`common-mistakes.md`](common-mistakes.md) | Kövesd az 5-modulos pipeline-t, a stacket (`scikit-learn` csak skálázó/metrika!), a wireframe helykitöltőit és az M1–M6 sorrendet. Memorizáld a „Mit ne mondjak?” tiltólistát. |

---

## 2. nap (kedd, 2026-12-01) — 16-diás főpróba és Q&A: 5–6. prioritás (~2 óra)

| Időblokk | Prioritás | Anyag | Konkrét feladat és önellenőrzés |
| --- | --- | --- | --- |
| **0–20. perc** | Technikai próba | [`powermd-access-guide.md`](powermd-access-guide.md) | Nyisd meg a `00-project/04-presentation-2.md`-t `https://powermd.atomforge.eu`-n (linkről + helyi `Choose file`), próbáld ki a **Start remote → QR → Approve** párosítást, mentsd el a vészhelyzeti PDF-et és a `presentation-2-notes.md`-t telefonra. |
| **20–50. perc** | 5. Főpróba #1 | [`slide-by-slide-speaking-guide.md`](slide-by-slide-speaking-guide.md) | **1. hangos főpróba mind a 16 dián stopperrel** (cél: **8:30–9:45**). Figyelj az átvezető mondatokra és a 14. dia wireframe figyelmeztetésére! |
| **50–85. perc** | 6. Tanári Q&A | [`05-kerdesbank-es-vedesi-trening.md`](05-kerdesbank-es-vedesi-trening.md) | Takard le a válaszokat, és válaszolj hangosan legalább 25–30 kritikus kérdésre a **45** kérdésből (**1–6, 11–17, 22–29, 32–36, 41–45**). Jelöld ki a 3–4 nehezebbet! |
| **85–115. perc** | 5. Főpróba #2 | Csak a 16 dia + telefonos `@note` | **2. hangos főpróba** jegyzetfüzet nélkül, kizárólag a kivetített 16 diáról + telefonos `@note` (vagy `presentation-2-notes.md`) segítségével, majd a megakadó 3–4 kérdés újraválaszolása. |

---

## Védés reggele (szerda, 2026-12-02) — 15 perces bemelegítés

- **0–5. perc:** [`quick-revision.md`](quick-revision.md) átfutása.
- **5–10. perc:** Hangosan elpróbálni a 01. dia nyitását, a 06–07. dia modelleket ($\gamma$ vs $\tau$), a 10–11. dia kiértékelést (AP vs trapezoid PR-AUC, cél vs mért FPR, LOAFO) és a 16. dia lezárását.
- **10–15. perc:** Laptop + helyi `04-presentation-2.md` + vészhelyzeti PDF + telefonos `@note` / `presentation-2-notes.md` ellenőrzése.
