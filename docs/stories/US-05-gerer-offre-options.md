# US-05 — Gérer l'offre des options

**En tant que** responsable pédagogique,  
**Je veux** gérer les matières optionnelles proposées aux étudiants,  
**Afin de** garantir une offre adaptée aux besoins pédagogiques.

**Priorité :** Must

## Règles métier
- Seul le responsable pédagogique peut gérer l'offre des options.
- Chaque option doit avoir un identifiant et un nom.
- Les informations d'une option doivent être définies avant sa publication.
- Une option ne peut pas être proposée sans capacité définie.

## Critères d'acceptation
1. Le responsable pédagogique peut ajouter une option.
2. Le responsable pédagogique peut consulter les options proposées.
3. Le responsable pédagogique peut modifier les informations d'une option.
4. Le système refuse l'ajout d'une option sans informations obligatoires.

## Exemples
- Étant donné un responsable pédagogique authentifié, lorsqu'il ajoute une option avec les informations obligatoires, alors l'option est enregistrée.
- Étant donné une option existante, lorsque le responsable consulte l'offre, alors l'option apparaît dans la liste.
- Étant donné une option existante, lorsque le responsable modifie ses informations, alors les nouvelles informations sont enregistrées.
- Étant donné un formulaire incomplet, lorsque le responsable tente d'ajouter une option, alors le système refuse l'opération.
