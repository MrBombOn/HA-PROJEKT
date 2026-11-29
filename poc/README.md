# SSL Smoke POC (`poc/`)

Ez a könyvtár egy **minimális, szintetikus füstteszt-prototípus (smoke POC)**, amely a `00-project/02-specification.md` és az `ADR-003` / `ADR-004` / `ADR-005` döntések szerződését igazolja futtatható PyTorch kóddal.

> **Fontos figyelmeztetés:** Ez a POC **kizárólag szintetikus adaton** fut a szoftveres és statisztikai szerződés (szivárgásmentes skálázás, 0-támadásos `train_normal`, `val_normal` alapú FPR-küszöbkalibráció, determinisztikus DCL/DAE pontozás, top-5 maradékhiba-magyarázhatóság) ellenőrzésére. **Nem tartalmaz valós CIC-IDS2017 benchmark metrikákat.**

## Tartalom

- `ssl_smoke.py`: `MaskedDAE` (Modell A), `NeuTraLAD` (Modell B — DCL), szivárgásmentes `prepare_splits()`, `val_normal` FPR küszöbkalibráció és szintetikus füstteszt futtató.
- `tests/test_ssl_smoke.py`: `pytest` egységtesztek az FR-03, FR-07, FR-08, FR-19, ADR-003 és ADR-004 követelményekre.
- `requirements.txt`: Minimális Python-függőségek (`torch`, `numpy`, `scikit-learn`, `pytest`, `ruff`).

## Futtatás

```bash
pip install -r poc/requirements.txt
python3 -m poc.ssl_smoke
pytest poc/tests -v
ruff check poc
```
