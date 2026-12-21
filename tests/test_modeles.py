import pytest
from app.modeles import Etudiant, Option, Inscription


def test_creation_etudiant_valide():
    e = Etudiant("E1", "Ali", "Sami", "BIS")
    assert e.id == "E1"
    assert e.parcours == "BIS"


def test_etudiant_champ_obligatoire():
    with pytest.raises(ValueError):
        Etudiant("", "Ali", "Sami", "BIS")


def test_option_capacite_negative_interdite():
    with pytest.raises(ValueError):
        Option("O1", "Python", -1)


def test_inscription_nouvelle():
    i = Inscription.nouvelle("E1", "O1")
    assert i.id is None
    assert i.etudiant_id == "E1"
    assert i.date_inscription
