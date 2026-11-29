# ADR-002 — Jóváhagyott primer adathalmaz: CIC-IDS2017 és hibakezelési protokoll

- **Állapot:** Elfogadva (jóváhagyott döntés)
- **Dátum:** 2026-11-29
- **Érintett fájlok:** `00-project/01-project-outline.md`, `00-project/02-specification.md`, `docs/audit-and-ssl-redesign.md`

## Kontextus

A jelentkezés és az 1. prezentáció idején a CIC-IDS2017 adathalmaz primer benchmarkként való használata még témavezetői jóváhagyásra várt. Időközben a CIC-IDS2017 hivatalosan jóváhagyásra került. Ugyanakkor a szakirodalom (Engelen et al., IEEE SPW 2021; Liu et al., IEEE CNS 2022) dokumentált flow-generálási és címkézési hibákat tárt fel az eredeti `CICFlowMeter` kimenetben.

## Döntés

1. A projekt primer benchmark-adathalmaza a **CIC-IDS2017** (Sharafaldin et al., ICISSP 2018).
2. A feldolgozás során **preferált** a javított flow-rekonstrukcióval és `Attempted` jelöléssel ellátott Engelen et al. (2021/2022) kiadás; az eredeti `MachineLearningCSV` használata esetén a használt fájlverziót és a tisztítási szabályokat a minőségjelentés kötelezően rögzíti.
3. **Kötelező adattisztítási és szivárgásmentes szabályok:**
   - Azonosító/szivárgó oszlopok (`Flow ID`, `Source IP`, `Destination IP`, `Timestamp`) kizárása a modell bemenetéből.
   - `NaN`, `Inf`/`-Inf` és érvénytelen negatív értékek explicit kezelése; duplikátum-szabály naplózása.
   - Idő- és nap-tudatos szétválasztás: a `train_normal` csak `BENIGN` flow-kat tartalmaz (0 támadás, futásidejű ellenőrzéssel); a skálázó és imputáló kizárólag a `train_normal` statisztikáin illeszkedik.
4. Nyers `.csv` és `.parquet` adatfájlok nem kerülnek a Git-repóba (`.gitignore`).

## Következmények

- Megszűnik a nyitott „adathalmaz jóváhagyásra vár” kockázat.
- A 2. félévben kötelező vizsgálni a hétfői (`Monday`) és a későbbi napok (`Tue–Fri`) `BENIGN` forgalma közötti esetleges eloszláseltolódást (*distribution shift*).
