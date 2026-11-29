# Hallgatói felkészítő csomag — 2026-ST-02 (Presentation 2 + SSL-újratervezés)

**Hallgató:** Horváth Ádám (DJLZI4)  
**Célhatáridő:** **2026-12-02 reggel** (Presentation 2 — *Kezdeti technikai javaslat*)

Ez a mappa azért készült, hogy az előadás napján **felolvasás nélkül, saját szavaiddal** és magabiztos műszaki háttérrel tudd megvédeni a projekt kizárólagos önfelügyelt (SSL) újratervezését, a CIC-IDS2017 protokollt és a technológiai stacket.

---

## 1. A tananyag felépítése

| Fájl | Tartalom | Mikor olvasd? |
| --- | --- | --- |
| [`01-ssl-alapok-es-modellek.md`](01-ssl-alapok-es-modellek.md) | SSL vs klasszikus modellek, Masked DAE és NeuTraL AD működése, DCL, miért nincs előre győztes | **1. lépés** |
| [`02-adat-es-ertekelesi-protokoll.md`](02-adat-es-ertekelesi-protokoll.md) | CIC-IDS2017 hibák (Engelen 2021 / Liu 2022), szivárgásmentes split, ADR-004 küszöb, PR-AUC, LOAFO | **2. lépés** |
| [`03-technologiai-stack-es-architektura.md`](03-technologiai-stack-es-architektura.md) | PyTorch, `pandas`+Parquet, `sklearn` korlátja, Streamlit MVP, `pytest`/`ruff`, GitHub Projects | **3. lépés** |
| [`04-fogalomtar.md`](04-fogalomtar.md) | Gyors szótár L1–L3 tudásszintekkel és 1 mondatos szóbeli definíciókkal | Folyamatos ismétléshez |
| [`05-kerdesbank-es-vedesi-trening.md`](05-kerdesbank-es-vedesi-trening.md) | 30 védési kérdés mintaválaszokkal + 10 perces főpróba + „5 perc indulás előtt” puskázó | **4. lépés + 12-02 reggel** |

---

## 2. Tudásszintek (prioritás)

- **L3 (Kötelező szóban, kérdésre azonnal):** Miért nincs Isolation Forest/OCSVM/PCA; mi a Masked DAE és mi a NeuTraL AD; mi az a DCL; miért `train_normal` / `val_normal` / `test`; hogyan választunk küszöböt (`val_normal` 1% FPR cél); miért PR-AUC és TPR@1%FPR; mik a CIC-IDS2017 hibái (Engelen 2021); mi van a hatókörön kívül (nincs blokkolás/támadás).
- **L2 (Érteni kell és megindokolni):** SCARF / SubTab szerepe tartalékként; PyTorch vs scikit-learn; Parquet előnyei; Streamlit vs CLI; LOAFO általánosítás; hétfői vs kedd–pénteki `BENIGN` eloszláseltolódás.
- **L1 (Háttértudás, ha rákérdeznek):** Csomag-szekvencia és gráf-SSL (Koukoulis et al., 2025) miért maradt kívül a táblázatos MVP-n; ADR-fájlok szerkezete.

---

## 3. PowerMD használat a védésen (projektor + telefon)

1. Nyisd meg böngészőben a [PowerMD](https://powermd.atom-forge.eu/) oldalt.
2. Válaszd az **Open from a link** opciót, és másold be a `00-project/04-presentation-2.md` nyers GitHub URL-jét (vagy töltsd be helyben a fájlt).
3. Párosítsd a telefonos távirányítót: a telefonon látszanak a `<!-- @note -->` blokkok (**FŐ MONDAT / MONDD EL / FOGALMAK / FIGYELJ**), a kivetítőn **nem**.
4. **Aranyszabály:** A dián látható szöveget soha ne olvasd fel! A telefonos `FŐ MONDAT` csak támpont, a közönség felé fordulva beszélj.
