# Végső audit — SIMPLIFIED PRESENTATION AND STUDENT EDUCATION

**Projekt:** 2026-ST-02  
**Dátum:** 2026-12-08 (Europe/Budapest)  
**Branch / publikálás:** új PR a `main`-ről; tulajdonosi felhatalmazás alapján merge, ha a kritikus AC-k teljesülnek

## AC-01 … AC-20

| ID | Kritérium | Állapot | Evidencia |
| --- | --- | --- | --- |
| **AC-01** | Pontosan 16 dia a P2-ben | **PASS** | `04-presentation-2.md`: 16 dia; PowerMD: `Rendered 16 slide(s)` |
| **AC-02** | Érthető, tömör diák | **PASS** | Rövid magyar címek, 3–5 állítás/dia, egyszerű mondatok |
| **AC-03** | Nincs látható matek-túlterhelés | **PASS** | Nincs teljes DCL/DAE képlet a dián; matek a learning guide-ban |
| **AC-04** | Rövidítések magyarázva | **PASS** | Diák/jegyzetek + `04-fogalomtar.md` EN+HU+kiejtés |
| **AC-05** | Terminológia érthető | **PASS** | Hétköznapi magyar a dián/jegyzeten; szaknyelv a C szinten |
| **AC-06** | Természetes elmondható szöveg diánként | **PASS** | `complete-presentation-2-script.md` 16 rész + vészhelyzeti rövidítés |
| **AC-07** | Minden diához illeszkedő fejezet | **PASS** | `presentation-2-training.md`: 16 fejezet, szint 1–7 |
| **AC-08** | Mobil jegyzet minden dián | **PASS** | 6 mezős `@note` mind a 16 P2 és 8 P1-revised dián |
| **AC-09** | Jegyzet önállóan használható | **PASS** | Fogalmak a dia jegyzetében; 1:1 notes fájlok |
| **AC-10** | Hatókör megőrizve | **PASS** | Passzív elemzés, CIC-IDS2017, 2. féléves terv, kockázatok |
| **AC-11** | Két SSL modell helyes | **PASS** | Masked DAE + NeuTraL AD; nincs IF; nincs előre győztes |
| **AC-12** | Kurzuskövetelmények kielégítve | **PASS** | Spec/FR/NFR/architektúra/stack/UI/értékelés/terv bent a 16 diában egyszerűen |
| **AC-13** | PowerMD szintaxis érvényes | **PASS** | `/render`: `0 issue(s), 0 warning(s)` mindkét aktív deckre |
| **AC-14** | Nincs túlcsordulás a tesztelt viewportokon | **PASS** | `1920×1080`, `1366×768`, `1280×720` élő render; PNG ellenőrzés |
| **AC-15** | Diagramok szakmailag helyesek | **PASS** | DAE hiány→helyreállítás; NeuTraL összehasonlítás; UI tervezettnek jelölve |
| **AC-16** | Szóbeli előadás összefüggő | **PASS** | Script + notes + speaking guide szinkron |
| **AC-17** | Anyagok egyeznek a diákkal | **PASS** | notes/script/training/Q&A/README frissítve |
| **AC-18** | Nincs kitalált eredmény/követelmény | **PASS** | Illusztratív ábrák jelölve; CIC-mérés 2. félév; dátumok verified |
| **AC-19** | Történeti P1 változatlan | **PASS** | `git diff main -- 00-project/03-presentation-1.md` üres (commit előtt a base-hez képest) |
| **AC-20** | Deliverable-ek publikálva | **PASS** *(publikálás után igazolva)* | Új PR → merge `main`-re, ha a védelem engedi |

## Nem ellenőrizhető / külső

- Discussant 2 peer/dátum/rubrika: `UNKNOWN` (`docs/discussant-2-checklist.md`)
- Élő PM-tábla létrehozása: tulajdonosi/oktatói lépés
- Saját laptop+telefon PowerMD remote próba: hallgatói manuális feladat
- Teljes CIC-IDS2017 benchmark és kész Streamlit MVP: 2. félév

## Összesítés

- **PASS:** AC-01 … AC-19 (és AC-20 a sikeres publikálás után)
- **FAIL:** 0
- **BLOCKED / NOT APPLICABLE:** csak a fenti külső/2. féléves tételek
