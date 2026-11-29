# Hallgatói felkészítő csomag — 2026-ST-02 (Horváth Ádám)

Ez a könyvtár Ádám teljes magyar nyelvű felkészítő anyaga a **2026-12-02 szerda reggeli 2. prezentációhoz** (*Kezdeti technikai javaslat*) és az átdolgozott 1. prezentációhoz. Minden állítás és matematikai szimbólum 100%-ban összhangban van a frissített specifikációval (`00-project/02-specification.md`), az `ADR-001`–`ADR-005` döntésekkel és a `docs/references.md` 22 ellenőrzött hivatkozásával.

---

## Navigáció a tananyaghoz

| Fájl | Tartalom | Mikor használd? |
| --- | --- | --- |
| [`study-plan.md`](study-plan.md) | **Kétnapos felkészülési ütemterv** (hétfő–kedd) + 15 perces szerda reggeli bemelegítés | **Kezdd itt!** |
| [`01-ssl-alapok-es-modellek.md`](01-ssl-alapok-es-modellek.md) | SSL alapok és 10-10 megértési pont a Masked DAE-hoz és a NeuTraL AD-hoz (kezdő → szakmai → matek) | 1. nap |
| [`mathematical-foundations.md`](mathematical-foundations.md) | Kanonikus szimbólumtábla ($\gamma$ vs $\tau$) + **6 Pythonban ellenőrzött numerikus példa** (incl. AP vs trapezoid PR-AUC) | 1. nap |
| [`02-adat-es-ertekelesi-protokoll.md`](02-adat-es-ertekelesi-protokoll.md) | CIC-IDS2017 (jóváhagyott) + Engelen (ajánlott), szivárgásvédelem, $\gamma$ küszöb, val vs test FPR, LOAFO | 1. nap |
| [`03-technologiai-stack-es-architektura.md`](03-technologiai-stack-es-architektura.md) | PyTorch, Parquet, `scikit-learn` korlátozott szerepe, Streamlit 4 nézete, javasolt GitHub Projects | 1. nap |
| [`04-fogalomtar.md`](04-fogalomtar.md) | 35+ kulcsfogalom L1–L3 szintekkel (incl. MCM, NPT-AD, GraphIDS, AP vs PR-AUC) | Bármikor |
| [`common-mistakes.md`](common-mistakes.md) | 15 gyakori védési és módszertani hiba + mit mondj helyette | 1. nap |
| [`05-kerdesbank-es-vedesi-trening.md`](05-kerdesbank-es-vedesi-trening.md) | **45 védési kérdés és mintaválasz** + 10 perces főpróba-időzítés | 2. nap |
| [`slide-by-slide-speaking-guide.md`](slide-by-slide-speaking-guide.md) | Diáról diára 5-szempontos beszédterv (Mit mondj / Mit érts / Mit ne állíts / Kérdés / Válasz) | 2. nap |
| [`powermd-access-guide.md`](powermd-access-guide.md) | Hivatalos PowerMD megnyitási, telefonos távirányító (`Start remote → QR → Approve`) és offline tartalék útmutató | 2. nap + védés |
| [`presentation-2-notes.md`](presentation-2-notes.md) | Önálló mobilos előadói jegyzet a Presentation 2-höz (13 dia, 1:1 szinkronban a `@note`-okkal) | Védés közben (tartalék) |
| [`presentation-1-notes.md`](presentation-1-notes.md) | Önálló mobilos előadói jegyzet a P1-revised-hez (8 dia) | Tartalék |
| [`quick-revision.md`](quick-revision.md) | 5 perces villámismétlő közvetlenül indulás előttre | **2026-12-02 reggel** |

---

## Fő szabályok a védésre

- **Ne olvass fel a diáról:** A kivetítő vázlatot mutat; a telefonos `@note` (vagy a `presentation-2-notes.md`) a súgód.
- **3 külön kategória:** Szakirodalom ≠ szintetikus POC (`poc/ssl_smoke.py`, 13/13 zöld teszt) ≠ tervezett 2. féléves CIC-IDS2017 mérés.
- **Pontos jelölés és státuszok:** $\gamma$ a küszöb, $\tau$ a NeuTraL AD hőmérséklete; CIC-IDS2017 jóváhagyott, Engelen-kiadás ajánlott; GitHub Projects javasolt, de élő tábla még nincs.
