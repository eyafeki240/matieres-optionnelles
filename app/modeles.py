"""Modèles du domaine pour l'inscription aux matières optionnelles."""
from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Etudiant:
    id: str
    nom: str
    prenom: str
    parcours: str

    def __post_init__(self):
        for champ in ("id", "nom", "prenom", "parcours"):
            if not getattr(self, champ) or not str(getattr(self, champ)).strip():
                raise ValueError(f"Le champ {champ} est obligatoire.")


@dataclass
class Option:
    id: str
    nom: str
    capacite: int
    parcours: Optional[str] = None

    def __post_init__(self):
        if not self.id or not self.nom:
            raise ValueError("L'identifiant et le nom de l'option sont obligatoires.")
        if not isinstance(self.capacite, int) or self.capacite < 0:
            raise ValueError("La capacité doit être un entier positif ou nul.")


@dataclass
class Inscription:
    id: Optional[int]
    etudiant_id: str
    option_id: str
    date_inscription: str

    @classmethod
    def nouvelle(cls, etudiant_id: str, option_id: str):
        return cls(
            id=None,
            etudiant_id=etudiant_id,
            option_id=option_id,
            date_inscription=datetime.now().isoformat(timespec="seconds"),
        )
