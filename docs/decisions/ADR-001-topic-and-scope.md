# ADR-001 — Jóváhagyott projekt-téma és passzív anomáliadetektálási hatókör

- **Állapot:** Elfogadva (`2026-ST-02`)
- **Dátum:** 2026-11-29 (a projektkiírás és elfogadás alapján rögzítve)
- **Érintett fájlok:** `00-project/01-project-outline.md`, `00-project/02-specification.md`

## Kontextus

A **2026-ST-02** (*Hálózati anomáliák felismerése önfelügyelt gépi tanulással*) projekt témája hivatalosan jóváhagyásra került. A brief elvárja a normál forgalomból tanuló reprezentációalapú anomáliadetektálást, ugyanakkor kifejezetten kizárja a támadások végrehajtását, az aktív behatolást és az automatikus hálózati beavatkozást.

## Döntés

1. A projekt kizárólag **passzív, offline/kötegelt hálózati flow-elemzést és anomáliapontozást** valósít meg.
2. A rendszer kimenete soronkénti folytonos anomáliapontszám (nagyobb = gyanúsabb), validált küszöb feletti riasztási lista, valamint összehasonlító értékelési riport.
3. **Hatókörön kívül marad:** tűzfalszabály-írás, IP-blokkolás, aktív exploit, forgalomgenerálás, valós idejű éles SOC-integráció és céges/belső forgalmi adatok használata.

## Következmények

- A felhasználói felület és a backend API (UC-06, FR-18, BR-05) nem tartalmazhat semmilyen hálózati beavatkozási végpontot.
- Minden kísérlet és bemutató reprodukálhatóan, publikus benchmark-adaton fut.
