# Diagramme de séquence — Consulter les inscrits à ses options (US-12)

L'enseignant communique uniquement avec l'API. Le Service vérifie que l'option appartient bien à l'enseignant, puis demande les inscriptions au Dépôt. L'enseignant dispose uniquement d'un accès en consultation.

```mermaid
sequenceDiagram
    actor E as Enseignant
    participant A as API
    participant S as Service
    participant D as Dépôt

    E->>A: GET /enseignant/options/{optionId}/inscriptions
    A->>S: consulterInscrits(enseignantId, optionId)
    S->>D: lire l'option et son enseignant
    D-->>S: option + enseignant responsable
    S->>S: vérifier que l'option appartient à l'enseignant
    break option appartenant à un autre enseignant
        S-->>A: accès refusé
        A-->>E: 403 + message
    end
    S->>D: lire les inscriptions de l'option
    D-->>S: liste des étudiants inscrits
    S-->>A: liste des inscrits
    A-->>E: 200 + liste des inscrits
```

**Vérification :** 4 lignes de vie ; seul le Service communique avec le Dépôt ; le scénario nominal renvoie 200 ; un enseignant ne peut pas consulter les options d'un collègue.
