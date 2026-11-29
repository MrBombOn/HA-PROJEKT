# ADR-003 — Kizárólagos önfelügyelt tanulási (SSL) modellpár és klasszikus baseline-ok kizárása

- **Állapot:** Elfogadva (kiváltja a korábbi Isolation Forest + AE vázlatot)
- **Dátum:** 2026-11-29
- **Érintett fájlok:** `00-project/01-project-outline.md`, `00-project/02-specification.md`, `00-project/03-presentation-1-revised.md`, `00-project/04-presentation-2.md`

## Kontextus

Az eredeti P1 terv és a korábbi specifikáció egy klasszikus fa-alapú felügyelet nélküli baseline-t (Isolation Forest) párosított egy autoencoder iránnyal, tartalékként OCSVM-et és PCA-t említve. A módszertani újratervezés során azonban **kizárólagos önfelügyelt tanulási (Self-Supervised Learning, SSL)** irányt határoztunk meg: a projektben sem az Isolation Forest, sem más klasszikus felügyelet nélküli módszer (OCSVM, LOF, PCA, k-means) nem szerepelhet aktív modellként.

## Döntés

1. **Klasszikus felügyelet nélküli modellek tiltása:** Az Isolation Forest, One-Class SVM, Local Outlier Factor és PCA **nem** használhatók aktív detektorként vagy teljesítmény-tartalékként.
2. **Két eltérő SSL-paradigma azonos protokollon:**
   - **Modell A — Masked Denoising Autoencoder (Masked DAE)** *(prediktív / rekonstrukciós SSL)*: Véletlen jellemző-maszkolás és korrupció után az eredeti normalizált flow-vektor rekonstrukciója (Vincent et al., 2008; Yoon et al., 2020 nyomán). Pontszám: MSE rekonstrukciós hiba; oszloponkénti reziduum adja az elemzői magyarázhatóságot (FR-19).
   - **Modell B — NeuTraL AD** *(tanulható transzformációs kontrasztív SSL — Qiu et al., ICML 2021)*: $K$ tanulható neurális transzformáció ($T_1 \dots T_K$) és egy enkóder ($f_\phi$) közös optimalizálása Determinisztikus Kontrasztív Veszteséggel (DCL). A DCL-érték közvetlenül adja a determinisztikus anomáliapontszámot.
3. **Nincs előre kihirdetett győztes:** A két SSL-módszer eltérő indukciós torzítást vizsgál (input-rekonstrukció vs látens transzformációs invariancia). A végső rangsor csak a 2. féléves CIC-IDS2017 kísérletek után állapítható meg.
4. **SSL-en belüli tartalékpolitika:** Ha a számítási korlátok miatt bármelyik fő SSL-irány módosítást igényel a 2. félévben, az újabb megoldás is **kizárólag SSL lehet** (pl. SCARF-stílusú InfoNCE vagy SubTab), dokumentált ADR-frissítéssel és témavezetői egyeztetéssel.

## Következmények

- Egységes PyTorch-pipeline mindkét modellhez — nincs sklearn-alapú detektor és PyTorch-alapú detektor közötti keretrendszer-torzítás.
- Magasabb módszertani tisztaság és erősebb kutatási fókusz a P2 védésen és a 2. félévi prototípusban.
