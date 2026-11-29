# PowerMD használati és megnyitási útmutató (AC-22)

Ez az útmutató lépésről lépésre bemutatja, hogyan nyisd meg a `00-project/04-presentation-2.md` és `00-project/03-presentation-1-revised.md` prezentációkat a **PowerMD** felületén, hogyan használd telefonon a `<!-- @note -->` előadói jegyzeteket, és mi a teendő offline vészhelyzetben.

---

## 1. Hivatkozások a két PowerMD-kompatibilis prezentációra

### A. A `main` ágról (a PR #1 merge-elése után ajánlott)
- **Presentation 2 (2026-12-02 védés):**  
  `https://raw.githubusercontent.com/MrBombOn/HA-PROJEKT/main/00-project/04-presentation-2.md`
- **Presentation 1 (átdolgozott SSL-változat):**  
  `https://raw.githubusercontent.com/MrBombOn/HA-PROJEKT/main/00-project/03-presentation-1-revised.md`

### B. A jelenlegi PR branchről (merge előtt, teszteléshez / főpróbához)
- **Presentation 2:**  
  `https://raw.githubusercontent.com/MrBombOn/HA-PROJEKT/cursor/ha-projekt-presentation-2-master/00-project/04-presentation-2.md`
- **Presentation 1 (átdolgozott):**  
  `https://raw.githubusercontent.com/MrBombOn/HA-PROJEKT/cursor/ha-projekt-presentation-2-master/00-project/03-presentation-1-revised.md`

---

## 2. Megnyitás PowerMD-ben (laptop + kivetítő)

1. Nyisd meg böngészőben: **[https://powermd.atom-forge.eu/](https://powermd.atom-forge.eu/)**.
2. Válaszd az **Open from a link** opciót, és másold be a fenti nyers GitHub URL-t (vagy használd a **Load local file** gombot a leklónozott repóból a `00-project/04-presentation-2.md` fájllal).
3. Ellenőrizd teljes képernyőn (`F` vagy Present gomb):
   - Minden dia szépen kifér túlcsordulás nélkül (`13` dia a P2-ben, `8` dia a P1-revised-ben).
   - A **Mermaid diagramok** (P2: 9. és 11. dia; P1-revised: 7. és 8. dia) és a **LaTeX képletek** (P2: 5., 6., 9. dia) rendesen renderelődnek.
   - A `<!-- @note -->` blokkok **nem** látszanak a kivetítőn.

---

## 3. Előadói nézet telefonon (Presenter View / Remote)

1. A PowerMD előadói módjában nyisd meg a telefonos / második kijelzős távvezérlő nézetet (a PowerMD által generált QR-kóddal vagy megosztási linkkel).
2. A telefonon diánként megjelennek a strukturált blokkok:
   - **FŐ MONDAT** — egyetlen kapaszkodó mondat.
   - **MONDD EL** — mit fejts ki saját szavaiddal (ne a diát olvasd!).
   - **FOGALMAK** — 1 mondatos definíciók hirtelen rákérdezés esetére.
   - **FIGYELJ** — tiltott állítások, buktatók.
   - **ÁTVEZETÉS** — következő diára mutató összekötő mondat.
   - **VÁRHATÓ KÉRDÉS** — tipikus oktatói / discussant rákérdezés + tömör válasz.

---

## 4. Offline és mobil tartalékterv (ha nincs Wi-Fi vagy QR-szinkron)

1. **Helyi fájl a laptopon:** Legyen leklónozva a repó (`git pull`), így internet nélkül is megnyitható a `.md` lokálisan a PowerMD-ben (vagy egy előre elmentett böngésző-PDF exportból).
2. **Önálló mobilos jegyzetfájlok (AC-21):** Ha a telefonos PowerMD-szinkron akadna, nyisd meg a telefonodon közvetlenül GitHubon vagy lementett Markdown/PDF-ként:
   - [`learning/presentation-2-notes.md`](presentation-2-notes.md) (13 dia)
   - [`learning/presentation-1-notes.md`](presentation-1-notes.md) (8 dia)

---

## 5. PowerMD szintaktikai szabályok (későbbi szerkesztéshez)

- **Frontmatter:** Lapos YAML (`title`, opcionálisan `table-scale`).
- **Diák:** `---` választja el őket; diaszintű direktívák (`<!-- @slide ... -->`, `<!-- @layout ... -->`, `<!-- @slide-theme ... -->`) mindig a dia legelején állnak.
- **Panelek:** A `***` elválasztók számának pontosan egyeznie kell a `@layout` egyedi betűinek számával (pl. `AA/BC` → 3 egyedi betű → 2 db `***`).
- **Aláhúzás (`_`) csapda:** A PowerMD az `_szó_` formát speciális szövegformázásként kezelheti, ezért minden `snake_case` nevet (`train_normal`, `val_normal`) tegyél **backtick** (`` ` ``) közé!
- **Jegyzetek:** A `<!-- @note -->` sor után azonnal `>` idézetblokk álljon a dia végén.
