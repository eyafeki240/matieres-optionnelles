"""Tests d'intégration des exemples 8, 9, 10, 11, 12, 13, 17 et 18 de US-02.

Chaque test utilise le vrai ServiceInscription, le dépôt de test de la story
et la route POST /inscriptions.
"""
from datetime import datetime

from fastapi.testclient import TestClient

from app.data import initialiser_repository
from app.main import creer_app
from app.service import ServiceInscription


def poster(etudiant: str, option: str, maintenant: datetime):
    """Envoie une demande réelle à l'API et retourne réponse + dépôt."""
    repository = initialiser_repository()
    service = ServiceInscription(
        repository,
        horloge=lambda: maintenant,
    )
    client = TestClient(creer_app(service))
    reponse = client.post(
        "/inscriptions",
        json={"etudiant": etudiant, "option": option},
    )
    return reponse, repository


def test_exemple_8_option_pleine_refusee():
    # O6 compte déjà 30 inscriptions pour une capacité de 30 places.
    reponse, repository = poster(
        "Sami", "O6", datetime(2027, 1, 18, 10, 0)
    )

    assert reponse.status_code == 409
    assert "complète" in reponse.json()["message"].lower()
    assert repository.inscriptions_etudiant("Sami") == []


def test_exemple_9_places_reservees_aux_autres_parcours_refusees():
    # O5 compte 20 inscrits du parcours Networks ; les places non réservées
    # aux autres parcours sont donc épuisées pour Sami (Data) avant 18h.
    reponse, repository = poster(
        "Sami", "O5", datetime(2027, 1, 22, 17, 59)
    )

    assert reponse.status_code == 409
    assert "parcours" in reponse.json()["message"].lower()
    assert repository.inscriptions_etudiant("Sami") == []


def test_exemple_10_toutes_les_places_ouvertes_a_18h():
    # À 18h00 précises, la période de réservation par parcours est terminée.
    reponse, repository = poster(
        "Sami", "O5", datetime(2027, 1, 22, 18, 0)
    )

    assert reponse.status_code == 201
    assert reponse.json()["option"] == "O5"
    assert reponse.json()["statut"] == "confirmée"
    inscriptions = repository.inscriptions_etudiant("Sami")
    assert any(i.option_id == "O5" for i in inscriptions)


def test_exemple_11_etudiant_de_son_parcours_peut_utiliser_les_places_reservees():
    # Nadia appartient au parcours Networks, comme O5. Elle peut donc
    # s'inscrire pendant la période de réservation.
    reponse, repository = poster(
        "Nadia", "O5", datetime(2027, 1, 20, 10, 0)
    )

    assert reponse.status_code == 201
    assert reponse.json()["option"] == "O5"
    assert reponse.json()["statut"] == "confirmée"
    inscriptions = repository.inscriptions_etudiant("Nadia")
    assert any(i.option_id == "O5" for i in inscriptions)


def test_exemple_12_place_liberee_depuis_moins_de_24_heures_refusee():
    # La place de O7 a été libérée le 19/01/2027 à 10h15.
    # À midi, elle reste occupée pendant le délai de 24 heures.
    reponse, repository = poster(
        "Sami", "O7", datetime(2027, 1, 19, 12, 0)
    )

    assert reponse.status_code == 409
    assert "complète" in reponse.json()["message"].lower()
    assert repository.inscriptions_etudiant("Sami") == []


def test_exemple_13_place_disponible_apres_24_heures():
    # Le délai de 24 heures est écoulé depuis 10h15 le 20/01.
    reponse, repository = poster(
        "Sami", "O7", datetime(2027, 1, 20, 10, 16)
    )

    assert reponse.status_code == 201
    assert reponse.json()["option"] == "O7"
    assert reponse.json()["statut"] == "confirmée"
    inscriptions = repository.inscriptions_etudiant("Sami")
    assert any(i.option_id == "O7" for i in inscriptions)


def test_exemple_17_inscription_refusee_a_l_heure_exacte_de_cloture():
    # La clôture est exclusive dans le Service : OUVERTURE <= date < CLOTURE.
    reponse, repository = poster(
        "Sami", "O1", datetime(2027, 2, 5, 18, 0)
    )

    assert reponse.status_code == 400
    assert "fermée" in reponse.json()["message"].lower()
    assert repository.inscriptions_etudiant("Sami") == []


def test_exemple_18_place_disponible_exactement_apres_24_heures():
    # La place libérée le 19/01 à 10h15 redevient disponible le 20/01
    # à 10h15 pile : le délai est écoulé à cet instant précis.
    reponse, repository = poster(
        "Sami", "O7", datetime(2027, 1, 20, 10, 15)
    )

    assert reponse.status_code == 201
    assert reponse.json()["option"] == "O7"
    assert reponse.json()["statut"] == "confirmée"
    inscriptions = repository.inscriptions_etudiant("Sami")
    assert any(i.option_id == "O7" for i in inscriptions)


def test_exemple_1_sami_s_inscrit_a_o1():
    reponse, repository = poster("Sami", "O1", datetime(2027, 1, 18, 10, 0))
    assert reponse.status_code == 201


def test_exemple_2_sami_atteint_12_credits_avec_o2():
    reponse, repository = poster("Sami", "O2", datetime(2027, 1, 18, 10, 0))
    assert reponse.status_code == 201


def test_exemple_3_omar_depasse_12_credits():
    reponse, repository = poster("Omar", "O2", datetime(2027, 1, 18, 10, 0))
    assert reponse.status_code == 400


def test_exemple_4_redoublante_refusee_en_ligne():
    reponse, repository = poster("Rim", "O1", datetime(2027, 1, 18, 10, 0))
    assert reponse.status_code == 400


def test_exemple_5_karim_prerequis_10_accepte():
    reponse, repository = poster("Karim", "O3", datetime(2027, 1, 18, 10, 0))
    assert reponse.status_code == 201


def test_exemple_6_lina_prerequis_999_refuse():
    reponse, repository = poster("Lina", "O3", datetime(2027, 1, 18, 10, 0))
    assert reponse.status_code == 400


def test_exemple_7_conflit_horaire_refuse():
    reponse, repository = poster("Sami", "O4", datetime(2027, 1, 18, 10, 0))
    assert reponse.status_code == 400


def test_exemple_15_inscription_avant_ouverture_refusee():
    reponse, repository = poster("Sami", "O1", datetime(2027, 1, 17, 23, 0))
    assert reponse.status_code == 400


def test_exemple_16_inscription_apres_cloture_refusee():
    reponse, repository = poster("Sami", "O1", datetime(2027, 2, 5, 18, 1))
    assert reponse.status_code == 400

