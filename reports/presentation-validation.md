# Prezentáció-validációs jelentés (`reports/presentation-validation.md`)

**Validált prezentációk:**
1. [`00-project/03-presentation-1-revised.md`](../00-project/03-presentation-1-revised.md) — **8 dia** (átdolgozott, SSL-tiszta P1, PRMD dokumentációs link megőrizve)
2. [`00-project/04-presentation-2.md`](../00-project/04-presentation-2.md) — **pontosan 16 dia** (`2026-12-02` *Kezdeti technikai javaslat*, nincs mellékletdia, kötelező 01–16 struktúra)
3. [`00-project/03-presentation-1.md`](../00-project/03-presentation-1.md) — eredeti `2026-10-21`-es P1 (csak olvasható audit, byte-azonos a `main` ággal)

**Szinkronizált mobilos jegyzetek és oktatói tananyag:**
- [`learning/presentation-1-notes.md`](../learning/presentation-1-notes.md) (**8 dia**, 1:1 szinkronban a `@note`-okkal)
- [`learning/presentation-2-notes.md`](../learning/presentation-2-notes.md) (**16 dia**, 1:1 szinkronban a `@note`-okkal)
- [`learning/presentation-2-training.md`](../learning/presentation-2-training.md) (**16 fejezet**, mindegyikben A–J oktatói felépítés)

**Validáció dátuma:** 2026-11-29  
**Hivatalos PowerMD dokumentáció és alkalmazás:** `https://prmd.atom-forge.eu/docs` és `https://powermd.atomforge.eu/` + `https://powermd.atomforge.eu/render`

---

## 1. Élő több-felbontásos böngészős PowerMD render-validáció (headless Google Chrome)

Mindkét átdolgozott prezentációt valós, élő headless Google Chrome (`/usr/local/bin/google-chrome`) példányban futtattuk le **két független felületen**:
1. **Hivatalos PowerMD `/render` diagnosztikai motor** (`https://powermd.atomforge.eu/render`, `1920×1080` vászon, minden reveal lépés megnyitva).
2. **Élő PowerMD lejátszó (`https://powermd.atomforge.eu/`)** négy felbontáson (`1920×1080`, `1366×768`, `1280×720`, `1024×600`), diáról diára végigléptetve az összes diát (8 + 16 dia), mérve: dokumentum X/Y túlcsordulást, levágott DOM elemeket (`clipped`), belső panel túlcsordulást, nyers `$...$` inline matek szivárgást és `<!-- @note -->` kiszivárgást.
3. **Vizuális képernyőkép-ellenőrzés (`1366×768` PNG):** ténylegesen megtekintettük a kritikus P2 diák (01., 06., 07., 10., 14., 16. dia) kirenderelt képét — tiszta margók, éles KaTeX egyenletek, olvasható Mermaid diagramok és drótváz, nulla levágás vagy átfedés.

| Prezentáció | `/render` összegzés (`1920×1080`) | Diagnostics (`issues`) | KaTeX / hiba | Mermaid SVG / hiba | Élő lejátszó (`1920×1080`, `1366×768`, `1280×720`, `1024×600`) |
| --- | --- | --- | --- | --- | --- |
| `00-project/03-presentation-1-revised.md` (**8 dia**) | `Rendered 8 slide(s), 0 issue(s), 0 warning(s).` | **`No issues found.`** | `0` / `0` | `2` / `0` | **8/8 dia PASS** mind a 4 felbontáson (`0` clipped, `0` raw `$`, `0` `@note` leak) |
| `00-project/04-presentation-2.md` (**16 dia**) | `Rendered 16 slide(s), 0 issue(s), 0 warning(s).` | **`No issues found.`** | `2` / `0` | `7` / `0` | **16/16 dia PASS** mind a 4 felbontáson (`0` clipped, `0` raw `$`, `0` `@note` leak; 01., 06., 07., 10., 14., 16. dia PNG-n is vizuálisan igazolva) |
| `00-project/03-presentation-1.md` (eredeti, érintetlen) | `ready` (csak olvasható audit) | `5` levágás + `3` zsúfoltság | `0` / `0` | `1` / `0` | **Szándékosan módosítatlan történeti rekord** (`git diff main` üres) |

### Újratervezés közben felfedezett és javított valódi render-hibák
1. **PowerMD inline `$...$` korlát:** A hivatalos PowerMD dokumentáció szerint a motor **csak** a külön sorban álló `$$...$$` KaTeX blokkokat rendereli — az egysoros `$...$` nyers dollárjelként jelenik meg a dián! Minden ilyen előfordulást eltávolítottunk: csak 2 lényegi `$$...$$` display képlet maradt (P2 06. és 07. dia), a rövid jelölések pedig tiszta Unicode-dal (`γ`, `τ`, `α`, `⊙`, `≥`, `≠`) jelennek meg.
2. **Túlcsordulás-csökkentési iterációk (tartalomcsökkentés → elrendezés → skálázás):**
   - Az első P2 16-diás render 7 panel-levágást és zsúfoltságot jelzett (04., 06., 07., 10., 14., 15., 16. dia).
   - Rövidítettük a szövegeket és Mermaid csomópontcímkéket, áttértünk arányosabb rácsokra (`AA/BB/BB/CD/CD/CD collapse`, `AA/BB/BB/CC/CC/CC collapse`), a 10. dia folyamatábráját 5-lépéses vízszintes láncra alakítottuk (`Flow x → Pontszám S → val_normal → Küszöb γ → Riasztás`), a 07. dia DCL képletét `\nolimits` + `@scale 84%`-kal és a 14. dia wireframe-et `@scale 85%`-kal igazítottuk — eredmény: **`0 issue(s), 0 warning(s)`** mindkét átdolgozott prezentáción!

---

## 2. Automatizált PowerMD szintaktikai és `@note`-szinkron ellenőrzés

| Ellenőrzési szempont | `03-presentation-1-revised.md` | `04-presentation-2.md` | Eredmény |
| --- | --- | --- | --- |
| YAML frontmatter (`title`, skálázási kulcsok) | Érvényes hivatalos kulcsok | Érvényes hivatalos kulcsok | **PASS** |
| Diák száma | **8 dia** | **16 dia** (nincs mellékletdia) | **PASS** |
| `@layout` egyedi betűk == `***` panelek száma | Minden többpaneles dián egyezik | Minden többpaneles dián egyezik | **PASS** |
| Nyers `$...$` inline matek a látható diákon | `0` db | `0` db | **PASS** |
| `<!-- @note -->` blokk minden dián | **8/8** dián jelen van | **16/16** dián jelen van | **PASS** |
| Mind a 6 kötelező jegyzetmező (`FŐ MONDAT`, `MONDD EL`, `FOGALMAK`, `FIGYELJ`, `ÁTVEZETÉS`, `VÁRHATÓ KÉRDÉS`) | **8/8** dián teljes (`6/6` mező) | **16/16** dián teljes (`6/6` mező) | **PASS** |
| 1:1 szinkron a mobilos tartalékjegyzetekkel | **8/8** (`learning/presentation-1-notes.md`) | **16/16** (`learning/presentation-2-notes.md`) | **PASS** |
| PRMD dokumentációs link megőrizve | 01. dia (`prmd.atom-forge.eu/docs`) | 16. dia (`prmd.atom-forge.eu/docs`) | **PASS** |

---

## 3. Fennmaradó manuális tulajdonosi ellenőrzés (`AC-29`)

Bár mindkét prezentáció élő headless Chrome-ban **4 felbontáson hibamentesen (`0 issue(s), 0 warning(s)`)** kirenderelődött, a tényleges előadói eszközpár (Ádám saját laptopja + telefonja + egyetemi Wi-Fi/projektor, `Start remote → QR → Approve` párosítás és vészhelyzeti PDF mentés) csak a hallgató által végezhető el a `2026-12-02`-i védés előtt (`learning/powermd-access-guide.md`).
