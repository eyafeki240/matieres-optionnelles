import pytest
from app.depot import Depot
from app.modeles import Etudiant, Option


@pytest.fixture
def depot(tmp_path):
    return Depot(tmp_path / "test.sqlite")


@pytest.fixture
def etudiant(depot):
    objet = Etudiant("E001", "Ben Ali", "Amine", "BIS")
    depot.ajouter_etudiant(objet)
    return objet


@pytest.fixture
def option(depot):
    objet = Option("OPT01", "Développement web", 30, "BIS")
    depot.ajouter_option(objet)
    return objet
