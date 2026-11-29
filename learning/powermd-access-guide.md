# PowerMD hozzáférési és telefonos távirányító útmutató (`2026-ST-02`)

Ez az útmutató a **hivatalos PowerMD dokumentáció** (`https://prmd.atom-forge.eu/docs` → `https://books.atomforge.eu/powermd/`) és a `https://powermd.atomforge.eu/` + `/render` valós böngészős ellenőrzése alapján készült (headless Google Chrome, 4 felbontás: `1920×1080`, `1366×768`, `1280×720`, `1024×600`).

> **Domain-megjegyzés:** A `https://powermd.atom-forge.eu` automatikusan `HTTP 302` átirányítással a `https://powermd.atomforge.eu` címre mutat — mindkettő működik. A prezentációk megnyitása semmilyen lokális munkaállomástól nem függ.

---

## 1. Közvetlen GitHub és PowerMD linkek

> **Fontos:** **Publikus GitHub repó** esetén a PowerMD közvetlenül betölti a normál GitHub `blob` URL-t és a `raw.githubusercontent.com` URL-t is. **Privát repó** esetén a linkes megnyitás nem fér hozzá a fájlhoz — ilyenkor használd a **3. pontban leírt helyi fájl (`Choose file`)** módszert!

### A) `main` ág linkek (publikált főverzió)

| Prezentáció | GitHub fájl URL (*Open from a link*-be másolható) | Közvetlen PowerMD Play URL |
| --- | --- | --- |
| **Presentation 2 (16 dia, `2026-12-02` fő védés)** | `https://github.com/MrBombOn/HA-PROJEKT/blob/main/00-project/04-presentation-2.md` | `https://powermd.atomforge.eu/play?src=https%3A%2F%2Fraw.githubusercontent.com%2FMrBombOn%2FHA-PROJEKT%2Fmain%2F00-project%2F04-presentation-2.md` |
| **Presentation 1 (átdolgozott SSL, 8 dia)** | `https://github.com/MrBombOn/HA-PROJEKT/blob/main/00-project/03-presentation-1-revised.md` | `https://powermd.atomforge.eu/play?src=https%3A%2F%2Fraw.githubusercontent.com%2FMrBombOn%2FHA-PROJEKT%2Fmain%2F00-project%2F03-presentation-1-revised.md` |
| **Presentation 1 (eredeti `2026-10-21`, történeti)** | `https://github.com/MrBombOn/HA-PROJEKT/blob/main/00-project/03-presentation-1.md` | `https://powermd.atomforge.eu/play?src=https%3A%2F%2Fraw.githubusercontent.com%2FMrBombOn%2FHA-PROJEKT%2Fmain%2F00-project%2F03-presentation-1.md` |

### B) PR-ág linkek (`cursor/ha-projekt-presentation-2-master` — tartalék)

- **Presentation 2 (16 dia):** `https://powermd.atomforge.eu/play?src=https%3A%2F%2Fraw.githubusercontent.com%2FMrBombOn%2FHA-PROJEKT%2Fcursor%2Fha-projekt-presentation-2-master%2F00-project%2F04-presentation-2.md`
- **Presentation 1 (revised, 8 dia):** `https://powermd.atomforge.eu/play?src=https%3A%2F%2Fraw.githubusercontent.com%2FMrBombOn%2FHA-PROJEKT%2Fcursor%2Fha-projekt-presentation-2-master%2F00-project%2F03-presentation-1-revised.md`

---

## 2. Megnyitás számítógépen URL-ből (lépésről lépésre)

1. Nyisd meg a `https://powermd.atomforge.eu` oldalt (vagy kattints közvetlenül a fenti `play?src=...` linkre).
2. A kezdőlapon kattints az **Open from a link** gombra.
3. Illeszd be a fenti publikus GitHub URL-t (vagy `raw.githubusercontent.com` URL-t) → kattints az **Open presentation** gombra.
4. Válts teljes képernyőre (`F11` vagy az alsó lebegő vezérlősáv teljes képernyő ikonja).
5. **Gyorsbillentyűk:** `→` / `Space` következő dia, `←` előző dia, `Esc` kilépés.

---

## 3. Helyi fájl megnyitása — privát repó és offline/Wi-Fi tartalék (AJÁNLOTT!)

Ha a repó privát, vagy a teremben lassú/nincs internet:

1. Töltsd le előre a laptopodra a `00-project/04-presentation-2.md` és a `00-project/03-presentation-1-revised.md` fájlt.
2. Nyisd meg a `https://powermd.atomforge.eu` oldalt → kattints a **Choose file** gombra → válaszd ki a helyi `.md` fájlt.
   - *A PowerMD hivatalos dokumentációja szerint a helyi fájl a böngészőben marad, **nem töltődik fel szerverre**, így privát repónál is működik.*
3. **Teljes offline PDF tartalék (ha a teremben egyáltalán nincs internet):** védés előtt nyisd meg a `https://powermd.atomforge.eu/render` oldalt, illeszd be a `.md` fájlt, rendereld ki, majd böngészőből **Nyomtatás → Mentés PDF-ként** (fekvő / 16:9 elrendezés, háttérgrafika bekapcsolva), és mentsd el a laptopodra.

---

## 4. Telefonos távirányító és rejtett `@note` előadói jegyzetek

A PowerMD beépített telefonos távirányítója (`Remote`) megjeleníti a telefonon az aktuális dia címét, a haladási sávot, a rejtett `<!-- @note -->` előadói jegyzeteket, a következő dia címét, valamint a **Previous / Next** és **Slides** gombokat — miközben a projektoron a hallgatóság **semmit nem lát** a jegyzetekből.

### Párosítás menete (hivatalos PowerMD UI)

1. Nyisd meg a prezentációt a számítógépen.
2. Mozgasd meg az egeret, hogy előbújjon az alsó lebegő vezérlősáv.
3. Kattints a **telefon ikonra** (*Remote*) → kattints a **Start remote** gombra.
4. Olvasd be a megjelenő **QR-kódot** a telefonoddal (vagy használd a **Copy link** gombot).
5. A telefon böngészőjében megjelenik egy véletlen **háromszavas azonosító** (pl. *„calm teal falcon”*).
6. A számítógépen az **Awaiting approval** rész alatt kattints az **Approve** gombra a háromszavas név ellenőrzése után.
7. Kész! A telefonodról lapozhatsz és olvashatod a 6-mezős `<!-- @note -->` jegyzeteket (`FŐ MONDAT`, `MONDD EL`, `FOGALMAK`, `FIGYELJ`, `ÁTVEZETÉS`, `VÁRHATÓ KÉRDÉS`).

> **Hivatalos biztonsági figyelmeztetés:** A PowerMD dokumentáció jelzi, hogy a telefonos távirányító relay üzenetei nincsenek végponttól végpontig titkosítva — ne tegyél érzékeny adatot vagy jelszót a `@note` blokkokba. (A mi jegyzeteink kizárólag publikus szakmai vázlatot tartalmaznak.)

### Telefonos tartalék (ha a QR-párosítás blokkolva van az egyetemi Wi-Fi-n)

Nyisd meg a telefonodon (GitHub mobilon / böngészőben / offline jegyzetként) az 1:1-ben szinkronizált önálló fájlokat:
- **Presentation 2 telefonos jegyzet (16 dia):** [`learning/presentation-2-notes.md`](presentation-2-notes.md)
- **Presentation 1 (revised) telefonos jegyzet (8 dia):** [`learning/presentation-1-notes.md`](presentation-1-notes.md)
- **Villámismétlés (5 perc):** [`learning/quick-revision.md`](quick-revision.md)

---

## 5. Védés előtti 3 perces technikai ellenőrzőlista (`2026-12-02` reggel)

- [ ] A `04-presentation-2.md` lementve lokálisan a laptopra (+ vészhelyzeti PDF).
- [ ] `https://powermd.atomforge.eu` megnyitva, tesztlapozás **01–16. diáig**: a 7 Mermaid diagram (**4., 6., 7., 10., 12., 14., 15. dia**), a 2 KaTeX képlet (**6., 7. dia**) és a tervezett UI drótváz (**14. dia**) tisztán, levágás nélkül látszik.
- [ ] Telefonos **Start remote → QR → Approve** kipróbálva; telefon „Ne zavarjanak” módban, képernyőzár 10+ percre állítva.
- [ ] `learning/presentation-2-notes.md` előkészítve tartalék fülön.
