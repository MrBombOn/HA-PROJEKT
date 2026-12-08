---
id: "2026-ST-02"
project_id: "2026-ST-02"
title: "Hálózati anomáliák felismerése önfelügyelt gépi tanulással"
student: "Horváth Ádám (DJLZI4)"
supervisor: "Tamás STORCZ (projektbrief szerint)"
status: "approved"
primary_dataset: "CIC-IDS2017 (approved; Engelen et al. improved edition recommended)"
paradigm: "Exclusive Self-Supervised Learning (SSL)"
tracking: "GitHub Projects (proposed; no live board yet; Trello replacement unconfirmed)"
---

# Projektvázlat — 2026-ST-02

## 1. Kiindulás és jóváhagyott állapot

- **Projektazonosító:** `2026-ST-02`
- **Elfogadott jelentkezés:** [`00-project/00-application.md`](00-application.md) *(javasolt elrendezés: a történeti 2. körös beadás [`00-project/application/round-2/2026-ST-02.md`](application/round-2/2026-ST-02.md) érintetlenül megőrizve)*.
- **Téma állapota:** Jóváhagyva (`ADR-001`).
- **Elsődleges adathalmaz:** **CIC-IDS2017** — témavezető által jóváhagyva (`ADR-002`); a javított Engelen et al. (2021/2022) kiadás szakmailag ajánlott.
- **1. prezentáció (P1):** Leadva `2026-10-21`-én (történeti verzió megőrizve: [`00-project/03-presentation-1.md`](03-presentation-1.md); az SSL újratervezéssel összehangolt funkcionális változat: [`00-project/03-presentation-1-revised.md`](03-presentation-1-revised.md)).
- **2. prezentáció (P2):** *Kezdeti technikai javaslat* elkészítve és egyszerűsítve ([`00-project/04-presentation-2.md`](04-presentation-2.md); korábbi előkészítési dátum: `2026-12-02`).
- **Feladatkövetés:** **GitHub Projects** + GitHub Issues javasolt feladatszerkezettel ([`00-project/05-project-2-roadmap.md`](05-project-2-roadmap.md)). *(Őszinteségi megjegyzés: élő tábla még nincs létrehozva; a korábbi kurzusanyagban szereplő Trello kiváltása oktatói megerősítésig javasolt irányként szerepel.)*

## 2. Cél és hatókör

A projekt célja egy **passzív, önfelügyelt gépi tanulásra (SSL) épülő** hálózati flow-anomáliadetektáló prototípus tervezése (1. félév) és reprodukálható megvalósítása (2. félév).

### Hatókörön belül
- Publikus benchmark hálózati flow-adat (**CIC-IDS2017**, különös figyelemmel az Engelen et al. 2021 / Liu et al. 2022 által azonosított flow- és címkehibák kezelésére).
- Szigorúan szivárgásmentes, **kizárólag normál (`BENIGN`) forgalmon történő** előfeldolgozás és önfelügyelt tanítás.
- **Két eltérő SSL-megközelítés** összehasonlítása azonos PyTorch protokollon (**nincs előre kihirdetett győztes**, `ADR-003`):
  1. **Masked Denoising Autoencoder (Masked DAE)** — prediktív / maszkolt rekonstrukciós SSL (feature-szintű reziduummal az elemzői értelmezhetőséghez, `FR-19`).
  2. **NeuTraL AD** (Qiu et al., ICML 2021) — tanulható neurális transzformációs kontrasztív SSL Determinisztikus Kontrasztív Veszteséggel (DCL, hőmérséklet $\tau$).
- Validációs (`val_normal`) FPR-célon ($\alpha$) alapuló döntési küszöb ($\gamma$, `ADR-004`), kiegyensúlyozatlan metrikák (**Average Precision [AP]**, külön riportált trapezoid PR-AUC, AUROC, validációs küszöbnél mért TPR és teszt FPR vs ROC-alapú TPR@FPR) és **LOAFO** általánosítási teszt (`FR-15`).
- Egyfelhasználós **Streamlit MVP** elemzői felület a 2. félévben (`ADR-005`).

### Hatókörön kívül (`ADR-001`)
- Támadások végrehajtása, exploitok, forgalomgenerálás.
- Automatikus hálózati ellenintézkedés (tűzfalszabály-írás, IP-blokkolás, portletiltás).
- Éles vállalati SOC-integráció és belső/céges hálózati dumpok használata.
- Klasszikus felügyelet nélküli detektorok (Isolation Forest, One-Class SVM, LOF, PCA, k-means) aktív modellként (`BR-03`).

## 3. Féléves mérföldkövek

| Fázis | Tartalom | Státusz / Céldátum |
| --- | --- | --- |
| **Jelentkezés** | Elfogadott jelentkezés (`00-project/00-application.md`; történeti round-2: `00-project/application/round-2/2026-ST-02.md`) | Elfogadva |
| **Funkcionális specifikáció** | `00-project/02-specification.md` (SSL-re és pontosított metrikákra véglegesítve) | Kész (1. félév) |
| **Presentation 1** | Funkcionális specifikáció bemutató (`03-presentation-1.md` megőrizve; `03-presentation-1-revised.md` SSL-verzió) | Leadva: 2026-10-21; átdolgozás kész |
| **Presentation 2** | Kezdeti technikai javaslat (`00-project/04-presentation-2.md`) + `learning/` csomag | Elkészült és egyszerűsítve (korábbi előkészítés: 2026-12-02) |
| **Discussant 2** | Technikai prezentáció opponencia (15 pont, min. 6) — [`docs/discussant-2-checklist.md`](../docs/discussant-2-checklist.md) | Manuális (kiosztás/dátum: UNKNOWN) |
| **Projekt 2 (2. félév)** | Adatpipeline, Masked DAE + NeuTraL AD kísérletek CIC-IDS2017-en, LOAFO, Streamlit MVP (`00-project/05-project-2-roadmap.md`) | Tervezve (2. félév) |

## 4. Kapcsolódó dokumentumok

- Elfogadott jelentkezés: [`00-project/00-application.md`](00-application.md) · történeti: [`00-project/application/round-2/2026-ST-02.md`](application/round-2/2026-ST-02.md)
- Specifikáció: [`00-project/02-specification.md`](02-specification.md)
- Szakirodalom és 9-szempontú SSL összehasonlítás: [`docs/research-review.md`](../docs/research-review.md) · [`docs/references.md`](../docs/references.md)
- Döntési napló és ADR-ek: [`docs/decision-log.md`](../docs/decision-log.md), [`ADR-001`](../docs/decisions/ADR-001-topic-and-scope.md)–[`ADR-005`](../docs/decisions/ADR-005-technology-stack-and-ui.md)
- 2. félévi ütemterv és GitHub Projects feladatszerkezet: [`00-project/05-project-2-roadmap.md`](05-project-2-roadmap.md)
