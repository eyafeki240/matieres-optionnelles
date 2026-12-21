"""US-02 : un test par critère d'acceptation (9 critères).

Chaque test envoie une vraie requête à l'API, branchée sur le vrai Service
et sur les données de test de la story (app/data.py).
Les messages sont vérifiés par mot-clé, pour rester valables si le texte
exact est reformulé.
"""
from datetime import datetime

from fastapi.testclient import TestClient

from app.data import initialiser_repository
from app.main import creer_app
from app.models import Desinscription, Inscription
from app.service import ServiceInscription


def poster(etudiant, option, maintenant, preparer=None):
    """Envoie POST /inscriptions à la date donnée. Retourne (réponse, dépôt)."""
    repository = initialiser_repository()
    if preparer:
        preparer(repository)
    service = ServiceInscription(repository, horloge=lambda: maintenant)
    client = TestClient(creer_app(service))
    reponse = client.post(
        "/inscriptions", json={"etudiant": etudiant, "option": option}
    )
    return reponse, repository


def message(reponse):
    return reponse.json()["message"].lower()


LUNDI_10H = datetime(2027, 1, 18, 10, 0)


def test_critere_1_sami_s_inscrit_a_machine_learning():
    # Sami a 6 crédits ; O1 vaut 3 crédits et a des places libres
    reponse, repository = poster("Sami", "O1", LUNDI_10H)

    assert reponse.status_code == 201
    assert reponse.json()["statut"] == "confirmée"

    sami = repository.trouver_etudiant("Sami")
    total = sami.credits_existants + sum(
        repository.trouver_option(i.option_id).credits
        for i in repository.inscriptions_etudiant("Sami")
    )
    assert total == 9


def test_critere_2_omar_depasse_12_credits():
    reponse, _ = poster("Omar", "O2", LUNDI_10H)

    assert reponse.status_code == 400
    assert "12 crédits" in message(reponse)


def test_critere_3_lina_prerequis_non_satisfait():
    reponse, _ = poster("Lina", "O3", LUNDI_10H)

    assert reponse.status_code == 400
    assert "prérequis" in message(reponse)


def test_critere_4_sami_conflit_de_creneau():
    reponse, _ = poster("Sami", "O4", LUNDI_10H)

    assert reponse.status_code == 400
    texte = message(reponse)
    assert "créneau" in texte or "horaire" in texte


def test_critere_5_option_complete():
    reponse, _ = poster("Sami", "O6", LUNDI_10H)

    assert reponse.status_code == 409
    assert "complète" in message(reponse)


def test_critere_6_places_reservees_au_parcours():
    reponse, _ = poster("Sami", "O5", datetime(2027, 1, 22, 17, 59))

    assert reponse.status_code == 409
    assert "parcours" in message(reponse)


def test_critere_7_place_liberee_compte_encore_24_heures():
    # La place de O7 a été libérée le mardi 19/01 à 10h15
    reponse, _ = poster("Karim", "O7", datetime(2027, 1, 19, 12, 0))

    assert reponse.status_code == 409
    assert "complète" in message(reponse)


def test_critere_8_reinscription_a_une_option_quittee():
    def sami_quitte_o1(repository):
        repository.enregistrer_inscription(
            Inscription("Sami", "O1", datetime(2027, 1, 18, 9, 0))
        )
        repository.enregistrer_desinscription(
            Desinscription("Sami", "O1", datetime(2027, 1, 18, 9, 30))
        )

    reponse, _ = poster("Sami", "O1", LUNDI_10H, preparer=sami_quitte_o1)

    assert reponse.status_code == 400
    assert "quittée" in message(reponse)


def test_critere_9_inscriptions_closes():
    reponse, _ = poster("Sami", "O1", datetime(2027, 2, 5, 18, 1))

    assert reponse.status_code == 400
    texte = message(reponse)
    assert "fermée" in texte or "close" in texte

    
def test_exemple_5_karim_prerequis_10_accepte():
    reponse, repository = poster("Karim", "O3", LUNDI_10H)

    assert reponse.status_code == 201
    assert reponse.json()["statut"] == "confirmée"

    inscriptions = repository.inscriptions_etudiant("Karim")
    assert len(inscriptions) == 1
    assert inscriptions[0].option_id == "O3"