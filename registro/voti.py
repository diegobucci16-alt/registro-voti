"""Libreria per la gestione dei voti scolastici."""


# ============================================================
# Funzioni dello Studente A (branch feature/media)
# ============================================================



# ============================================================
# Funzioni dello Studente B (branch feature/esito)
# ============================================================
def media(voti):
    """Media aritmetica arrotondata a 2 decimali. ValueError se la lista è vuota."""
    if not voti:
        raise ValueError("La lista dei voti è vuota")
    return round(sum(voti) / len(voti), 2)


def voto_valido(v):
    """True se il voto è compreso tra 1 e 10 (estremi inclusi)."""
    return 1 <= v <= 10
