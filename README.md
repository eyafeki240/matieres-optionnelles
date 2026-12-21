# Gestion des inscriptions aux matières optionnelles

## Présentation du projet

Ce projet consiste à concevoir une plateforme de gestion des inscriptions aux matières optionnelles destinée aux étudiants de troisième année.

La plateforme permet de consulter les matières disponibles, de s'y inscrire et de gérer les inscriptions selon les règles pédagogiques de l'établissement.

## Acteurs du système

- **Étudiant :** consulte les matières, s'inscrit et annule une inscription selon les règles.
- **Secrétaire :** inscrit les étudiants redoublants.
- **Responsable pédagogique :** gère l'offre des matières, les capacités et les inscriptions exceptionnelles.
- **Enseignant :** consulte la liste des étudiants inscrits à ses matières.

## Organisation du dépôt

```text
matieres-optionnelles/
├── README.md
├── docs/
│   ├── stories/
│   ├── modeles/
│   └── api/
├── tp/
├── app/
├── tests/
└── .github/
    └── workflows/
```

## Technologies

- Python
- API REST
- Git et GitHub
- GitHub Actions
- Tests automatisés avec pytest

## Tests

Pour installer les dépendances :

```bash
pip install -r requirements.txt
```

Pour exécuter les tests :

```bash
pytest -v
```

## Workflow de contribution

Les corrections des TP1 à TP4 sont réalisées sur la branche `correction-tp1-tp4`. Les modifications sont proposées dans une Pull Request vers `main`, puis soumises à la validation du professeur.
