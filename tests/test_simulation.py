import random
import pytest

from bewerbungsmodell.simulation import simuliere_bewerbungsprozess, simuliere_szenario, kennzahlen


def test_sicherer_erfolg():
    result = simuliere_bewerbungsprozess(1, 1, 1, random.Random(42))
    assert result == type(result)(1, 1, 1)


def test_wiederholbarkeit():
    args = (100, 42, 0.054, 0.25925925925925924, 0.91)
    assert simuliere_szenario(*args) == simuliere_szenario(*args)


def test_ungueltige_wahrscheinlichkeit():
    with pytest.raises(ValueError):
        simuliere_szenario(10, 42, 1.2, 0.2, 0.9)


def test_kennzahlen_fuer_sicheres_szenario():
    stats = kennzahlen(simuliere_szenario(10, 42, 1, 1, 1))
    assert stats["mittelwert_bewerbungen"] == 1
    assert stats["minimum"] == stats["maximum"] == 1


def test_simulationsanzahl_positiv():
    with pytest.raises(ValueError):
        simuliere_szenario(0, 42, 0.05, 0.25, 0.9)
