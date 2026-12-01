"""Test della libreria registro.voti."""

import pytest

from registro import voti


def test_modulo_importabile():
    # Controlla solo che il modulo esista e si importi senza errori
    assert voti is not None


# ============================================================
# Test dello Studente A (branch feature/media)
# ============================================================



# ============================================================
# Test dello Studente B (branch feature/esito)
# ============================================================
def test_media_valori_interi():
    assert voti.media([6, 7, 8]) == 7


def test_media_arrotondata_a_due_decimali():
    assert voti.media([6, 7, 7]) == 6.67


def test_media_voto_singolo():
    assert voti.media([9]) == 9


def test_media_lista_vuota_solleva_errore():
    with pytest.raises(ValueError):
        voti.media([])


def test_voto_valido_dentro_intervallo():
    assert voti.voto_valido(7) is True


def test_voto_valido_estremi_inclusi():
    assert voti.voto_valido(1) is True
    assert voti.voto_valido(10) is True


def test_voto_valido_fuori_intervallo():
    assert voti.voto_valido(0) is False
    assert voti.voto_valido(11) is False
