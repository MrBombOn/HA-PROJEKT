# ADR-002 — Jóváhagyott primer adathalmaz: CIC-IDS2017 és hibakezelési protokoll

- **Állapot:** Elfogadva (jóváhagyott primer adathalmaz; a javított kiadás szakmailag ajánlott)
- **Dátum:** 2026-11-29
- **Érintett fájlok:** `00-project/01-project-outline.md`, `00-project/02-specification.md`, `docs/audit-and-ssl-redesign.md`, `docs/research-review.md`

## Kontextus

A jelentkezés és az 1. prezentáció idején a CIC-IDS2017 adathalmaz primer benchmarkként való használata még témavezetői jóváhagyásra várt. Időközben a témavezető a **CIC-IDS2017** adathalmazt jóváhagyta primer benchmarkként. Ugyanakkor a lektorált szakirodalom (Engelen et al., IEEE SPW 2021; Liu et al., IEEE CNS 2022) dokumentált flow-generálási és címkézési hibákat tárt fel az eredeti `CICFlowMeter` kimenetben.

## Döntés

1. A projekt témavezető által jóváhagyott primer benchmark-adathalmaza a **CIC-IDS2017** (Sharafaldin et al., ICISSP 2018).
2. A feltárt `CICFlowMeter` hibák (>25% „TCP appendix” töredék, hibás `RST`-kezelés, `Attempted` címkezaj) kezelésére **szakmailag ajánlott** az Engelen et al. (2021/2022) javított flow-kiadás használata. *(Pontosítás: a témavezetői jóváhagyás a CIC-IDS2017 benchmarkra szól; a javított kiadás szakmai ajánlás, amelyet a 2. félév M1 szakaszában a témavezetővel egyeztetve és pontos fájlhash-sel rögzítünk, szükség esetén az eredeti `MachineLearningCSV`-vel összevetve.)*
3. **Kötelező adattisztítási és szivárgásmentes szabályok:**
   - Azonosító/szivárgó oszlopok (`Flow ID`, `Source IP`, `Destination IP`, `Timestamp`) és a címkeoszlop kizárása a modell bemenetéből (`BR-02`).
   - `NaN`, `Inf`/`-Inf` és érvénytelen negatív értékek explicit kezelése; duplikátum-szabály naplózása.
   - Idő- és nap-tudatos szétválasztás: a `train_normal` és `val_normal` csak `BENIGN` flow-kat tartalmaz (0 támadás, futásidejű ellenőrzéssel); a skálázó és imputáló kizárólag a `train_normal` statisztikáin illeszkedik (`FR-07`, `FR-08`).
4. Nyers `.csv` és `.parquet` adatfájlok nem kerülnek a Git-repóba (`.gitignore`).

## Következmények

- A primer benchmark választása lezárt, miközben pontosan elkülönítjük a jóváhagyott alaphalmazt és az ajánlott javított kiadást.
- A 2. félév M2 fázisában kötelező mérni a hétfői (`Monday`) és a későbbi napok (`Tue–Fri`) `BENIGN` forgalma közötti eloszláseltolódást (*distribution shift*).
