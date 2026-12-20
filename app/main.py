
from datetime import datetime
from typing import Literal

from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from fastapi.openapi.utils import get_openapi
from fastapi.responses import JSONResponse
from pydantic import BaseModel

from app.exceptions import RegleNonRespectee, Conflit
from app.service import ServiceInscription
from app.data import initialiser_repository


# -----------------------------
# 1. Modèles de l'API
# -----------------------------

class DemandeInscription(BaseModel):
    etudiant: str
    option: str


class InscriptionResponse(BaseModel):
    etudiant: str
    option: str
    credits: int
    date: datetime
    statut: Literal["confirmée"]


class Erreur(BaseModel):
    message: str


# -----------------------------
# 2. Création de l'application
# -----------------------------

def creer_app(service):
    app = FastAPI(
        title="Inscription aux matières optionnelles",
        version="1.1.0"
    )

    # Gestion des données invalides
    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(request, exc):
        return JSONResponse(
            status_code=400,
            content={
                "message": "Données de la demande invalides"
            }
        )

    # -----------------------------
    # POST /inscriptions
    # -----------------------------

    @app.post(
        "/inscriptions",
        status_code=201,
        response_model=InscriptionResponse,
        responses={
            400: {"model": Erreur},
            409: {"model": Erreur}
        }
    )
    def inscrire(demande: DemandeInscription):
        try:
            resultat = service.inscrire(demande)
            return resultat

        except RegleNonRespectee as erreur:
            return JSONResponse(
                status_code=400,
                content={"message": str(erreur)}
            )

        except Conflit as erreur:
            return JSONResponse(
                status_code=409,
                content={"message": str(erreur)}
            )

    # -----------------------------
    # Personnalisation OpenAPI
    # -----------------------------

    def personnaliser_openapi():
        if app.openapi_schema:
            return app.openapi_schema

        schema = get_openapi(
            title=app.title,
            version=app.version,
            routes=app.routes
        )

        schema["paths"]["/inscriptions"]["post"]["responses"].pop(
            "422", None
        )

        app.openapi_schema = schema
        return app.openapi_schema

    app.openapi = personnaliser_openapi

    return app


# -----------------------------
# 3. Initialisation des données
# -----------------------------

repository = initialiser_repository()

service = ServiceInscription(repository)

app = creer_app(service)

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