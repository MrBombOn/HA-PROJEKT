# Presentation 2 — jegyzetváltozások (owner rövid v2 = hivatalos)

**Új mérvadó szöveg:** `p1-p2-owner-notes-v2-short.md` (rövid).
**Elvetett:** `p1-p2-owner-final-notes.md` (hosszú) — többé nem hivatalos.

## Fő változások

- Minden dián **nincs ÁTVEZETÉS** (szándékos).
- Szekciócímek: félkövér sorok `**ELMONDANDÓ SZÖVEG**` / `**FOGALMAK ÉS RÖVIDÍTÉSEK**` (kettőspont nélkül).
- A szöveg rövidebb, beszélt hangvételű; a 04. dia listaelemei (`- ...`) megmaradtak.
- **KÖVETKEZŐ DIÁK** (01–15): a jóváhagyott szövegen **kívüli** tartalék, mert a PowerMD remote natívan csak **1** következő diát mutat (`NEXT SLIDE`). Nincs natív „2 dia előrevetítés” beállítás/direktíva a docs szerint.

## Diaonként (röviden)

### 01
- Rövidebb címdia-köszönés; ML/SSL fogalmak.
- Beszédszavak (ELMONDANDÓ): 24

### 02
- Átdolgozott fejlődési narratíva; nincs átvezetés.
- Beszédszavak (ELMONDANDÓ): 82

### 03
- PC / kötegelt feldolgozás; FR/NFR fogalmak bővebb magyarázattal.
- Beszédszavak (ELMONDANDÓ): 92

### 04
- Packet/Flow + 4 lépéses lista (tisztítás/felosztás/skálázás/tanítás); címke-leakage.
- Beszédszavak (ELMONDANDÓ): 222

### 05
- SSL elágazás Masked DAE vs NeuTraL.
- Beszédszavak (ELMONDANDÓ): 79

### 06
- Maszkolás + enkóder/dekóder.
- Beszédszavak (ELMONDANDÓ): 109

### 07
- MSE=2 példa, inference maszkolás nélkül.
- Beszédszavak (ELMONDANDÓ): 167

### 08
- NeuTraL vs rekonstrukció; DCL.
- Beszédszavak (ELMONDANDÓ): 99

### 09
- 0,15 / 1,80 szemléltető pontszámok.
- Beszédszavak (ELMONDANDÓ): 128

### 10
- Recall/FPR/AUROC/AP + erőforrás.
- Beszédszavak (ELMONDANDÓ): 140

### 11
- Három réteg + Python alap.
- Beszédszavak (ELMONDANDÓ): 72

### 12
- CSV/Parquet → modulok → Streamlit.
- Beszédszavak (ELMONDANDÓ): 94

### 13
- Tech indoklások (pandas/NumPy/Parquet/sklearn/PyTorch/Streamlit).
- Beszédszavak (ELMONDANDÓ): 123

### 14
- Négy képernyő terv; még nem kész app.
- Beszédszavak (ELMONDANDÓ): 70

### 15
- Négy megvalósítási lépés.
- Beszédszavak (ELMONDANDÓ): 66

### 16
- Kockázatok + záró köszönés; nincs következő dia.
- Beszédszavak (ELMONDANDÓ): 118

## PowerMD előrevetítés vizsgálat

- Docs (`prmd.atom-forge.eu/docs` / `syntax.md`): `@note` = speaker-only; **nincs** direktíva/beállítás 2 következő dia preview-ra.
- Valódi remote UI: van natív **`NEXT SLIDE`** blokk, de **csak 1** következő dia címével; a Remote control panelben nincs preview-szám mező.
- Ezért 01–15 `@note` végén **`KÖVETKEZŐ DIÁK`** lista (max 2 cím) — owner elfogadására vár.

## Dia vs jegyzet (nem szövegjavítás)

- 09: 0,15 / 1,80 szemléltető.
- 14: négy képernyő a wireframe-en.
