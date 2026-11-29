# ADR-004 — Validáció-alapú küszöbkalibrálás és kiegyensúlyozatlan kiértékelési protokoll

- **Állapot:** Elfogadva (matematikai és metrikai pontosítással frissítve)
- **Dátum:** 2026-11-29
- **Érintett fájlok:** `00-project/02-specification.md`, `00-project/04-presentation-2.md`, `learning/mathematical-foundations.md`, `poc/ssl_smoke.py`

## Kontextus

Anomáliadetektálásnál a bináris riasztási döntéshez küszöb szükséges a folytonos pontszám felett. A teszthalmazon való küszöb- vagy modellhangolás közvetlen adatszivárgás (*threshold / model selection leakage*), a CIC-IDS2017 erős osztályaránytalansága miatt pedig az accuracy félrevezető. Továbbá pontosan meg kell különböztetni a NeuTraL AD hőmérséklet-paraméterét ($\tau$) a döntési küszöbtől ($\gamma$), valamint a lépcsős Average Precision (AP) és a trapezoid PR-AUC mutatókat (Davis & Goadrich, ICML 2006).

## Döntés

1. **Küszöb ($\gamma$) kizárólag a `val_normal` halmazról:** A `train_normal`-ból elkülönített, tanításkor nem látott `val_normal` (`BENIGN`) pontszám-eloszlásán határozzuk meg a döntési küszöböt a megadott validációs cél-FPR ($\alpha \in \{0{,}5\%, 1{,}0\%, 2{,}0\%, 5{,}0\%\}$, alapértelmezett: $\alpha = 1{,}0\%$) alapján:
   $$\gamma = Q_{1-\alpha}\!\left(S(\mathcal{D}_{\text{val\_normal}})\right), \qquad \hat{y}(x) = \mathbb{I}[S(x) \ge \gamma]$$
   *(Jelölés: a küszöb minden dokumentumban $\gamma$, elkülönítve a NeuTraL AD $\tau$ hőmérsékletétől.)*
2. **Teszthalmaz szigorú védelme:** A `test` halmaz **soha** nem befolyásolja a skálázót, a modellválasztást, a hiperparamétereket vagy a $\gamma$ küszöböt; kizárólag a végső kiértékelésre szolgál.
3. **Külön riportálandó metrikapárok (tilos összekeverni őket):**
   - **Validációs cél-FPR ($\alpha$)** vs. **Ténylegesen megfigyelt teszt FPR** ($\text{FPR}_{\text{test}}(\gamma)$ — eltérhet $\alpha$-tól mintavételi szórás vagy `Monday` vs `Tue–Fri` eloszláseltolódás miatt).
   - **Validációs küszöbnél mért teszt TPR** ($\text{TPR}_{\text{test}}(\gamma)$ — operatív riasztási találati arány rögzített $\gamma$-nál) vs. **ROC-görbéről olvasott $\text{TPR}@\text{FPR}=\alpha$** (leíró rangsorolási mutató, nem szivárgásmentes küszöbválasztás).
   - **Average Precision (AP)** (`average_precision_score`, lépcsős összeg $\sum_n (R_n - R_{n-1}) P_n$ — **elsődleges rangsorolási metrika**) vs. **Trapezoid PR-AUC** (`auc(recall, precision)` — külön néven riportálva, soha nem összemosva AP-vel).
   - **AUROC** + számítási költség (wall-clock tanítási/inferencia-idő és csúcs-RAM/VRAM).
4. **Általánosítás (LOAFO, `FR-15`):** Legalább egy támadáscsalád teljes kizárása minden fejlesztői döntésből (*Leave-One-Attack-Family-Out*), kizárólag a végső általánosítási riportban értékelve.
5. **Eredménykategóriák szigorú szétválasztása (`BR-10`):** Minden dokumentumban külön kezeljük: (1) publikált szakirodalmi eredmények, (2) szintetikus POC füstteszt eredmények (`SYNTHETIC_SMOKE_ONLY_NOT_CICIDS2017`), (3) tervezett 2. féléves CIC-IDS2017 kísérletek.

## Következmények

- Üzemeltetői és tudományos szempontból is pontos, félreértésmentes kiértékelési protokoll.
- A szintetikus POC (`poc/ssl_smoke.py`) szerződéstesztekkel ellenőrzi az AP vs trapezoid PR-AUC és a $\gamma$ küszöb viselkedését.
