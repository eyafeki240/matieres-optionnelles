# US-08 — Vérifier les places disponibles et les réservations par parcours

**En tant que** étudiant de 3e année,  
**Je veux** que le système vérifie les places disponibles et les réservations par parcours,  
**Afin de** respecter la capacité de chaque option et les quotas temporaires.

**Exigences liées :** `docs/exigences.md` §4.2 et §4.3.

**Priorité :** Must

## Règles métier
- Une inscription est possible uniquement si une place est disponible.
- Les places sont attribuées selon le principe « premier arrivé, premier servi ».
- Il n'existe pas de liste d'attente.
- Jusqu'au 22 janvier 2027 à 18h00, les 10 dernières places de chaque option sont réservées aux étudiants de son parcours.
- Avant cette échéance, une option de 30 places ne peut accueillir plus de 20 étudiants des autres parcours.
- À partir du 22 janvier 2027 à 18h00, toutes les places deviennent accessibles à tous les parcours.
- Une place libérée reste occupée pendant 24 heures.

## Critères d'acceptation
- [ ] Étant donné qu'une option possède 30 places et compte déjà 30 inscrits, quand un étudiant demande une inscription, alors le système refuse avec le motif « option complète ».
- [ ] Étant donné qu'une option de 30 places compte déjà 20 étudiants d'autres parcours avant le 22 janvier à 18h00, quand un autre étudiant hors parcours demande une inscription, alors le système refuse cette demande.
- [ ] Étant donné qu'un étudiant appartient au parcours de l'option et qu'une place réservée est disponible, quand il demande son inscription, alors la demande peut être acceptée si les autres règles sont respectées.
- [ ] Étant donné que nous sommes le 22 janvier 2027 à 18h00, quand un étudiant d'un autre parcours demande une place disponible, alors les places réservées deviennent accessibles à tous.
- [ ] Étant donné qu'aucune place n'est disponible, quand un étudiant demande une inscription, alors aucune liste d'attente n'est créée.

## Exemples
| Cas | Situation | Résultat attendu |
|---|---|---|
| 1 | 30 inscrits pour 30 places | Refus : option complète |
| 2 | Quota des autres parcours atteint avant échéance | Refus |
| 3 | Étudiant du parcours de l'option, place réservée disponible | Demande autorisée sous réserve des autres règles |
| 4 | 22/01/2027 à 18h00, place disponible | Tous les parcours peuvent candidater |
| 5 | Option complète | Refus, sans liste d'attente |

## Questions ouvertes
- Aucune sur les règles de quota et de capacité décrites dans `exigences.md`. Le calcul doit tenir compte du délai de 24 heures défini en §4.4.
