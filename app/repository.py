from app.models import (
    Etudiant,
    Option,
    Inscription,
    Desinscription,
)


class Repository:
    def __init__(self):
        self.etudiants: dict[str, Etudiant] = {}
        self.options: dict[str, Option] = {}
        self.inscriptions: list[Inscription] = []
        self.desinscriptions: list[Desinscription] = []

    # Gestion des étudiants
    def ajouter_etudiant(self, etudiant: Etudiant):
        self.etudiants[etudiant.id] = etudiant

    def trouver_etudiant(self, etudiant_id: str):
        return self.etudiants.get(etudiant_id)

    # Gestion des options
    def ajouter_option(self, option: Option):
        self.options[option.id] = option

    def trouver_option(self, option_id: str):
        return self.options.get(option_id)

    # Consultation des inscriptions actives
    def inscriptions_etudiant(self, etudiant_id: str):
        return [
            inscription
            for inscription in self.inscriptions
            if inscription.etudiant_id == etudiant_id
        ]

    def inscriptions_option(self, option_id: str):
        return [
            inscription
            for inscription in self.inscriptions
            if inscription.option_id == option_id
        ]

    # Historique des désinscriptions
    def desinscriptions_etudiant(self, etudiant_id: str):
        return [
            desinscription
            for desinscription in self.desinscriptions
            if desinscription.etudiant_id == etudiant_id
        ]

    def desinscriptions_option(self, option_id: str):
        return [
            desinscription
            for desinscription in self.desinscriptions
            if desinscription.option_id == option_id
        ]

    # Enregistrement d'une inscription
    def enregistrer_inscription(self, inscription: Inscription):
        self.inscriptions.append(inscription)

    # Désinscription : retrait de l'inscription active
    # et conservation de son historique
    def enregistrer_desinscription(self, desinscription: Desinscription):
        self.inscriptions = [
            inscription
            for inscription in self.inscriptions
            if not (
                inscription.etudiant_id == desinscription.etudiant_id
                and inscription.option_id == desinscription.option_id
            )
        ]

        self.desinscriptions.append(desinscription)