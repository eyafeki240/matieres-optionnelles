# US-06 — Suivre les inscriptions

**En tant que** responsable pédagogique,  
**Je veux** suivre les inscriptions aux matières optionnelles,  
**Afin de** contrôler la répartition des étudiants et le remplissage des options.

**Priorité :** Must

## Règles métier
- Seul le responsable pédagogique peut consulter les statistiques globales.
- Le système affiche le nombre d'inscrits par option.
- Le système affiche le taux de remplissage de chaque option.
- Le système permet de suivre les désinscriptions.

## Critères d'acceptation
1. Le responsable pédagogique peut consulter le nombre d'inscrits par option.
2. Le système affiche le taux de remplissage.
3. Le système affiche le nombre de désinscriptions.
4. Le système affiche les options ayant atteint leur capacité.

## Exemples
- Étant donné plusieurs inscriptions, lorsque le responsable consulte les statistiques, alors le nombre d'inscrits par option est affiché.
- Étant donné une option de capacité 20 avec 10 inscrits, lorsque le taux de remplissage est calculé, alors le résultat est 50 %.
- Étant donné des désinscriptions enregistrées, lorsque le responsable consulte les statistiques, alors leur nombre est affiché.
- Étant donné une option complète, lorsque les statistiques sont consultées, alors l'option est signalée comme complète.
