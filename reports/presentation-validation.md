# Prezentáció-validációs jelentés (`reports/presentation-validation.md`)

**Validált prezentációk:**
1. [`00-project/03-presentation-1-revised.md`](../00-project/03-presentation-1-revised.md) — 8 dia (átdolgozott, SSL-tiszta P1)
2. [`00-project/04-presentation-2.md`](../00-project/04-presentation-2.md) — 13 dia (2026-12-02 *Kezdeti technikai javaslat*)

**Mobilos tartalékjegyzetek:**
- [`learning/presentation-1-notes.md`](../learning/presentation-1-notes.md) (8 dia)
- [`learning/presentation-2-notes.md`](../learning/presentation-2-notes.md) (13 dia)

---

## 1. Automatizált PowerMD szintaktikai ellenőrzés

| Ellenőrzési szempont | `03-presentation-1-revised.md` | `04-presentation-2.md` | Eredmény |
| --- | --- | --- | --- |
| Lapos YAML frontmatter (`title` stb.) | `['title']` | `['title', 'table-scale']` | **PASS** |
| Diák száma (`---` elválasztók) | 8 dia | 13 dia | **PASS** |
| `@layout` egyedi betűk száma == `***` panelek száma | Minden többpaneles dián egyezik (2., 3., 4., 6., 7. dia) | Minden többpaneles dián egyezik (2., 3., 5., 6., 8., 9., 10., 12., 13. dia) | **PASS** |
| Kód- és Mermaid-keretek (` ``` `) párossága | Páros minden dián (2 Mermaid diagram) | Páros minden dián (2 Mermaid diagram) | **PASS** |
| PowerMD `_szó_` aláhúzás-ütközés backtick/math nélkül | 0 ütközés | 0 ütközés | **PASS** |
| `<!-- @note -->` blokk minden dián | 8/8 dián jelen van | 13/13 dián jelen van | **PASS** |
| Kötelező jegyzetmezők (`FŐ MONDAT`, `MONDD EL`, `FOGALMAK`, `FIGYELJ`, `ÁTVEZETÉS`) | 8/8 dián teljes | 13/13 dián teljes | **PASS** |
| `VÁRHATÓ KÉRDÉS` a tartalmi diákon | 7/8 dián (2–8. dia; 1. címdia) | 12/13 dián (2–13. dia; 1. címdia) | **PASS** |
| Mobilos tartalékjegyzet szinkronja | 8/8 dia szinkronban (`learning/presentation-1-notes.md`) | 13/13 dia szinkronban (`learning/presentation-2-notes.md`) | **PASS** |

---

## 2. Tartalmi és módszertani összhang-ellenőrzés

- **Kizárólagos SSL (`ADR-003`):** Egyetlen dián sem szerepel Isolation Forest, OCSVM, LOF vagy PCA aktív modellként vagy tartalékként (csak a P1 óta történt kivezetésük említése jelenik meg).
- **Nincs előre kihirdetett győztes:** A P2 2., 7. és 13. diája kifejezetten rögzíti a tudományos semlegességet.
- **Tervezett ≠ mért (`BR-10`):** Egyetlen kitalált CIC-IDS2017 százalékos eredmény sem szerepel egyik prezentációban sem; a >25%-os TCP appendix arány kifejezetten az Engelen et al. (2021) irodalmi tényeként szerepel.
- **Passzív hatókör (`ADR-001`):** A P1-revised 4. és 7. diája, valamint a P2 11–12. diája rögzíti a tűzfal-blokkolás és forgalomgenerálás tilalmát.
- **Időkeret:** P2 = 13 dia → célidő 8:30–9:30 perc a 10 perces kereten belül.

---

## 3. Manuális böngészős renderelési lépés (hallgatói főpróba)

A szintaktikai és szerkezeti ellenőrzés automatizált szkripttel **PASS** eredményt adott. A valós élő **PowerMD webalkalmazásban** (`https://powermd.atom-forge.eu/`) és telefonos QR-szinkronnal történő vizuális főpróba a hallgató gépén/telefonján elvégzendő lépés 2026-12-02 előtt (lásd [`learning/powermd-access-guide.md`](../learning/powermd-access-guide.md)).
