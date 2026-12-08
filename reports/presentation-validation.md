# Prezentáció-validáció — egyszerűsített P2 + átdolgozott P1

**Dátum:** 2026-12-08 (Europe/Budapest)  
**Eszköz:** headless Chromium + hivatalos PowerMD `https://powermd.atomforge.eu/render`  
**Felbontások:** `1920×1080`, `1366×768`, `1280×720`

## Eredmények

| Deck | Diák | `/render` státusz | Viewportok | Vizuális PNG |
| --- | --- | --- | --- | --- |
| `00-project/04-presentation-2.md` | **16** | `Rendered 16 slide(s), 0 issue(s), 0 warning(s). No issues found.` | mindhárom: `0 issue / 0 warning`, nincs dokumentum-szélesség overflow | 16 PNG letöltve; ellenőrzött minták: 01, 06, 07, 10, 14, 16 |
| `00-project/03-presentation-1-revised.md` | **8** | `Rendered 8 slide(s), 0 issue(s), 0 warning(s). No issues found.` | mindhárom: `0 issue / 0 warning` | 8 PNG; ellenőrzött minták: 01, 06, 07, 08 |
| `00-project/03-presentation-1.md` | történeti | **nem módosítva** | — | — |

## Javított render-hibák ebben a körben

1. P2 12. és 14. dia: `AA/BB` layout 3 panelhez nem illett → `AB/CC`.
2. P2 06. és 10. dia: zsúfolt Mermaid → rövidebb címkék + `@scale 80%`.
3. P1 08. dia: zsúfolt idővonal Mermaid → rövidebb címkék + `@scale 80%`.

## Megjegyzés a vizuális PASS-ról

A vizuális PASS csak a fenti élő `/render` mérések és a letöltött slide PNG-ek ellenőrzése után került kiadásra. Markdown-only ellenőrzés önmagában **nem** számít PASS-nak.
