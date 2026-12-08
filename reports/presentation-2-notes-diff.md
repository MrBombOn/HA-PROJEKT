# Presentation 2 — jegyzetváltozások (owner véglegesített szöveg)

**Forrás:** owner véglegesített jegyzetek (`p1-p2-owner-final-notes.md`). A szöveg szó szerint beépítve; nem szerkesztve.

## Összefoglaló

- Mind a 16 dia elmondandó szövege, fogalomlistája (és ahol van: átvezetése) lecserélődött az owner végleges változatára.
- Az 01. és 16. dián **nincs ÁTVEZETÉS** (owner szerint).
- A korábbi rövid, 3 mezős tömör jegyzetek helyett hosszabb, többbekezdéses előadói szöveg került be.

## Diaonkénti eltérés (röviden)

### 01. Címdia
- **Változás:** Új köszönés/bevezető; ML fogalom hozzáadva; nincs átvezetés.
- **Hossz:** régi jegyzetblokk ~581 karakter → új ~534 karakter.

### 02. A funkcionális tervtől a technikai megvalósításig
- **Változás:** Részletesebb fejlődési narratíva; ML fogalom; új átvezetés a követelményekhez.
- **Hossz:** régi jegyzetblokk ~650 karakter → új ~948 karakter.

### 03. Követelmények és megvalósításuk
- **Változás:** PC/kötegelt feldolgozás hangsúly; FR/NFR/Reproducibility/Batch fogalmak.
- **Hossz:** régi jegyzetblokk ~658 karakter → új ~1429 karakter.

### 04. Adathalmaz és előfeldolgozás
- **Változás:** Flow vs Packet magyarázat; RobustScaler/IQR/leakage bővebben; CIC-IDS2017 CIC névvel.
- **Hossz:** régi jegyzetblokk ~665 karakter → új ~2768 karakter.

### 05. Önfelügyelt tanulás a projektben
- **Változás:** Két módszer elágazása bővebben; Reconstruction/Contrastive fogalmak.
- **Hossz:** régi jegyzetblokk ~647 karakter → új ~1353 karakter.

### 06. Masked Denoising Autoencoder – Felépítés
- **Változás:** Maszkolás + enkóder/dekóder pedagógiai magyarázat; Latent/Reconstruction Error.
- **Hossz:** régi jegyzetblokk ~600 karakter → új ~1480 karakter.

### 07. Masked DAE – Működés számpéldával
- **Változás:** MSE számolás lépésről lépésre; Training/Inference megkülönböztetés.
- **Hossz:** régi jegyzetblokk ~656 karakter → új ~1749 karakter.

### 08. NeuTraL AD – Felépítés
- **Változás:** NeuTraL AD elv vs DAE; DCL/Shared Encoder.
- **Hossz:** régi jegyzetblokk ~632 karakter → új ~1556 karakter.

### 09. NeuTraL AD – Működés példával
- **Változás:** Szemléltető 0,15 / 1,80 pontszámok hangsúlyozva; Threshold fogalom.
- **Hossz:** régi jegyzetblokk ~694 karakter → új ~1647 karakter.

### 10. Modellek összehasonlítása és kiértékelése
- **Változás:** Recall/FPR/AUROC/AP/RAM/VRAM részletes magyarázat; TP/TN/FP/FN.
- **Hossz:** régi jegyzetblokk ~852 karakter → új ~2701 karakter.

### 11. Az alkalmazás technikai felépítése
- **Változás:** Három réteg felelősségei; Modular Architecture.
- **Hossz:** régi jegyzetblokk ~523 karakter → új ~1238 karakter.

### 12. Rendszerarchitektúra
- **Változás:** CSV/Parquet → modulok → Streamlit folyamat; PyTorch/UI.
- **Hossz:** régi jegyzetblokk ~572 karakter → új ~1389 karakter.

### 13. Technológiai döntések
- **Változás:** Tech indoklások bővebben (GPU, autodiff, Parquet, Streamlit).
- **Hossz:** régi jegyzetblokk ~600 karakter → új ~2129 karakter.

### 14. Az alkalmazás felületi terve
- **Változás:** Négy képernyő részletes elmondása; UX/Wireframe/Dashboard.
- **Hossz:** régi jegyzetblokk ~605 karakter → új ~1334 karakter.

### 15. A megvalósítás lépései
- **Változás:** Négy lépés + UI/UX véglegesítés; Implementation/Integration.
- **Hossz:** régi jegyzetblokk ~510 karakter → új ~1144 karakter.

### 16. Kockázatok és összefoglalás
- **Változás:** Kockázatok bővebb kezelése; nincs átvezetés; záró köszönés.
- **Hossz:** régi jegyzetblokk ~624 karakter → új ~1587 karakter.

## Állítások, amelyek a dián csak részben / példaként látszanak

- **09. dia:** A jegyzet kiemeli, hogy a 0,15 és 1,80 pontszámok **szemléltető** értékek, és a tényleges döntés küszöbértéken alapul. A dián a két kártya „Példa” címkével szerepel.
- **14. dia:** A jegyzet a **négy képernyőt** (adathalmaz, előfeldolgozás, modellek, anomáliák) részletesen elmondja; a dián a 2×2 wireframe ezt mutatja, tervezett felületként.
- **04. dia:** A jegyzet Packet vs Flow magyarázatot ad; a dián a példa tábla + pipeline látszik, a Packet fogalom csak a jegyzetben hangzik el.
- **07. dia:** A jegyzet részletezi a súlyok módosítását és a cél (normál vs rendellenes különbség); a dián az MSE=2 példa és a két alsó panel van.
- **10. dia:** A jegyzet TP/TN/FP/FN és RAM/VRAM részleteket mond; a dián a négy metrikakártya és a train/val/test folyamat látszik.

## Megjegyzések (nem módosítottam a szöveget)

- A 03. dia fogalmainál „nem funkcionális” írásmód kötőjel nélkül szerepel az elmondandóban, a fogalomlistában pedig „Non-functional” — owner szöveg, változatlanul hagyva.
- A 16. dia zárása „Köszönöm szépen a figyelmet!” (a dián: „Köszönöm a figyelmet!”) — eltérés jelezve, szöveg nem igazítva.
