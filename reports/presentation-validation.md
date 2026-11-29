# Prezentáció-validációs jelentés (`reports/presentation-validation.md`)

**Validált prezentációk:**
1. [`00-project/03-presentation-1-revised.md`](../00-project/03-presentation-1-revised.md) — 8 dia (átdolgozott, SSL-tiszta P1)
2. [`00-project/04-presentation-2.md`](../00-project/04-presentation-2.md) — 13 dia (`2026-12-02` *Kezdeti technikai javaslat*)
3. [`00-project/03-presentation-1.md`](../00-project/03-presentation-1.md) — eredeti `2026-10-21`-es P1 (csak olvasható audit, byte-azonos a `main` ággal)

**Mobilos tartalékjegyzetek:**
- [`learning/presentation-1-notes.md`](../learning/presentation-1-notes.md) (8 dia)
- [`learning/presentation-2-notes.md`](../learning/presentation-2-notes.md) (13 dia)

**Validáció dátuma:** 2026-11-29  
**Hivatalos PowerMD dokumentáció ellenőrizve:** `https://prmd.atom-forge.eu/docs` és élő alkalmazás `https://powermd.atom-forge.eu/` (HTTP 302 → `https://powermd.atomforge.eu/render`)

---

## 1. Élő böngészős PowerMD render-validáció (headless Google Chrome)

Mindhárom prezentációt ténylegesen feltöltöttük és kirendereltük a hivatalos **PowerMD** webalkalmazásban (`https://powermd.atomforge.eu/render`) headless Google Chrome (`/usr/local/bin/google-chrome`, `1440×900` viewport, valós DOM + KaTeX + Mermaid + PowerMD *Diagnostics* panel kiolvasásával).

| Prezentáció | Render státusz | PowerMD *Diagnostics* (`issues`) | KaTeX hiba | Mermaid SVG-k / hibák | Megjegyzés |
| --- | --- | --- | ---: | --- | --- |
| `00-project/03-presentation-1-revised.md` (8 dia) | `ready` | **`No issues found.`** | `0` | `2` / `0` hiba | Minden dia túlcsordulás-, levágás- és zsúfoltság-mentes |
| `00-project/04-presentation-2.md` (13 dia) | `ready` | **`No issues found.`** | `0` | `2` / `0` hiba | Minden dia túlcsordulás-, levágás- és zsúfoltság-mentes (`collapse` rácsokkal és kanonikus LaTeX képletekkel) |
| `00-project/03-presentation-1.md` (eredeti, érintetlen) | `ready` | `5` levágás/elrendezési hiba + `3` zsúfoltsági figyelmeztetés | `0` | `1` / `0` hiba | **Szándékosan módosítatlan történeti rekord** (`git diff main` üres) |

---

## 2. Automatizált PowerMD szintaktikai és `@note`-szinkron ellenőrzés

| Ellenőrzési szempont | `03-presentation-1-revised.md` | `04-presentation-2.md` | Eredmény |
| --- | --- | --- | --- |
| YAML frontmatter (`title`, `table-scale` stb.) | `['title']` | `['title', 'table-scale']` | **PASS** |
| Diák száma (`---` elválasztók) | 8 dia | 13 dia | **PASS** |
| `@layout` egyedi betűk száma == `***` panelek száma | Minden többpaneles dián egyezik | Minden többpaneles dián egyezik | **PASS** |
| Kód- és Mermaid-keretek (` ``` `) párossága | Páros minden dián (2 Mermaid diagram) | Páros minden dián (2 Mermaid diagram) | **PASS** |
| PowerMD `_szó_` aláhúzás-ütközés backtick/math nélkül | `0` ütközés | `0` ütközés | **PASS** |
| `<!-- @note -->` blokk minden dián | 8/8 dián jelen van | 13/13 dián jelen van | **PASS** |
| Kötelező jegyzetmezők (`FŐ MONDAT`, `MONDD EL`, `FOGALMAK`, `FIGYELJ`, `ÁTVEZETÉS`) | 8/8 dián teljes | 13/13 dián teljes | **PASS** |
| `VÁRHATÓ KÉRDÉS` a tartalmi diákon | 7/8 dián (2–8. dia; 1. címdia) | 12/13 dián (2–13. dia; 1. címdia) | **PASS** |
| 1:1 szinkron a mobilos tartalékjegyzetekkel | 8/8 dia szinkronban (`learning/presentation-1-notes.md`) | 13/13 dián szinkronban (`learning/presentation-2-notes.md`) | **PASS** |

---

## 3. Tartalmi, matematikai és módszertani összhang-ellenőrzés

- **Kizárólagos SSL (`ADR-003`):** Egyetlen dián sem szerepel Isolation Forest, OCSVM, LOF vagy PCA aktív modellként vagy tartalékként (csak a P1 óta történt kivezetésük említése jelenik meg).
- **Nincs előre kihirdetett győztes:** A P2 2., 7. és 13. diája kifejezetten rögzíti a tudományos semlegességet.
- **Kanonikus matematikai jelölések (FIX-02):**
  - Masked DAE: $\tilde{x} = (1-m)\odot x + \epsilon$, determinisztikus tiszta inferencia $S_{\text{DAE}}(x)$, per-feature reziduum $r_j(x)$.
  - NeuTraL AD: $x_k = T_k(x)$, $h(x_a, x_b) = \exp(\mathrm{sim}(f_\phi(x_a), f_\phi(x_b))/\tau)$ ($\tau > 0$ hőmérséklet), determinisztikus kontrasztív veszteség (`DCL`).
  - Döntési küszöb: mindenhol **$\gamma = Q_{1-\alpha}(S(\mathcal{D}_{\text{val\_normal}}))$** (sehol nincs összekeverve a $\tau$ hőmérséklettel).
- **Tudományos értékelési pontosság (FIX-03):**
  - Megkülönböztetve a célérték validációs FPR ($\alpha$) és a tényleges teszt FPR, az Average Precision (AP, elsődleges) és a trapéz PR-AUC, valamint a $\text{TPR}(\gamma)$ és a ROC-alapú TPR@FPR.
  - CIC-IDS2017 jóváhagyott; az Engelen et al. (2021/2022) javított kiadás **javasoltként** (nem külön jóváhagyottként) szerepel.
  - A P2 hivatkozásai lektorált, verifikált forrásokra támaszkodnak (Qiu et al. 2021; Yin et al. 2024; Engelen et al. 2021; Liu et al. 2022; Sharafaldin et al. 2018; Davis & Goadrich 2006).
- **Időkeret:** P2 = 13 dia → célidő 8:30–9:30 perc a 10 perces kereten belül.

---

## 4. Hivatalos PowerMD UI eljárás és fennmaradó manuális tulajdonosi ellenőrzés

- **Ellenőrzött hivatalos UI eljárás (`learning/powermd-access-guide.md`):**
  - Megnyitás: `Open from a link` (publikus GitHub `raw` URL) vagy `Choose file` (helyi `.md` fájl — privát repó és offline biztosíték).
  - Telefonos `@note` mód: lebegő alsó sáv → telefon ikon → `Start remote` → QR-kód / `Copy link` → a telefonon megjelenő 3 szavas név jóváhagyása (`Approve`, *Awaiting approval*); a dokumentáció jelzi, hogy a PowerMD relay titkosítatlan, ezért érzékeny adat nem tehető a jegyzetekbe.
- **Mi maradt manuális tulajdonosi feladatra (`AC-29`):**
  - Bár mindkét aktív prezentáció **élő headless Chrome-ban hibamentesen (`No issues found.`) kirenderelődött**, a **valós előadói eszközpár** (Ádám saját laptopja + saját telefonja + tényleges egyetemi Wi-Fi/kivetítő, `Start remote` párosítás és `Approve` teszt, valamint PR #1 merge utáni `main` link próba) kizárólag a hallgató által végezhető el a `2026-12-02`-i védés előtt.
