"""Libreria per la gestione dei voti scolastici."""


# ============================================================
# Funzioni dello Studente A (branch feature/media)
# ============================================================



# ============================================================
# Funzioni dello Studente B (branch feature/esito)
# ============================================================

def esito(voti):
    """"Promosso" se la media è almeno 6, altrimenti "Insufficiente". ValueError se la lista è vuota."""
    if not voti:
        raise ValueError("La lista dei voti è vuota")
    if sum(voti) / len(voti) >= 6:
        return "Promosso"
    return "Insufficiente"


def voto_massimo(voti):
    """Voto più alto. ValueError se la lista è vuota."""
    if not voti:
        raise ValueError("La lista dei voti è vuota")
    return max(voti)


def voto_minimo(voti):
    """Voto più basso. ValueError se la lista è vuota."""
    if not voti:
        raise ValueError("La lista dei voti è vuota")
    return min(voti)
