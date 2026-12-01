# registro-voti

![CI](https://github.com/diegobucci16-alt/registro-voti/actions/workflows/ci.yml/badge.svg)

Libreria Python per la gestione dei voti scolastici.

## Funzioni

| Funzione | Descrizione |
|---|---|
| `media(voti)` | Media aritmetica arrotondata a 2 decimali (`ValueError` se la lista è vuota) |
| `voto_valido(v)` | `True` se il voto è tra 1 e 10 compresi |
| `esito(voti)` | `"Promosso"` se la media è almeno 6, altrimenti `"Insufficiente"` |
| `voto_massimo(voti)` | Voto più alto (`ValueError` se la lista è vuota) |
| `voto_minimo(voti)` | Voto più basso (`ValueError` se la lista è vuota) |

## Eseguire i test in locale

```bash
pip install -r requirements.txt
python -m pytest --cov=registro --cov-fail-under=80
```
