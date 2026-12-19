
from datetime import datetime

from fastapi.testclient import TestClient

from app.main import creer_app
from app.exceptions import RegleNonRespectee, Conflit


class FauxService:
    def __init__(self, resultat=None, erreur=None):
        self.resultat = resultat
        self.erreur = erreur

    def inscrire(self, demande):
        if self.erreur:
            raise self.erreur
        return self.resultat


def creer_client(service):
    app = creer_app(service)
    return TestClient(app)


def test_inscription_acceptee():
    service = FauxService(resultat={
        "etudiant": "Sami",
        "option": "O1",
        "credits": 3,
        "date": datetime.now().isoformat(),
        "statut": "confirmée"
    })

    client = creer_client(service)

    reponse = client.post(
        "/inscriptions",
        json={"etudiant": "Sami", "option": "O1"}
    )

    assert reponse.status_code == 201
    assert reponse.json()["etudiant"] == "Sami"
    assert reponse.json()["option"] == "O1"


def test_regle_non_respectee():
    service = FauxService(
        erreur=RegleNonRespectee("Étudiant non autorisé")
    )

    client = creer_client(service)

    reponse = client.post(
        "/inscriptions",
        json={"etudiant": "Rim", "option": "O1"}
    )

    assert reponse.status_code == 400
    assert reponse.json()["message"] == "Étudiant non autorisé"


def test_conflit():
    service = FauxService(
        erreur=Conflit("Option complète")
    )

    client = creer_client(service)

    reponse = client.post(
        "/inscriptions",
        json={"etudiant": "Sami", "option": "O1"}
    )

    assert reponse.status_code == 409
    assert reponse.json()["message"] == "Option complète"


def test_demande_incomplete():
    client = creer_client(FauxService())

    reponse = client.post(
        "/inscriptions",
        json={"etudiant": "Sami"}
    )

    assert reponse.status_code == 400
    assert reponse.json()["message"] == (
        "Données de la demande invalides"
    )


def test_contrat_openapi():
    app = creer_app(FauxService())
    schema = app.openapi()

    reponses = schema["paths"]["/inscriptions"]["post"]["responses"]

    assert "201" in reponses
    assert "400" in reponses
    assert "409" in reponses
    assert "422" not in reponses
