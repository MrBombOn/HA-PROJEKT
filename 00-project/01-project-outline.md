---
project_id: "2026-ST-02"
title: "Hálózati anomáliák felismerése önfelügyelt gépi tanulással"
student: "Horváth Ádám (DJLZI4)"
supervisor: "Tamás STORCZ (projektbrief szerint)"
status: "approved"
primary_dataset: "CIC-IDS2017 (approved)"
paradigm: "Exclusive Self-Supervised Learning (SSL)"
tracking: "GitHub Projects"
---

# Projektvázlat — 2026-ST-02

## 1. Kiindulás és jóváhagyott állapot

- **Projektazonosító:** `2026-ST-02`
- **Téma állapota:** Jóváhagyva.
- **Elsődleges adathalmaz:** **CIC-IDS2017** — jóváhagyva (ADR-002).
- **1. prezentáció (P1):** Leadva `2026-10-21`-én (történeti verzió megőrizve: `00-project/03-presentation-1.md`; az SSL újratervezéssel összehangolt változat: `00-project/03-presentation-1-revised.md`).
- **2. prezentáció (P2):** *Kezdeti technikai javaslat* előkészítve `2026-12-02` reggelre (`00-project/04-presentation-2.md`).
- **Feladatkövetés:** GitHub Projects és GitHub Issues (Trello helyett).

## 2. Cél és hatókör

A projekt célja egy **passzív, önfelügyelt gépi tanulásra (SSL) épülő** hálózati flow-anomáliadetektáló prototípus tervezése (1. félév) és reprodukálható megvalósítása (2. félév).

### Hatókörön belül
- Publikus benchmark hálózati flow-adat (**CIC-IDS2017**, különös figyelemmel az Engelen et al. 2021 / Liu et al. 2022 által azonosított flow- és címkehibák kezelésére).
- Szigorúan szivárgásmentes, **kizárólag normál (`BENIGN`) forgalmon történő** előfeldolgozás és önfelügyelt tanítás.
- **Két eltérő SSL-megközelítés** összehasonlítása azonos PyTorch protokollon (nincs előre kihirdetett győztes):
  1. **Masked Denoising Autoencoder (Masked DAE)** — prediktív / rekonstrukciós SSL (feature-szintű reziduummal az elemzői értelmezhetőséghez).
  2. **NeuTraL AD** (Qiu et al., ICML 2021) — tanulható neurális transzformációs kontrasztív SSL Determinisztikus Kontrasztív Veszteséggel (DCL).
- Validációs (`val_normal`) FPR-célon alapuló küszöbválasztás (ADR-004), kiegyensúlyozatlan metrikák (PR-AUC, AUROC, TPR@FPR) és Leave-One-Attack-Family-Out (LOAFO) általánosítási teszt.
- Egyfelhasználós **Streamlit MVP** elemzői felület a 2. félévben.

### Hatókörön kívül (ADR-001)
- Támadások végrehajtása, exploitok, forgalomgenerálás.
- Automatikus hálózati ellenintézkedés (tűzfalszabály-írás, IP-blokkolás, portletiltás).
- Éles vállalati SOC-integráció és belső/céges hálózati dumpok használata.

## 3. Féléves mérföldkövek

| Fázis | Tartalom | Státusz / Céldátum |
| --- | --- | --- |
| **Jelentkezés** | Round-2 jelentkezés (`00-project/application/round-2/2026-ST-02.md`) | Elfogadva |
| **Funkcionális specifikáció** | `00-project/02-specification.md` (SSL-re frissítve) | Kész |
| **Presentation 1** | Funkcionális specifikáció bemutató (`03-presentation-1.md` megőrizve; `03-presentation-1-revised.md` SSL-verzió) | Leadva: 2026-10-21; átdolgozás kész |
| **Presentation 2** | Kezdeti technikai javaslat (`00-project/04-presentation-2.md`) + `learning/` csomag | Kész a 2026-12-02 reggeli védésre |
| **Projekt 2 (2. félév)** | Adatpipeline, Masked DAE + NeuTraL AD kísérletek, LOAFO, Streamlit MVP (`00-project/05-project-2-roadmap.md`) | Tervezve |

## 4. Kapcsolódó dokumentumok

- Specifikáció: [`00-project/02-specification.md`](02-specification.md)
- Audit, szakirodalom és modellválasztás: [`docs/audit-and-ssl-redesign.md`](../docs/audit-and-ssl-redesign.md)
- Architektúrai döntések: [`ADR-001`](../docs/decisions/ADR-001-topic-and-scope.md), [`ADR-002`](../docs/decisions/ADR-002-primary-dataset-cicids2017.md), [`ADR-003`](../docs/decisions/ADR-003-exclusive-ssl-model-pair.md), [`ADR-004`](../docs/decisions/ADR-004-validation-threshold-and-eval.md), [`ADR-005`](../docs/decisions/ADR-005-technology-stack-and-ui.md)
- 2. félévi ütemterv: [`00-project/05-project-2-roadmap.md`](05-project-2-roadmap.md)
