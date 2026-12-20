import pytest
from app.models import Inscription
from datetime import datetime

from fastapi.testclient import TestClient

from app.main import creer_app
from app.exceptions import RegleNonRespectee, Conflit
from app.data import initialiser_repository
from app.service import ServiceInscription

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

def test_integration_inscription_sami_o1():
    repository = initialiser_repository()

    service = ServiceInscription(
        repository,
        horloge=lambda: datetime(2027, 1, 18, 9, 0)
    )

    client = creer_client(service)

    reponse = client.post(
        "/inscriptions",
        json={"etudiant": "Sami", "option": "O1"}
    )

    assert reponse.status_code == 201

    resultat = reponse.json()

    assert resultat["etudiant"] == "Sami"
    assert resultat["option"] == "O1"
    assert resultat["credits"] == 3
    assert resultat["statut"] == "confirmée"

    inscriptions = repository.inscriptions_etudiant("Sami")

    assert len(inscriptions) == 1
    assert inscriptions[0].option_id == "O1"

def test_integration_etudiant_redoublant():
    repository = initialiser_repository()

    service = ServiceInscription(
        repository,
        horloge=lambda: datetime(2027, 1, 18, 9, 0)
    )

    client = creer_client(service)

    reponse = client.post(
        "/inscriptions",
        json={"etudiant": "Rim", "option": "O1"}
    )

    assert reponse.status_code == 400
    assert "redoublants" in reponse.json()["message"]

def test_integration_option_complete():
    repository = initialiser_repository()

    service = ServiceInscription(
        repository,
        horloge=lambda: datetime(2027, 1, 18, 9, 0)
    )

    client = creer_client(service)

    reponse = client.post(
        "/inscriptions",
        json={"etudiant": "Karim", "option": "O6"}
    )

    assert reponse.status_code == 409
    assert reponse.json()["message"] == "Cette option est complète."
@pytest.mark.xfail(reason="En attente : Eya doit mettre 'déjà inscrit' avant les créneaux dans service.py")
def test_integration_deja_inscrit_409():
    repository = initialiser_repository()
    repository.enregistrer_inscription(
        Inscription("Sami", "O1", datetime(2027, 1, 18, 9, 30))
    )
    service = ServiceInscription(repository, horloge=lambda: datetime(2027, 1, 18, 10, 0))
    r = creer_client(service).post("/inscriptions", json={"etudiant": "Sami", "option": "O1"})
    assert r.status_code == 409



def creer_client_reel(maintenant):
    service = ServiceInscription(
        initialiser_repository(), horloge=lambda: maintenant
    )
    return creer_client(service)


def test_integration_periode_fermee_400():
    client = creer_client_reel(datetime(2027, 1, 17, 23, 0))
    r = client.post("/inscriptions", json={"etudiant": "Sami", "option": "O1"})
    assert r.status_code == 400


def test_integration_place_liberee_moins_de_24h_409():
    client = creer_client_reel(datetime(2027, 1, 19, 12, 0))
    r = client.post("/inscriptions", json={"etudiant": "Sami", "option": "O7"})
    assert r.status_code == 409


def test_integration_places_ouvertes_a_18h_201():
    client = creer_client_reel(datetime(2027, 1, 22, 18, 0))
    r = client.post("/inscriptions", json={"etudiant": "Sami", "option": "O5"})
    assert r.status_code == 201