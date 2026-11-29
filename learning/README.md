# Hallgatói felkészítő csomag — 2026-ST-02 (Horváth Ádám)

Ez a könyvtár Ádám teljes magyar nyelvű felkészítő anyaga a **2026-12-02-i 2. prezentációhoz** (*Kezdeti technikai javaslat*) és az átdolgozott 1. prezentációhoz. Minden állítás 100%-ban összhangban van a frissített specifikációval (`00-project/02-specification.md`), az `ADR-001`–`ADR-005` döntésekkel és a `docs/references.md` ellenőrzött irodalomjegyzékével.

---

## Navigáció a tananyaghoz

| Fájl | Tartalom | Mikor használd? |
| --- | --- | --- |
| [`study-plan.md`](study-plan.md) | 3 blokkos felkészülési ütemterv és 15 perces reggeli bemelegítés | **Kezdd itt!** |
| [`01-ssl-alapok-es-modellek.md`](01-ssl-alapok-es-modellek.md) | Önfelügyelt tanulás elmélete, Masked DAE és NeuTraL AD (DCL) közérthetően | 1. blokk |
| [`mathematical-foundations.md`](mathematical-foundations.md) | Matematikai képletek **4 kézzel követhető numerikus példával** | 1. blokk |
| [`02-adat-es-ertekelesi-protokoll.md`](02-adat-es-ertekelesi-protokoll.md) | CIC-IDS2017 hibák (Engelen et al.), szivárgásvédelem, `val_normal` küszöb, LOAFO | 1. blokk |
| [`03-technologiai-stack-es-architektura.md`](03-technologiai-stack-es-architektura.md) | PyTorch, Parquet, `scikit-learn` korlátozott szerepe, Streamlit 4 nézete, GitHub Projects | 2. blokk |
| [`04-fogalomtar.md`](04-fogalomtar.md) | 25+ kulcsfogalom magyarul és angolul | Bármikor |
| [`common-mistakes.md`](common-mistakes.md) | 15 gyakori védési és módszertani hiba + mit mondj helyette | 2. blokk |
| [`05-kerdesbank-es-vedesi-trening.md`](05-kerdesbank-es-vedesi-trening.md) | **45 védési kérdés és mintaválasz** + 10 perces főpróba-időzítés | 2–3. blokk |
| [`slide-by-slide-speaking-guide.md`](slide-by-slide-speaking-guide.md) | Diáról diára beszédterv (P2: 13 dia, P1-revised: 8 dia) | 3. blokk |
| [`powermd-access-guide.md`](powermd-access-guide.md) | PowerMD megnyitási, telefonos `@note` és offline tartalék útmutató | 3. blokk + védés |
| [`presentation-2-notes.md`](presentation-2-notes.md) | Önálló mobilos előadói jegyzet a Presentation 2-höz (13 dia) | Védés közben (tartalék) |
| [`presentation-1-notes.md`](presentation-1-notes.md) | Önálló mobilos előadói jegyzet a P1-revised-hez (8 dia) | Tartalék |
| [`quick-revision.md`](quick-revision.md) | 5–10 perces gyorsismétlő puskázó közvetlenül indulás előttre | **2026-12-02 reggel** |

---

## Fő szabályok a védésre

- **Ne olvass fel a diáról:** A kivetítő vázlatot mutat; a telefonos `@note` (vagy a `presentation-2-notes.md`) a súgód.
- **Tervezett ≠ mért:** Még nincsenek mért CIC-IDS2017 eredményeink (a `poc/` szintetikus szerződés-füstteszt).
- **Kizárólagos SSL, nincs előre győztes:** Masked DAE és NeuTraL AD azonos PyTorch protokollon; Isolation Forest / OCSVM / LOF / PCA kizárva.
