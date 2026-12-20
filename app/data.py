
from datetime import datetime, time

from app.models import (
    Etudiant,
    Option,
    Inscription,
    Desinscription,
    Creneau,
)
from app.repository import Repository


def initialiser_repository():
    repository = Repository()

    # -----------------------------
    # 1. Les étudiants de test
    # -----------------------------

    etudiants = [
        Etudiant(
            id="Sami",
            nom="Sami",
            parcours="Data",
            notes={"Bases de données": 12.00},
            credits_existants=6,
            creneaux_existants=[
                Creneau(
                    jour="Jeudi",
                    heure_debut=time(8, 0),
                    heure_fin=time(10, 0),
                )
            ],
        ),
        Etudiant(
            id="Omar",
            nom="Omar",
            parcours="Data",
            credits_existants=9,
        ),
        Etudiant(
            id="Karim",
            nom="Karim",
            parcours="Data",
            notes={"Bases de données": 10.00},
        ),
        Etudiant(
            id="Lina",
            nom="Lina",
            parcours="Data",
            notes={"Bases de données": 9.99},
        ),
        Etudiant(
            id="Nadia",
            nom="Nadia",
            parcours="Networks",
        ),
        Etudiant(
            id="Rim",
            nom="Rim",
            parcours="Data",
            redoublant=True,
        ),
    ]

    for etudiant in etudiants:
        repository.ajouter_etudiant(etudiant)

    # -----------------------------
    # 2. Les options
    # -----------------------------

    options = [
        Option(
            id="O1",
            nom="Machine Learning",
            parcours="Data",
            credits=3,
            capacite=30,
            jour="Lundi",
            heure_debut=time(10, 0),
            heure_fin=time(12, 0),
        ),
        Option(
            id="O2",
            nom="Cloud",
            parcours="Data",
            credits=6,
            capacite=30,
            jour="Mardi",
            heure_debut=time(14, 0),
            heure_fin=time(16, 0),
        ),
        Option(
            id="O3",
            nom="Big Data",
            parcours="Data",
            credits=3,
            capacite=30,
            jour="Mercredi",
            heure_debut=time(10, 0),
            heure_fin=time(12, 0),
            matiere_prerequise="Bases de données",
        ),
        Option(
            id="O4",
            nom="Cryptographie",
            parcours="Data",
            credits=3,
            capacite=30,
            jour="Jeudi",
            heure_debut=time(8, 0),
            heure_fin=time(10, 0),
        ),
        Option(
            id="O5",
            nom="Sécurité réseau",
            parcours="Networks",
            credits=3,
            capacite=30,
            jour="Vendredi",
            heure_debut=time(10, 0),
            heure_fin=time(12, 0),
        ),
        Option(
            id="O6",
            nom="Statistiques",
            parcours="Data",
            credits=3,
            capacite=30,
            jour="Lundi",
            heure_debut=time(14, 0),
            heure_fin=time(16, 0),
        ),
        Option(
            id="O7",
            nom="Gestion de projet",
            parcours="Data",
            credits=3,
            capacite=30,
            jour="Vendredi",
            heure_debut=time(14, 0),
            heure_fin=time(16, 0),
        ),
    ]

    for option in options:
        repository.ajouter_option(option)

    # -----------------------------
    # 3. Inscriptions déjà existantes
    # -----------------------------

    # O1 : 12 étudiants
    # O2 : 12 étudiants
    # O3 : 12 étudiants
    # O4 : 12 étudiants
    # O5 : 20 étudiants
    # O6 : 30 étudiants (option complète)
    # O7 : 29 étudiants actifs

    effectifs = {
        "O1": 12,
        "O2": 12,
        "O3": 12,
        "O4": 12,
        "O5": 20,
        "O6": 30,
        "O7": 29,
    }

    parcours_par_option = {
        "O1": "Data",
        "O2": "Data",
        "O3": "Data",
        "O4": "Data",
        "O5": "Networks",
        "O6": "Data",
        "O7": "Data",
    }

    for option_id, nombre in effectifs.items():
        for numero in range(1, nombre + 1):
            etudiant_id = f"Inscrit_{option_id}_{numero}"

            repository.ajouter_etudiant(
                Etudiant(
                    id=etudiant_id,
                    nom=etudiant_id,
                    parcours=parcours_par_option[option_id],
                )
            )

            repository.enregistrer_inscription(
                Inscription(
                    etudiant_id=etudiant_id,
                    option_id=option_id,
                    date_inscription=datetime(2027, 1, 18, 9, 0),
                )
            )

    # -----------------------------
    # 4. Une place libérée pour O7
    # -----------------------------

    ancien_etudiant_id = "Ancien_O7"

    repository.ajouter_etudiant(
        Etudiant(
            id=ancien_etudiant_id,
            nom=ancien_etudiant_id,
            parcours="Data",
        )
    )

    repository.enregistrer_desinscription(
        Desinscription(
            etudiant_id=ancien_etudiant_id,
            option_id="O7",
            date_desinscription=datetime(2027, 1, 19, 10, 15),
        )
    )

    return repository

