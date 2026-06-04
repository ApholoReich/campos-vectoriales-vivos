from src.vector_engine import (
    green_circulo,
    campo_conservativo,
    stokes_circulo
)

import numpy as np


def test_green():

    resultado = green_circulo(2)

    assert abs(
        resultado["numerico"] -
        resultado["analitico"]
    ) < 1e-2


def test_conservativo():

    resultado = campo_conservativo()

    assert abs(
        resultado["numerico"] - 3.0
    ) < 1e-10


def test_stokes():

    resultado = stokes_circulo(2)

    assert abs(
        resultado["numerico"] -
        resultado["analitico"]
    ) < 1e-2