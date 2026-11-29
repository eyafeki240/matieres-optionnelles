# Diagramme de séquence — S'inscrire à une option (US-02)

Architecture en couches (ADR-001) : l'étudiant ne parle qu'à l'API, seul le Service lit ou écrit dans le Dépôt.
Les vérifications sans lecture passent en premier (période), puis celles qui lisent l'étudiant et l'option,
puis celles qui lisent les places.

```mermaid
sequenceDiagram
    actor E as Étudiant
    participant A as API
    participant S as Service
    participant D as Dépôt

    E->>A: POST /inscriptions (etudiant, option)
    A->>S: inscrire(demande)
    S->>S: période ouverte ?
    break période fermée
        S-->>A: refus : période
        A-->>E: 400 + message
    end
    S->>D: lire l'étudiant (statut, parcours, notes, inscriptions)
    D-->>S: étudiant
    S->>S: non redoublant ?
    break étudiant redoublant
        S-->>A: refus : redoublant
        A-->>E: 400 + message
    end
    S->>D: lire l'option (parcours, crédits, créneau, prérequis)
    D-->>S: option
    S->>S: prérequis, crédits, créneau, option quittée ?
    break règle non respectée
        S-->>A: refus : règle
        A-->>E: 400 + message
    end
    S->>D: lire les inscrits de l'option (y compris places libérées depuis moins de 24 h)
    D-->>S: inscrits
    S->>S: place disponible, quota du parcours, pas déjà inscrit ?
    break option sans place pour cette demande
        S-->>A: refus : conflit
        A-->>E: 409 + message
    end
    S->>D: enregistrer l'inscription
    D-->>S: inscription
    S-->>A: inscription créée
    A-->>E: 201 + inscription
```

**Vérification :** 4 lignes de vie, 4 cadres `break` (400, 400, 400, 409), une seule réponse 201, aucune flèche entre l'étudiant et le Dépôt.
