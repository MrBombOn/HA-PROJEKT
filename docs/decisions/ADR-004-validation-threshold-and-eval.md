# ADR-004 — Validáció-alapú küszöbkalibrálás és kiegyensúlyozatlan kiértékelési protokoll

- **Állapot:** Elfogadva
- **Dátum:** 2026-11-29
- **Érintett fájlok:** `00-project/02-specification.md`, `00-project/04-presentation-2.md`

## Kontextus

Anomáliadetektálásnál a bináris riasztási döntéshez küszöb ($\tau$) szükséges a folytonos pontszám felett. Egy tetszőleges „95. vagy 99. percentilis” bemondása nem mérnöki eljárás, a teszthalmazon való küszöbhangolás pedig közvetlen adatszivárgás (*threshold leakage*). Emellett a CIC-IDS2017 erősen kiegyensúlyozatlan, így az accuracy félrevezető.

## Döntés

1. **Küszöb kizárólag a `val_normal` halmazról:** A `train_normal`-ból elkülönített, tanításkor nem látott `val_normal` (`BENIGN`) pontszám-eloszlásán vizsgáljuk a konfigurálható FPR-célokat (pl. $\text{FPR}_{\text{val}} \in \{0{,}5\%, 1{,}0\%, 2{,}0\%, 5{,}0\%\}$).
2. **Alapértelmezett szabály:** $\tau = \text{Quantile}_{1 - \alpha}(S(\text{val\_normal}))$, ahol alapértelmezés szerint $\alpha = 0{,}01$ (1% validációs tévesriasztási cél). Minden futási riport rögzíti a vizsgált jelölteket, a választott $\tau$-t és a választási szabályt.
3. **Teszthalmaz védelme:** A `test` halmaz kizárólag végső mérésre szolgál; tilos rajta küszöböt vagy hiperparamétert hangolni.
4. **Elsődleges metrikák:** **PR-AUC** (elsődleges ritka támadásoknál), **AUROC**, **TPR @ rögzített FPR** ($0{,}5\%, 1\%, 5\%$), tényleges teszt FPR, valamint számítási költség (wall-clock idő és csúcsmemória).
5. **Általánosítás (FR-15):** Legalább egy támadáscsalád Leave-One-Attack-Family-Out (**LOAFO**) jellegű visszatartása a fejlesztői döntésektől a független végső értékeléshez.

## Következmények

- Üzemeltetői szemmel is értelmezhető riasztási ráta (FPR-költségvetés).
- Teljesen reprodukálható, szivárgásmentes összehasonlítás a Masked DAE és a NeuTraL AD között.
