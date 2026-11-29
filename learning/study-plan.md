# Felkészülési ütemterv — 2026-12-02 reggelig (`study-plan.md`)

**Cél:** Strukturált, időkeretes tanulási és főpróba-terv Ádámnak a **Presentation 2** (`2026-12-02` reggeli védés) biztos, jegyzet nélküli (csak telefonos `@note`-ra támaszkodó) megtartásához.

---

## Összesített időigény

- **Teljes, kényelmes felkészülés:** ~3,5 óra (3 blokkra bontva, 2–3 nap alatt kényelmesen teljesíthető).
- **Sűrített „utolsó esti” útvonal:** ~90 perc (1. + 3. blokk + 2 időzített főpróba).

---

## 1. blokk — Elméleti és matematikai alapok (60–75 perc)

1. **SSL és a két modell (25 perc):** Olvasd el a [`01-ssl-alapok-es-modellek.md`](01-ssl-alapok-es-modellek.md) anyagot. Ellenőrizd, hogy saját szavaiddal el tudod-e mondani 30 másodpercben a Masked DAE és a NeuTraL AD különbségét.
2. **Számításos példák (25 perc):** Haladj végig a [`mathematical-foundations.md`](mathematical-foundations.md) 4 numerikus példáján (`RobustScaler`, Masked DAE MSE + top-5 reziduum, NeuTraL AD DCL $K=3$, `val_normal` küszöb + Accuracy csapda).
3. **Adat és értékelési protokoll (20 perc):** Olvasd el a [`02-adat-es-ertekelesi-protokoll.md`](02-adat-es-ertekelesi-protokoll.md) fájlt; rögzítsd az Engelen et al. (2021) >25% TCP appendix tényt, a `val_normal` 1% FPR szabályt és a LOAFO szerepét.

**Önellenőrzés (1. blokk vége):** Csukd be a jegyzetet és rajzold fel papírra: `CIC CSV → tisztítás → train_normal/val_normal/test → Masked DAE + NeuTraL AD → val_normal τ → PR-AUC / LOAFO`.

---

## 2. blokk — Stack, szakirodalom és védési kérdésbank (60–75 perc)

1. **Stack és fogalomtár (20 perc):** Olvasd át a [`03-technologiai-stack-es-architektura.md`](03-technologiai-stack-es-architektura.md) és a [`04-fogalomtar.md`](04-fogalomtar.md) fájlokat.
2. **Gyakori hibák kiszűrése (15 perc):** Fuss végig a [`common-mistakes.md`](common-mistakes.md) 15 pontján — különösen a tiltott állításokon (nincs IF, nincs előre győztes, nincs mért CIC-szám, nincs blokkolás).
3. **45 védési kérdés aktív gyakorlása (35 perc):** A [`05-kerdesbank-es-vedesi-trening.md`](05-kerdesbank-es-vedesi-trening.md) kérdéseiből takard le a válaszokat, és hangosan válaszolj legalább a következő prioritású kérdésekre:
   - Kötelező mag: **1–6, 11–17, 22–29, 32–36, 41–43, 45**.
   - Jelöld meg magadnak azt a 3–4 kérdést, ahol megakadtál, és ismételd meg őket másnap.

---

## 3. blokk — PowerMD technikai próba és két időzített főpróba (45–60 perc)

1. **PowerMD ellenőrzés (15 perc):** A [`powermd-access-guide.md`](powermd-access-guide.md) alapján nyisd meg a `00-project/04-presentation-2.md`-t PowerMD-ben, csatlakoztasd a telefont a `@note` nézethez, és ellenőrizd a Mermaid-diagramok + LaTeX képletek megjelenését. Mentsd le offline tartaléknak a [`presentation-2-notes.md`](presentation-2-notes.md) fájlt is a telefonra.
2. **1. hangos főpróba stopperrel (12 perc):** A [`slide-by-slide-speaking-guide.md`](slide-by-slide-speaking-guide.md) alapján mondd el mind a 13 diát hangosan! Célidő: **8:30–9:30** (hogy maradjon levegő a kérdésekre).
3. **2. hangos főpróba csak a telefonos `@note`-tal (10 perc):** Most már ne nézd a részletes beszédtervet, csak a kivetített diát és a telefonos `FŐ MONDAT` / `MONDD EL` / `ÁTVEZETÉS` pontokat.

---

## Védés reggele (2026-12-02) — 15 perces bemelegítés

- **0–5. perc:** [`quick-revision.md`](quick-revision.md) átfutása.
- **5–10. perc:** Hangosan elmondani az 1. dia nyitását, a 6. dia (NeuTraL AD DCL) magyarázatát és a 9–10. dia (`val_normal` + LOAFO) összefoglalóját.
- **10–15. perc:** PowerMD link + helyi `.md` + telefonos [`presentation-2-notes.md`](presentation-2-notes.md) készenléti teszt.
