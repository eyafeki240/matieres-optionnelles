# US-06 — Suivre les inscriptions

**En tant que** responsable pédagogique,  
**Je veux** suivre les inscriptions aux matières optionnelles,  
**Afin de** contrôler le remplissage des options et de suivre la situation des étudiants.

**Priorité :** Must

## Règles métier
- Seul le responsable pédagogique peut consulter les statistiques globales des inscriptions.
- Le système doit afficher le nombre d'étudiants inscrits pour chaque option.
- Le système doit calculer le taux de remplissage de chaque option.
- Le système doit afficher le nombre de désinscriptions pour chaque option.
- Le système doit identifier les options ayant atteint leur capacité maximale.
- Le système doit permettre de connaître le nombre d'étudiants du département ayant moins de 9 crédits optionnels.

## Critères d'acceptation
1. Le responsable pédagogique peut consulter le nombre d'étudiants inscrits dans chaque option.
2. Le responsable pédagogique peut consulter le taux de remplissage de chaque option.
3. Le responsable pédagogique peut consulter le nombre de désinscriptions par option.
4. Le système signale les options ayant atteint leur capacité maximale.
5. Le responsable pédagogique peut consulter le nombre d'étudiants ayant moins de 9 crédits optionnels dans le département.
6. Un utilisateur non autorisé ne peut pas consulter les statistiques globales.

## Exemples
- Étant donné un responsable pédagogique authentifié, lorsqu'il consulte les statistiques, alors le système affiche le nombre d'étudiants inscrits pour chaque option.
- Étant donné une option ayant une capacité de 30 places et 15 étudiants inscrits, lorsque le responsable consulte son taux de remplissage, alors le système affiche 50 %.
- Étant donné une option ayant enregistré 4 désinscriptions, lorsque le responsable consulte les statistiques, alors le système affiche 4 désinscriptions.
- Étant donné une option ayant atteint sa capacité maximale, lorsque le responsable consulte les inscriptions, alors cette option est signalée comme complète.
- Étant donné les inscriptions des étudiants du département, lorsque le responsable consulte la situation des crédits, alors le système affiche le nombre d'étudiants ayant moins de 9 crédits optionnels.
- Étant donné un utilisateur qui n'est pas responsable pédagogique, lorsqu'il tente d'accéder aux statistiques globales, alors le système refuse l'accès.
