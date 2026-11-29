# PowerMD hozzáférési és telefonos távirányító útmutató (`2026-ST-02`)

Ez az útmutató a **hivatalos PowerMD dokumentáció** (`https://books.atomforge.eu/powermd/`) és a `https://powermd.atomforge.eu/render` valós böngészős ellenőrzése alapján készült.

> **Domain-megjegyzés:** A `https://powermd.atom-forge.eu` automatikusan `HTTP 302` átirányítással a `https://powermd.atomforge.eu` címre mutat — mindkettő működik.

---

## 1. Közvetlen prezentáció-linkek

> **Fontos:** Amíg a PR #1 (`cursor/ha-projekt-presentation-2-master`) nincs beolvasztva a `main` ágra, a **PR-ág linkjei** tartalmazzák a végleges `03-presentation-1-revised.md` és `04-presentation-2.md` fájlokat. **Publikus GitHub repó** esetén a PowerMD automatikusan nyers Markdownná alakítja a normál GitHub `blob` URL-t is; **privát repó** esetén a linkes megnyitás nem működik — használd a **3. pontban leírt helyi fájl (`Choose file`)** módszert!

### A) Jelenlegi PR-ág linkek (`cursor/ha-projekt-presentation-2-master`) — *beolvasztás előtt*

| Prezentáció | GitHub fájl URL (*Open from a link*-be másolható) | Közvetlen PowerMD Play URL |
| --- | --- | --- |
| **Presentation 2 (2026-12-02, fő védés)** | `https://github.com/MrBombOn/HA-PROJEKT/blob/cursor/ha-projekt-presentation-2-master/00-project/04-presentation-2.md` | `https://powermd.atomforge.eu/play?src=https%3A%2F%2Fraw.githubusercontent.com%2FMrBombOn%2FHA-PROJEKT%2Fcursor%2Fha-projekt-presentation-2-master%2F00-project%2F04-presentation-2.md` |
| **Presentation 1 (átdolgozott SSL-változat)** | `https://github.com/MrBombOn/HA-PROJEKT/blob/cursor/ha-projekt-presentation-2-master/00-project/03-presentation-1-revised.md` | `https://powermd.atomforge.eu/play?src=https%3A%2F%2Fraw.githubusercontent.com%2FMrBombOn%2FHA-PROJEKT%2Fcursor%2Fha-projekt-presentation-2-master%2F00-project%2F03-presentation-1-revised.md` |
| **Presentation 1 (eredeti 2026-10-21, történeti)** | `https://github.com/MrBombOn/HA-PROJEKT/blob/main/00-project/03-presentation-1.md` | `https://powermd.atomforge.eu/play?src=https%3A%2F%2Fraw.githubusercontent.com%2FMrBombOn%2FHA-PROJEKT%2Fmain%2F00-project%2F03-presentation-1.md` |

### B) `main` ág linkek — *miután a tulajdonos beolvasztotta a PR #1-et*

- **Presentation 2:** `https://powermd.atomforge.eu/play?src=https%3A%2F%2Fraw.githubusercontent.com%2FMrBombOn%2FHA-PROJEKT%2Fmain%2F00-project%2F04-presentation-2.md`
- **Presentation 1 (revised):** `https://powermd.atomforge.eu/play?src=https%3A%2F%2Fraw.githubusercontent.com%2FMrBombOn%2FHA-PROJEKT%2Fmain%2F00-project%2F03-presentation-1-revised.md`

---

## 2. Megnyitás számítógépen (lépésről lépésre)

1. Nyisd meg a `https://powermd.atomforge.eu` oldalt (vagy kattints közvetlenül a fenti `play?src=...` linkre).
2. A kezdőlapon kattints az **Open from a link** gombra.
3. Illeszd be a fenti publikus GitHub URL-t (vagy `raw.githubusercontent.com` URL-t) → kattints az **Open presentation** gombra.
4. Válts teljes képernyőre (`F11` vagy a lebegő alsó sáv Teljes képernyő ikonja).
5. **Gyorsbillentyűk:** `→` / `Space` következő dia/lépés, `←` előző, `Esc` kilépés.

---

## 3. Helyi fájl megnyitása — privát repó és offline/Wi-Fi tartalék (AJÁNLOTT!)

Ha a repó privát, vagy a teremben lassú/nincs internet:

1. Töltsd le előre a laptopodra a `00-project/04-presentation-2.md` (és opcionálisan `03-presentation-1-revised.md`) fájlt.
2. Nyisd meg a `https://powermd.atomforge.eu` oldalt a böngészőben → kattints a **Choose file** gombra → válaszd ki a helyi `.md` fájlt.
   - *A PowerMD hivatalos dokumentációja szerint a fájl a böngészőben marad, **nem töltődik fel szerverre**, így privát repónál is biztonságosan és gyorsan működik.*
3. **Teljes offline tartalék (ha a böngésző sem éri el a PowerMD-t):** a védés előtti este exportálj egy PDF-et a `https://powermd.atomforge.eu/render` oldalon (vagy Chrome Print → Save as PDF fekvő 16:9 elrendezéssel), és mentsd el a laptopodra.

---

## 4. Telefonos távirányító és rejtett `@note` előadói jegyzetek

A PowerMD beépített telefonos távirányítója (`Remote`) megjeleníti az aktuális dia címét, a két haladási sávot (diák + reveal lépések), a rejtett `<!-- @note -->` előadói jegyzeteket, a következő dia címét, valamint a **Previous / Next** és **Slides** gombokat — miközben a projektoron a hallgatóság **semmit nem lát** a jegyzetekből.

### Párosítás menete (hivatalos PowerMD UI)

1. Nyisd meg a prezentációt a számítógépen (teljes képernyőn vagy ablakban).
2. Mozgasd meg az egeret, hogy előbújjon az alsó lebegő vezérlősáv.
3. Kattints a **telefon ikonra** (*Remote*) → kattints a **Start remote** gombra.
4. Olvasd be a megjelenő **QR-kódot** a telefonoddal (vagy használd a **Copy link** gombot).
5. A telefon böngészőjében megjelenik egy véletlen **háromszavas azonosító** (pl. *„calm teal falcon”*).
6. A számítógépen az **Awaiting approval** rész alatt kattints az **Approve** gombra a háromszavas név ellenőrzése után.
7. Kész! A telefonodról lapozhatsz és olvashatod a `<!-- @note -->` blokkokat (FŐ MONDAT, MONDD EL, FOGALMAK, FIGYELJ, ÁTVEZETÉS, VÁRHATÓ KÉRDÉS).

> **Hivatalos biztonsági figyelmeztetés:** A PowerMD dokumentáció szerint a telefonos távirányító relay üzenetei nincsenek végponttól végpontig titkosítva — **ne tárolj jelszavakat vagy bizalmas adatokat** a `@note` jegyzetekben. (A mi jegyzeteink kizárólag publikus szakmai előadói vázlatot tartalmaznak.)

### Telefonos tartalék (ha a QR-párosítás blokkolva van az egyetemi Wi-Fi-n)

Nyisd meg a telefonodon (offline jegyzetként / GitHub mobilon / böngészőben) az önálló jegyzetfájlokat:
- **Presentation 2 telefonos jegyzet:** [`learning/presentation-2-notes.md`](presentation-2-notes.md)
- **Presentation 1 (revised) telefonos jegyzet:** [`learning/presentation-1-notes.md`](presentation-1-notes.md)
- **Villámismétlés (2–3 perc):** [`learning/quick-revision.md`](quick-revision.md)

---

## 5. Védés előtti 3 perces technikai ellenőrzőlista (2026-12-02 reggel)

- [ ] A `04-presentation-2.md` lementve lokálisan a laptopra (+ vészhelyzeti PDF).
- [ ] `https://powermd.atomforge.eu` megnyitva, tesztlapozás 1–13. diáig: Mermaid diagramok (9. és 11. dia) és LaTeX képletek (5., 6., 9. dia) tisztán látszanak.
- [ ] Telefonos **Start remote → QR → Approve** kipróbálva; telefon „Ne zavarjanak” módban, képernyőzár 10+ percre állítva.
- [ ] `learning/presentation-2-notes.md` előkészítve tartalék fülön.
