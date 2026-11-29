# US-03 — Se désinscrire d'une option

En tant qu'étudiant de 3e année non redoublant, je veux me désinscrire d'une option
afin de changer d'option avant la clôture des inscriptions.

**Exigences liées :** exigences.md §4.1 (clôture), §4.4 (désinscription, 24 heures, pas de réinscription) ;
responses.md n°3, 11, 14

## Critères d'acceptation

- [ ] Étant donné que Sami est inscrit à « Machine Learning » (3 crédits) et à « Web avancé » (6 crédits),
  quand il se désinscrit de « Machine Learning » le mercredi 20 janvier 2027 à 10h00,
  alors la désinscription est confirmée et son total passe de 9 à 6 crédits.
- [ ] Étant donné que Sami s'est désinscrit de « Gestion de projet » le mardi 19 janvier 2027 à 10h15,
  quand on consulte les places de cette option le mardi 19 janvier à 12h00,
  alors la place libérée compte encore comme occupée.
- [ ] Étant donné que les inscriptions sont closes le vendredi 5 février 2027 à 18h00,
  quand Sami se désinscrit le vendredi 5 février à 18h01, alors la désinscription est refusée
  avec le motif « inscriptions closes ».

## Questions ouvertes

- Désinscription à 18h00 pile le vendredi 5 février : même question que US-02 ligne 17.
  Hypothèse : refusée (les inscriptions et désinscriptions ferment à 18h00 précises).
