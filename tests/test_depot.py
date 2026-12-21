import pytest
from app.modeles import Inscription


def test_ajouter_et_retrouver_etudiant(depot, etudiant):
    resultat = depot.obtenir_etudiant(etudiant.id)
    assert resultat == etudiant


def test_ajouter_et_retrouver_option(depot, option):
    assert depot.obtenir_option(option.id) == option


def test_enregistrer_inscription(depot, etudiant, option):
    inscription = Inscription.nouvelle(etudiant.id, option.id)
    nouvel_id = depot.inscrire(inscription)
    liste = depot.lister_inscriptions(option.id)
    assert nouvel_id > 0
    assert len(liste) == 1
    assert liste[0].etudiant_id == etudiant.id


def test_refuser_inscription_en_double(depot, etudiant, option):
    inscription = Inscription.nouvelle(etudiant.id, option.id)
    depot.inscrire(inscription)
    with pytest.raises(Exception):
        depot.inscrire(inscription)


def test_supprimer_inscription(depot, etudiant, option):
    identifiant = depot.inscrire(Inscription.nouvelle(etudiant.id, option.id))
    assert depot.supprimer_inscription(identifiant) is True
    assert depot.lister_inscriptions(option.id) == []
