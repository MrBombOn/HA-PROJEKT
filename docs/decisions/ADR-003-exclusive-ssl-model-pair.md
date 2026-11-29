# ADR-003 — Kizárólagos önfelügyelt tanulási (SSL) modellpár és klasszikus baseline-ok kizárása

- **Állapot:** Elfogadva (kibővített 2023–2025-ös szakirodalmi összevetéssel megerősítve)
- **Dátum:** 2026-11-29
- **Érintett fájlok:** `00-project/01-project-outline.md`, `00-project/02-specification.md`, `00-project/03-presentation-1-revised.md`, `00-project/04-presentation-2.md`, `docs/research-review.md`

## Kontextus

Az eredeti P1 terv és a korábbi specifikáció egy klasszikus fa-alapú felügyelet nélküli baseline-t (Isolation Forest) párosított egy autoencoder iránnyal, tartalékként OCSVM-et és PCA-t említve. A módszertani újratervezés során azonban **kizárólagos önfelügyelt tanulási (Self-Supervised Learning, SSL)** irányt határoztunk meg. A friss 2023–2025-ös szakirodalom (MCM — ICLR 2024, NPT-AD — ICML 2024, MS-IDS — 2025, RUIDS — 2023, DRL — ICLR 2025, GraphIDS — NeurIPS 2025) részletes 9-szempontú összevetése (`docs/research-review.md`) alapján felülvizsgáltuk a modellpárt.

## Döntés

1. **Klasszikus felügyelet nélküli modellek tiltása:** Az Isolation Forest, One-Class SVM, Local Outlier Factor, PCA és k-means **nem** használhatók aktív detektorként vagy teljesítmény-tartalékként (`BR-03`).
2. **Aktív modellpár megtartása — két valóban eltérő SSL-paradigma azonos PyTorch protokollon:**
   - **Modell A — Masked Denoising Autoencoder (Masked DAE)** *(prediktív / maszkolt rekonstrukciós SSL)*: $m_j \sim \text{Bernoulli}(p)$ maszkolás + $\epsilon$ zaj után $\tilde{x} = (1-m)\odot x + \epsilon$ bemenetből tiszta $x$ visszaállítása (Vincent et al., 2008; Sakurada & Yairi, 2014; VIME — Yoon et al., 2020). Tesztidőben determinisztikus tiszta MSE $S_{\text{DAE}}(x)$ + oszloponkénti reziduum $r_j(x)$ az elemzői magyarázhatósághoz (`FR-19`).
   - **Modell B — NeuTraL AD** *(tanulható transzformációs kontrasztív SSL — Qiu et al., ICML 2021)*: $K$ tanulható neurális transzformáció ($T_1 \dots T_K$) és közös enkóder ($f_\phi$) optimalizálása Determinisztikus Kontrasztív Veszteséggel (DCL, hőmérséklet $\tau > 0$). A DCL-érték $S_{\text{NeuTraL}}(x)$ közvetlen, determinisztikus, negatív minibatch nélküli anomáliapontszám.
3. **Miért nem cseréljük le őket MCM-re, NPT-AD-re, MS-IDS-re vagy GraphIDS-re?**
   - MCM / MS-IDS cseréje a NeuTraL AD helyére megszüntetné a kétparadigmás (rekonstrukciós vs kontrasztív) kontrasztot.
   - NPT-AD (sorok közti ABD figyelem) és GraphIDS (GNN + 32k flow-s ablak, IP-topológia) skálázási és szivárgásvédelmi (`BR-02`) okból irreális az MVP-ben.
4. **Nincs előre kihirdetett győztes:** Összehasonlítható CIC-IDS2017 kísérletek nélkül semmilyen empirikus fölényt nem jelentünk ki (`BR-10`).
5. **SSL-en belüli 2. féléves bővítési és tartalékpolitika:** Opcionális bővítésként az **MCM (ICLR 2024)** (tanulható többmaszkos rekonstrukció), tartalékként pedig a **SCARF (ICLR 2022)** és a **SubTab (NeurIPS 2021)** dokumentált, kizárólag külön ADR-frissítéssel és témavezetői egyeztetéssel.

## Következmények

- Valódi kétparadigmás összehasonlítás, egységes PyTorch-pipeline, reprodukálható képletek és CPU/GPU-n kivitelezhető MVP.
