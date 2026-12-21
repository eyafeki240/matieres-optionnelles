"""Couche de persistance SQLite."""
import sqlite3
from pathlib import Path
from typing import Optional

from app.modeles import Etudiant, Option, Inscription


class Depot:
    def __init__(self, chemin="inscriptions.db"):
        self.chemin = str(chemin)
        if self.chemin != ":memory:":
            Path(self.chemin).parent.mkdir(parents=True, exist_ok=True)
        self._initialiser()

    def _connexion(self):
        connexion = sqlite3.connect(self.chemin)
        connexion.row_factory = sqlite3.Row
        return connexion

    def _initialiser(self):
        with self._connexion() as conn:
            conn.executescript("""
                PRAGMA foreign_keys = ON;
                CREATE TABLE IF NOT EXISTS etudiants (
                    id TEXT PRIMARY KEY,
                    nom TEXT NOT NULL,
                    prenom TEXT NOT NULL,
                    parcours TEXT NOT NULL
                );
                CREATE TABLE IF NOT EXISTS options (
                    id TEXT PRIMARY KEY,
                    nom TEXT NOT NULL,
                    capacite INTEGER NOT NULL CHECK(capacite >= 0),
                    parcours TEXT
                );
                CREATE TABLE IF NOT EXISTS inscriptions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    etudiant_id TEXT NOT NULL REFERENCES etudiants(id) ON DELETE CASCADE,
                    option_id TEXT NOT NULL REFERENCES options(id) ON DELETE CASCADE,
                    date_inscription TEXT NOT NULL,
                    UNIQUE(etudiant_id, option_id)
                );
            """)

    def ajouter_etudiant(self, etudiant: Etudiant):
        with self._connexion() as conn:
            conn.execute(
                "INSERT INTO etudiants(id, nom, prenom, parcours) VALUES (?, ?, ?, ?)",
                (etudiant.id, etudiant.nom, etudiant.prenom, etudiant.parcours),
            )

    def obtenir_etudiant(self, etudiant_id: str) -> Optional[Etudiant]:
        with self._connexion() as conn:
            row = conn.execute("SELECT * FROM etudiants WHERE id = ?", (etudiant_id,)).fetchone()
        return Etudiant(**dict(row)) if row else None

    def ajouter_option(self, option: Option):
        with self._connexion() as conn:
            conn.execute(
                "INSERT INTO options(id, nom, capacite, parcours) VALUES (?, ?, ?, ?)",
                (option.id, option.nom, option.capacite, option.parcours),
            )

    def obtenir_option(self, option_id: str) -> Optional[Option]:
        with self._connexion() as conn:
            row = conn.execute("SELECT * FROM options WHERE id = ?", (option_id,)).fetchone()
        return Option(**dict(row)) if row else None

    def inscrire(self, inscription: Inscription) -> int:
        """Enregistre une inscription si les références existent et si elle n'est pas en double."""
        with self._connexion() as conn:
            curseur = conn.execute(
                """INSERT INTO inscriptions(etudiant_id, option_id, date_inscription)
                   VALUES (?, ?, ?)""",
                (inscription.etudiant_id, inscription.option_id, inscription.date_inscription),
            )
            return int(curseur.lastrowid)

    def lister_inscriptions(self, option_id: Optional[str] = None):
        with self._connexion() as conn:
            if option_id:
                rows = conn.execute(
                    "SELECT * FROM inscriptions WHERE option_id = ? ORDER BY id", (option_id,)
                ).fetchall()
            else:
                rows = conn.execute("SELECT * FROM inscriptions ORDER BY id").fetchall()
        return [Inscription(**dict(row)) for row in rows]

    def supprimer_inscription(self, inscription_id: int) -> bool:
        with self._connexion() as conn:
            curseur = conn.execute("DELETE FROM inscriptions WHERE id = ?", (inscription_id,))
            return curseur.rowcount > 0
