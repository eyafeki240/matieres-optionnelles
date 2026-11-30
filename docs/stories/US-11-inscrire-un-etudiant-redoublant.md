# US-11 — Inscrire un étudiant redoublant

En tant que secrétaire du département, je veux inscrire un étudiant redoublant à une matière optionnelle afin qu'il puisse compléter ses crédits malgré son statut de redoublant.

**Exigences liées :** `docs/exigences.md` §2 et §4.1 à §4.4 ; `responses.md` n°1 et n°12.

## Critères d'acceptation

- [ ] Étant donné que Rim est une étudiante redoublante de 3e année et que la période d'inscription est ouverte, quand la secrétaire l'inscrit à l'option O1 qui possède des places disponibles et dont elle remplit le prérequis, alors l'inscription est confirmée immédiatement.
- [ ] Étant donné que l'option O6 est complète, quand la secrétaire tente d'y inscrire Rim, alors l'inscription est refusée avec le motif « option complète ».
- [ ] Étant donné que Rim ne possède pas la note minimale de 10/20 exigée pour O3, quand la secrétaire tente de l'inscrire à O3, alors l'inscription est refusée avec le motif « prérequis non satisfait ».

## Questions ouvertes

- Aucune sur les règles métier : le client confirme que la secrétaire inscrit les redoublants en appliquant les mêmes règles que pour les autres étudiants (`responses.md`, réponse n°12).
