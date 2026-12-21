
from datetime import datetime, timedelta

from app.models import Inscription
from app.exceptions import RegleNonRespectee, Conflit


class ServiceInscription:
    OUVERTURE = datetime(2027, 1, 18, 9, 0)
    CLOTURE = datetime(2027, 2, 5, 18, 0)

    FIN_PLACES_RESERVEES = datetime(2027, 1, 22, 18, 0)
    NOMBRE_PLACES_RESERVEES = 10
    DELAI_LIBERATION = timedelta(hours=24)

    MAX_CREDITS = 12

    def __init__(self, repository, horloge=None):
        self.repository = repository
        self.horloge = horloge or datetime.now

    def inscrire(self, demande):
        maintenant = self.horloge()

        # 1. Vérifier la période d'inscription
        if not (self.OUVERTURE <= maintenant < self.CLOTURE):
            raise RegleNonRespectee(
                "La période d'inscription est fermée."
            )

        # 2. Récupérer l'étudiant
        etudiant = self.repository.trouver_etudiant(
            demande.etudiant
        )

        if etudiant is None:
            raise RegleNonRespectee("Étudiant introuvable.")

        # 3. Vérifier que l'étudiant n'est pas redoublant
        if etudiant.redoublant:
            raise RegleNonRespectee(
                "Les étudiants redoublants ne peuvent pas s'inscrire en ligne."
            )

        # 4. Récupérer l'option
        option = self.repository.trouver_option(
            demande.option
        )

        if option is None:
            raise RegleNonRespectee("Option introuvable.")

        # 5. Vérifier le prérequis
        if option.matiere_prerequise:
            note = etudiant.notes.get(
                option.matiere_prerequise, 0
            )

            if note < 10:
                raise RegleNonRespectee(
                    "Le prérequis n'est pas validé."
                )

        # Récupérer les inscriptions actuelles de l'étudiant
        inscriptions_etudiant = (
            self.repository.inscriptions_etudiant(etudiant.id)
        )

        # 6. Vérifier si l'étudiant est déjà inscrit
        deja_inscrit = any(
            i.option_id == option.id
            for i in inscriptions_etudiant
        )

        if deja_inscrit:
            raise Conflit(
                "L'étudiant est déjà inscrit à cette option."
            )

        # 7. Vérifier le nombre maximal de crédits
        credits_actuels = etudiant.credits_existants + sum(
            self.repository.trouver_option(i.option_id).credits
            for i in inscriptions_etudiant
        )

        if credits_actuels + option.credits > self.MAX_CREDITS:
            raise RegleNonRespectee(
                "Le maximum de 12 crédits serait dépassé."
            )

        # 8. Vérifier les conflits d'horaires
        creneaux = list(etudiant.creneaux_existants)

        for inscription in inscriptions_etudiant:
            option_existante = self.repository.trouver_option(
                inscription.option_id
            )

            creneaux.append(option_existante)

        for creneau in creneaux:
            if creneau.jour == option.jour:
                chevauchement = (
                    option.heure_debut < creneau.heure_fin
                    and creneau.heure_debut < option.heure_fin
                )

                if chevauchement:
                    raise RegleNonRespectee(
                        "Un conflit d'horaire a été détecté."
                    )

        # 9. Interdire une réinscription après désinscription
        historique = self.repository.desinscriptions_etudiant(
            etudiant.id
        )

        deja_quittee = any(
            d.option_id == option.id
            for d in historique
        )

        if deja_quittee:
            raise RegleNonRespectee(
                "Vous ne pouvez pas vous réinscrire à une option quittée."
            )

        # 10. Calculer les places occupées
        inscriptions_option = self.repository.inscriptions_option(
            option.id
        )

        inscriptions_recentes = [
            d
            for d in self.repository.desinscriptions_option(option.id)
            if maintenant < d.date_desinscription + self.DELAI_LIBERATION
        ]

        places_occupees = (
            len(inscriptions_option) + len(inscriptions_recentes)
        )

        if places_occupees >= option.capacite:
            raise Conflit("Cette option est complète.")

        # 11. Vérifier les places réservées par parcours
        if maintenant < self.FIN_PLACES_RESERVEES:
            places_occupees_autres_parcours = 0

            for inscription in inscriptions_option:
                autre_etudiant = self.repository.trouver_etudiant(
                    inscription.etudiant_id
                )

                if autre_etudiant.parcours != etudiant.parcours:
                    places_occupees_autres_parcours += 1

            for desinscription in inscriptions_recentes:
                ancien_etudiant = self.repository.trouver_etudiant(
                    desinscription.etudiant_id
                )

                if ancien_etudiant.parcours != etudiant.parcours:
                    places_occupees_autres_parcours += 1

            places_non_reservees = (
                option.capacite - self.NOMBRE_PLACES_RESERVEES
            )

            if (
                etudiant.parcours != option.parcours
                and places_occupees_autres_parcours >= places_non_reservees
            ):
                raise Conflit(
                    "Les places disponibles pour les autres parcours sont épuisées."
                )

        # 12. Enregistrer l'inscription
        nouvelle_inscription = Inscription(
            etudiant_id=etudiant.id,
            option_id=option.id,
            date_inscription=maintenant
        )

        self.repository.enregistrer_inscription(
            nouvelle_inscription
        )

        return {
            "etudiant": etudiant.id,
            "option": option.id,
            "credits": option.credits,
            "date": maintenant,
            "statut": "confirmée"
        }
