
from dataclasses import dataclass, field
from datetime import date, datetime, time


@dataclass
class Creneau:
    jour: str
    heure_debut: time
    heure_fin: time


@dataclass
class Etudiant:
    id: str
    nom: str
    parcours: str
    redoublant: bool = False
    notes: dict[str, float] = field(default_factory=dict)
    credits_existants: int = 0
    creneaux_existants: list[Creneau] = field(default_factory=list)


@dataclass
class Option:
    id: str
    nom: str
    parcours: str
    credits: int
    capacite: int
    jour: str
    heure_debut: time
    heure_fin: time
    matiere_prerequise: str | None = None


@dataclass
class Inscription:
    etudiant_id: str
    option_id: str
    date_inscription: datetime
    statut: str = "confirmée"


@dataclass
class Desinscription:
    etudiant_id: str
    option_id: str
    date_desinscription: datetime


@dataclass
class DemandeInscription:
    etudiant_id: str
    option_id: str
