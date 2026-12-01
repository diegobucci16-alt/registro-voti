"""Test della libreria registro.voti."""

import pytest

from registro import voti


def test_modulo_importabile():
    assert voti is not None


# ============================================================
# Test dello Studente A (branch feature/media)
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


# ============================================================
# Test dello Studente B (branch feature/esito)
# ============================================================

def test_esito_promosso():
    assert voti.esito([7, 8, 6]) == "Promosso"


def test_esito_media_esattamente_sei_e_promosso():
    assert voti.esito([5, 7]) == "Promosso"


def test_esito_insufficiente():
    assert voti.esito([4, 5, 6]) == "Insufficiente"


def test_esito_lista_vuota_solleva_errore():
    with pytest.raises(ValueError):
        voti.esito([])


def test_voto_massimo():
    assert voti.voto_massimo([5, 9, 7]) == 9


def test_voto_massimo_voto_singolo():
    assert voti.voto_massimo([6]) == 6


def test_voto_massimo_lista_vuota_solleva_errore():
    with pytest.raises(ValueError):
        voti.voto_massimo([])


def test_voto_minimo():
    assert voti.voto_minimo([5, 9, 7]) == 5


def test_voto_minimo_con_voti_uguali():
    assert voti.voto_minimo([8, 8, 8]) == 8


def test_voto_minimo_lista_vuota_solleva_errore():
    with pytest.raises(ValueError):
        voti.voto_minimo([])
