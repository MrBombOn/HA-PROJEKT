# Presentation 2 — owner jegyzetek validáció (PR #7)

Időzóna-referencia: Europe/Budapest. Branch: `cursor/p2-owner-final-notes-082c`.

## 1. Szövegazonosság
- Forrás: owner véglegesített jegyzetek (`p1-p2-owner-final-notes.md`).
- Összehasonlítás: whitespace-normalizált tartalom a 16 beágyazott `@note` blokkban (`00-project/04-presentation-2.md`) és a `learning/presentation-2-mobile-notes.md` fájlban.
- Eredmény: **16 / 16 dia azonos** (elmondandó, fogalmak, átvezetés; 01 és 16 nélkül ÁTVEZETÉS).
- Tiltott tartalom (kiejtés / vizsgáztatói kérdések / „Mit ne állítsak” stb.) a mobil jegyzetben: **nincs**.
- Nyers JSON: `reports/presentation-2-notes-validation/text-integrity.json`.

## 2. Mobil megjelenítés (böngészős PowerMD remote)
**Fontos:** böngésző-emulált mobil viewport + PowerMD remote párosítás. **Fizikai telefonpárosítás nem történt.**

| Viewport | Spoken 16 | Last reachable | Glossary | Transition | Horiz. overflow | Wrap |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 360×800 | 16 | 16 | 16 | 16 | 0 | 0 fail |
| 390×844 | 16 | 16 | 16 | 16 | 0 | 0 fail |
| 412×915 | 16 | 16 | 16 | 16 | 0 | 0 fail |

- Fókuszdiák (04, 07, 09, 10, 13): függőleges scrollel elérhető bekezdés / fogalom / átvezetés; nincs vízszintes túlcsordulás.
- Dia váltáskor a remote jegyzet frissül; Previous/Next működik (remote + host).
- Kivetített dián a jegyzetszöveg **nem** látszik (`ELMONDANDÓ` / `Sziasztok` nincs a player body-ban; `/render` `notesOnAny: false`).
- Bizonyíték PNG-k: `reports/presentation-2-notes-validation/`.
- Nyers JSON: `mobile-pass-results.json`.

## 3. Időtartam
Lásd: [`presentation-2-notes-duration.md`](presentation-2-notes-duration.md)  
Összesen **2199** beszédszó (ELMONDANDÓ + ÁTVEZETÉS): ~20,0 / 16,9 / 14,7 perc (110 / 130 / 150 wpm). Hivatalos keret nincs feltételezve; szöveg nincs rövidítve.

## 4. Vizuális regresszió
- `00-project/assets/presentation-2/full/slide-*.svg` SHA-256 = `main` @ `05bbe7f` (**16/16**).
- PowerMD `/render` 1920×1080: `Rendered 16 slide(s), 0 issue(s), 0 warning(s)`.
- Letöltött PNG hash = meglévő `reports/presentation-2-preview/slide-NN.png` (**16/16**), méret 1920×1080.
- Preview PNG-k **nem** lettek újraírva (tartalmilag azonosak).
- JSON: `visual-regression.json`.

## 5. Tananyag szinkron
- `learning/presentation-2-mobile-notes.md` — kanonikus.
- `learning/presentation-2-notes.md` — kanonikusra mutat + azonos szöveg.
- `learning/complete-presentation-2-script.md` — elmondandó szinkronban.
- `learning/slide-by-slide-speaking-guide.md` — **alternatív tanulóanyag / rövid vázlat**, nem a jóváhagyott mobil script.

## 6. NOTE-01 … NOTE-25

| ID | Eredmény | Megjegyzés |
| --- | --- | --- |
| NOTE-01 | PASS | 16/16 script beépítve |
| NOTE-02 | PASS | szó szerinti egyezés 16/16 |
| NOTE-03 | PASS | terminológia megőrzve |
| NOTE-04 | PASS | rövidítések megőrzve |
| NOTE-05 | PASS | átvezetések megőrzve (01/16 nélkül) |
| NOTE-06 | PASS | dia↔jegyzet mapping |
| NOTE-07 | PASS | egyes szám első személy |
| NOTE-08 | PASS | bekezdésstruktúra |
| NOTE-09 | PASS | PowerMD parse / 0 issue |
| NOTE-10 | PASS | jegyzet nem a kivetítőn |
| NOTE-11 | PASS | mobil scroll 3 viewporton |
| NOTE-12 | PASS | nincs vízszintes overflow |
| NOTE-13 | PASS | nincs csonkolt szöveg (scrollable) |
| NOTE-14 | PASS | remote dia-szinkron böngészős párosítással |
| NOTE-15 | PASS | consolidated notes szinkron |
| NOTE-16 | PASS | speaking script szinkron |
| NOTE-17 | PASS | nincs kiejtési súgó |
| NOTE-18 | PASS | nincs vizsgáztatói kérdés a mobil notesban |
| NOTE-19 | PASS | nincs jogosulatlan szövegmódosítás |
| NOTE-20 | PASS | SVG / kivetített dia változatlan |
| NOTE-21 | PASS | időtartam kiszámolva |
| NOTE-22 | PASS | git diff átnézve (notes + reports + guide label) |
| NOTE-23 | PASS | deliverables commit + push (PR #7) |
| NOTE-24 | PASS | publikációs állapot: PR open, nem merge |
| NOTE-25 | PASS | korlátok dokumentálva (nincs fizikai telefon) |
