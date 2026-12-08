# PowerMD megnyitási és telefonos remote útmutató

Hivatalos docs: [prmd.atom-forge.eu/docs](https://prmd.atom-forge.eu/docs)  
Render / app: [powermd.atomforge.eu](https://powermd.atomforge.eu/)

## 1. Ajánlott nyilvános `main` linkek

| Anyag | GitHub | PowerMD play link |
| --- | --- | --- |
| **Presentation 2 (16 dia)** | `https://github.com/MrBombOn/HA-PROJEKT/blob/main/00-project/04-presentation-2.md` | `https://powermd.atomforge.eu/play?src=https%3A%2F%2Fraw.githubusercontent.com%2FMrBombOn%2FHA-PROJEKT%2Fmain%2F00-project%2F04-presentation-2.md` |
| **Presentation 1 revised (8 dia)** | `https://github.com/MrBombOn/HA-PROJEKT/blob/main/00-project/03-presentation-1-revised.md` | `https://powermd.atomforge.eu/play?src=https%3A%2F%2Fraw.githubusercontent.com%2FMrBombOn%2FHA-PROJEKT%2Fmain%2F00-project%2F03-presentation-1-revised.md` |
| **Presentation 1 történeti** | `https://github.com/MrBombOn/HA-PROJEKT/blob/main/00-project/03-presentation-1.md` | `https://powermd.atomforge.eu/play?src=https%3A%2F%2Fraw.githubusercontent.com%2FMrBombOn%2FHA-PROJEKT%2Fmain%2F00-project%2F03-presentation-1.md` |

Branch-próba (PR előtt): cseréld a `main` részt a feature branch nevére a raw URL-ben.

## 2. Megnyitás lépései

1. Nyisd meg a [PowerMD](https://powermd.atomforge.eu/) oldalt.
2. Válaszd az **Open from a link** opciót, és illeszd be a raw GitHub URL-t.
3. Privát/offline esetben: **Choose file** → helyi `.md`.
4. Ellenőrizd, hogy 16 (P2) vagy 8 (P1-revised) dia jelenik-e meg.

## 3. Telefonos előadói jegyzet

1. A lejátszó alsó sávjában a **telefon ikon**.
2. **Start remote** → QR / Copy link.
3. Telefonon nyisd meg, majd a laptopon **Approve**.
4. Offline tartalék:
   - P2: [`presentation-2-notes.md`](presentation-2-notes.md)
   - P1-revised: [`presentation-1-notes.md`](presentation-1-notes.md)
   - Teljes szöveg: [`complete-presentation-2-script.md`](complete-presentation-2-script.md)

## 4. Offline PDF tartalék

1. Nyisd meg a `/render` oldalt.
2. Illeszd be a `.md` tartalmat, rendereld.
3. Böngésző: Nyomtatás → Mentés PDF-ként (fekvő, 16:9, háttérgrafika be).

## 5. Előadás előtti 3 perces checklist

- [ ] P2 raw link megnyílik
- [ ] 16 dia látszik
- [ ] Telefonos remote Approve sikeres, vagy notes.md megvan
- [ ] PDF tartalék mentve
- [ ] Nem állítasz kész CIC-eredményt / blokkolást / győztest

## 6. Relatív SVG eszközök (Presentation 2)

A vizuális P2 diagramjai a `00-project/assets/presentation-2/` mappában vannak.
- **Choose file / helyi megnyitás:** a `04-presentation-2.md` mellett az `assets/` mappának is elérhetőnek kell lennie (relatív útvonal: `assets/presentation-2/...`).
- **Open from a link (raw GitHub):** a relatív képek a raw Markdown mellett a publikus ágon elérhető SVG-kre hivatkoznak; ha egy nézetben a relatív kép nem töltődik, használd a helyi Choose file módot vagy a validált PNG előnézeteket (`reports/presentation-2-preview/` / store media).
- A `@note` blokkok a kivetítőn nem jelennek meg; telefonos remote-nál igen.

