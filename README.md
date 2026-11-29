# HA-PROJEKT — 2026-ST-02

**Horváth Ádám (DJLZI4)** · Projekt tantárgy (1–2. félév)  
**Téma:** **2026-ST-02** — *Hálózati anomáliák felismerése önfelügyelt gépi tanulással*  
**Témavezető (projektbrief szerint):** Tamás STORCZ  
**Állapot:** Téma jóváhagyva · CIC-IDS2017 jóváhagyva · Kizárólagos önfelügyelt (SSL) architektúra · P1 leadva (2026-10-21) · P2 védésre kész (2026-12-02 reggelre)

---

## Dokumentumok és navigáció

| Dokumentum | Szerep | Állapot |
| --- | --- | --- |
| [`00-project/application/round-2/2026-ST-02.md`](00-project/application/round-2/2026-ST-02.md) | Eredeti 2. körös jelentkezés | Történeti rekord (megőrizve) |
| [`00-project/01-project-outline.md`](00-project/01-project-outline.md) | Projektvázlat, hatókör, mérföldkövek | Aktuális |
| [`00-project/02-specification.md`](00-project/02-specification.md) | Funkcionális és technikai specifikáció (SSL) | Frissítve (SSL újratervezés) |
| [`00-project/03-presentation-1.md`](00-project/03-presentation-1.md) | 1. prezentáció (2026-10-21-én bemutatva) | Történeti rekord (megőrizve) |
| [`00-project/03-presentation-1-revised.md`](00-project/03-presentation-1-revised.md) | 1. prezentáció átdolgozott, SSL-tiszta változata | PowerMD-kompatibilis |
| [`00-project/04-presentation-2.md`](00-project/04-presentation-2.md) | 2. prezentáció — *Kezdeti technikai javaslat* (2026-12-02) | PowerMD-kompatibilis, védésre kész |
| [`00-project/05-project-2-roadmap.md`](00-project/05-project-2-roadmap.md) | 2. félévi (Projekt 2) megvalósítási ütemterv | Aktuális |
| [`docs/audit-and-ssl-redesign.md`](docs/audit-and-ssl-redesign.md) | Repóaudit, szakirodalom, SSL modellválasztás és értékelési protokoll | Aktuális |
| [`docs/decisions/`](docs/decisions/ADR-003-exclusive-ssl-model-pair.md) | Architektúrai döntési napló (`ADR-001` – `ADR-005`) | Aktuális |
| [`learning/README.md`](learning/README.md) | Hallgatói felkészítő csomag (elmélet, protokoll, fogalomtár, 30 védési kérdés) | Magyar, vizsgára kész |
| [`poc/README.md`](poc/README.md) | Minimális szintetikus SSL füstteszt (nem CIC benchmark) | Futtatható ellenőrzés |

---

## Fő módszertani döntések (összefoglaló)

1. **Kizárólagos önfelügyelt tanulás (SSL):** A rendszer nem használ klasszikus felügyelet nélküli módszereket (Isolation Forest, One-Class SVM, LOF, PCA) aktív detektorként. Két eltérő SSL-paradigma kerül összehasonlításra azonos PyTorch protokollon:
   - **Masked Denoising Autoencoder (Masked DAE)** — prediktív / rekonstrukciós SSL
   - **NeuTraL AD** (Qiu et al., ICML 2021) — tanulható transzformációs kontrasztív SSL (DCL)
   - **Nincs előre kihirdetett győztes:** A rangsort kizárólag a 2. féléves mérések döntik el.
2. **Adathalmaz:** A **CIC-IDS2017** jóváhagyott primer benchmark (Engelen et al., 2021/2022 javított flow-konstrukciós és címkézési tanulságokkal, szigorúan szivárgásmentes `train_normal` / `val_normal` / `test` + LOAFO protokollal).
3. **Passzív hatókör:** Anomáliapontszám és elemzői lista; nincs aktív támadás vagy automatikus tűzfal-beavatkozás.

---

## Prezentációk megnyitása PowerMD-ben

1. Nyisd meg a [PowerMD](https://powermd.atom-forge.eu/) felületet → **Open from a link** (vagy töltsd be helyben a `.md` fájlt).
2. Add meg a kiválasztott prezentáció nyers GitHub URL-jét (`00-project/04-presentation-2.md` vagy `00-project/03-presentation-1-revised.md`).
3. A `<!-- @note -->` blokkok kizárólag a telefonos előadói nézetben látszanak; a kivetített dián nem jelennek meg.

---

## Helyi fejlesztői környezet

```bash
git clone https://github.com/MrBombOn/HA-PROJEKT.git
cd HA-PROJEKT
```

A `projekt_kovetelmenyek/` és a nyers adathalmazok (`data/raw/`, `datasets/`) `.gitignore` alá esnek, nem részei a publikus repónak.
