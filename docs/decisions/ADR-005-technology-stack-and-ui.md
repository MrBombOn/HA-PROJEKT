# ADR-005 — Technológiai stack, reprodukálhatóság, Streamlit MVP UI és projektkövetés

- **Állapot:** Elfogadva (a GitHub Projects Trello-helyettesítése javasolt, külön oktatói jóváhagyásig nem hivatalosan megerősítettként kezelve)
- **Dátum:** 2026-11-29
- **Érintett fájlok:** `00-project/02-specification.md`, `00-project/04-presentation-2.md`, `00-project/05-project-2-roadmap.md`

## Kontextus

A kizárólagos SSL-újratervezés után mindkét aktív modell mélytanulási önfelügyelt architektúra. Emellett a projektnek a 2. félévben egyfelhasználós, könnyen demonstrálható, ugyanakkor reprodukálható prototípussá kell érnie. A korábbi kurzusdokumentáció feladatkövetőként Trellót említett, míg a projekt belső javaslata a GitHub Projects használata.

## Döntés

1. **Közös futtatókörnyezet:** Python 3.11+ és **PyTorch** mindkét SSL-modellhez (Masked DAE és NeuTraL AD).
2. **Számítási és adatkezelési eszközök:** `pandas` + `pyarrow` (Parquet) az előfeldolgozott CIC-subsetek gyors betöltéséhez; `scikit-learn` **kizárólag** skálázókhoz (`RobustScaler` / `StandardScaler`) és értékelési metrikákhoz (`roc_auc_score`, `average_precision_score`, `precision_recall_curve`, `roc_curve`, `auc`).
3. **Felhasználói felület:** A 2. félév **tervezett MVP felülete a Streamlit**, négy lineáris nézettel (`Dataset → Preprocess → Run/Compare → Alerts`). CLI + exportált riporttábla csak dokumentált tartalék, ha a UI-fejlesztés veszélyeztetné a kötelező SSL-kísérleti protokollt.
4. **Reprodukálhatóság és minőség:** Verziókezelt YAML-konfigurációk, rögzített random seed (`torch`, `numpy`), futásonkénti artefakt- és metrikamentés (`metrics.json`, `config.yaml`), `pytest` egységtesztek, `ruff` lintelés.
5. **Projektmenedzsment (javasolt irány, még nincs létrehozott tábla):** A projekt a **GitHub Projects** + GitHub Issues struktúrát javasolja (`00-project/05-project-2-roadmap.md`). Mivel a korábbi kurzuskövetelmények Trellót említettek, **nem állítjuk bizonyíték nélkül**, hogy a GitHub Projects hivatalosan elfogadott Trello-helyettesítés; jelenleg **még nem létezik élő tábla**, létrehozása és az oktatói egyeztetés a tulajdonos manuális feladata.

## Következmények

- Minden SSL-kísérlet ugyanolyan adatformátumot, seed-kezelést és hardverprofilt használ.
- A projektmenedzsment-státusz őszintén tükrözi a tényleges állapotot (kész feladatszerkezet a repóban, de még nincs külső tábla).
