# US-05 — Gérer l'offre des options

**En tant que** responsable pédagogique,  
**Je veux** gérer les matières optionnelles proposées aux étudiants,  
**Afin de** garantir une offre adaptée aux besoins pédagogiques.

**Priorité :** Must

## Règles métier
- Seul le responsable pédagogique peut gérer l'offre des options.
- Chaque option doit avoir un identifiant et un nom.
- Chaque option doit être associée à un parcours, un enseignant, une capacité, un nombre de crédits et un créneau horaire.
- Une option peut avoir un prérequis facultatif.
- Les informations obligatoires doivent être définies avant la publication de l'option.
- Une option ne peut pas être publiée sans capacité définie.
- Le responsable pédagogique peut modifier les informations d'une option.
- La capacité d'une option ne peut pas être réduite à une valeur inférieure au nombre d'étudiants déjà inscrits.
- À la clôture des inscriptions, une option ayant moins de 8 étudiants inscrits doit être fermée.

## Critères d'acceptation
1. Le responsable pédagogique peut ajouter une option en renseignant toutes les informations obligatoires.
2. Le responsable pédagogique peut consulter la liste des options proposées et leurs informations.
3. Le responsable pédagogique peut modifier les informations d'une option existante.
4. Le système refuse la création d'une option lorsque des informations obligatoires sont absentes.
5. Le système refuse la réduction de la capacité lorsqu'elle devient inférieure au nombre d'étudiants déjà inscrits.
6. À la clôture des inscriptions, le système ferme automatiquement toute option ayant moins de 8 étudiants inscrits.

## Exemples
- Étant donné un responsable pédagogique authentifié, lorsqu'il ajoute une option avec un identifiant, un nom, un parcours, un enseignant, une capacité, un nombre de crédits et un créneau horaire, alors l'option est enregistrée.
- Étant donné une option existante, lorsque le responsable consulte l'offre, alors l'option et ses informations apparaissent dans la liste.
- Étant donné une option existante, lorsque le responsable modifie ses informations, alors les nouvelles informations sont enregistrées.
- Étant donné un formulaire incomplet, lorsque le responsable tente d'ajouter une option, alors le système refuse l'opération.
- Étant donné une option ayant 15 étudiants inscrits et une capacité de 20 places, lorsque le responsable tente de réduire sa capacité à 14, alors le système refuse la modification.
- Étant donné une option ayant 7 étudiants inscrits à la clôture des inscriptions, lorsque la période d'inscription se termine, alors le système ferme cette option.
- Étant donné une option ayant 8 étudiants inscrits à la clôture des inscriptions, lorsque la période d'inscription se termine, alors cette option n'est pas fermée selon la règle du seuil minimum.
