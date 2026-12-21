# US-10 — Garantir l'équité des inscriptions

**En tant que** responsable pédagogique,  
**Je veux** que les règles de réservation et de libération des places soient appliquées de manière identique à tous les étudiants,  
**Afin de** garantir une répartition équitable des places entre les parcours.

**Exigences liées :** `docs/exigences.md` §4.3 et §4.4.

**Priorité :** Could

## Règles métier
- Les places sont attribuées selon le principe « premier arrivé, premier servi ».
- Jusqu'au 22 janvier 2027 à 18h00, les 10 dernières places de chaque option sont réservées aux étudiants du parcours de l'option.
- À partir du 22 janvier 2027 à 18h00, toutes les places deviennent accessibles à tous les parcours.
- Une place libérée ne redevient disponible qu'après 24 heures.
- Aucune liste d'attente ni échange de places n'est prévu.

## Critères d'acceptation
- [ ] Étant donné que la période de réservation par parcours est encore active, quand un étudiant d'un autre parcours demande une place au-delà du quota autorisé, alors le système refuse cette demande.
- [ ] Étant donné que le 22 janvier 2027 atteint 18h00, quand un étudiant d'un autre parcours demande une place disponible, alors il est soumis aux mêmes conditions de capacité que les autres parcours.
- [ ] Étant donné qu'une place vient d'être libérée, quand un autre étudiant la demande avant l'écoulement des 24 heures, alors la place est considérée comme occupée.
- [ ] Étant donné que les 24 heures suivant la désinscription sont écoulées, quand un étudiant demande la place libérée, alors elle est prise en compte comme disponible si la capacité le permet.
- [ ] Étant donné que deux étudiants demandent la dernière place disponible, quand leurs demandes sont traitées, alors la première demande valide reçue est prioritaire.

## Exemples
| Cas | Situation | Résultat attendu |
|---|---|---|
| 1 | Quota des autres parcours atteint avant échéance | Refus |
| 2 | À partir du 22/01/2027 à 18h00 | Quota levé |
| 3 | Place libérée depuis moins de 24 h | Encore occupée |
| 4 | Place libérée depuis au moins 24 h | Peut redevenir disponible |
| 5 | Deux demandes pour la dernière place | Première demande valide prioritaire |

## Questions ouvertes
- Aucune règle supplémentaire de classement ou de priorité n'est définie dans les exigences. Hypothèse : l'équité est assurée uniquement par les quotas temporaires par parcours, le délai de 24 heures et le principe « premier arrivé, premier servi ». Toute autre règle doit être validée par le client.
