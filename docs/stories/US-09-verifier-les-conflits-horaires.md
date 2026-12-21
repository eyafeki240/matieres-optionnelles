# US-09 — Vérifier les conflits d'horaires

**En tant que** étudiant de 3e année non redoublant,  
**Je veux** que le système vérifie la compatibilité des créneaux avant chaque inscription,  
**Afin de** ne pas choisir deux options qui se déroulent au même jour et à la même heure.

**Exigences liées :** `docs/exigences.md` §4.2.

**Priorité :** Must

## Règles métier
- Un étudiant ne peut pas choisir deux options ayant le même jour et la même heure.
- Le contrôle compare le créneau demandé aux créneaux des options auxquelles l'étudiant est déjà inscrit.
- Une inscription avec conflit est refusée et le motif doit être communiqué.

## Critères d'acceptation
- [ ] Étant donné que Sami est inscrit à Web avancé le jeudi à 8h00, quand il demande Cryptographie le jeudi à 8h00, alors le système refuse avec le motif « conflit de créneau ».
- [ ] Étant donné que Sami est inscrit à Web avancé le jeudi à 8h00, quand il demande Machine Learning le lundi à 10h00, alors le contrôle horaire est satisfait.
- [ ] Étant donné que deux options ont le même jour mais des heures différentes, quand l'étudiant demande la seconde option, alors cette règle ne constitue pas un conflit.
- [ ] Étant donné qu'une inscription est refusée pour conflit horaire, quand le système renvoie le résultat, alors aucune nouvelle inscription n'est créée.

## Exemples
| Cas | Option déjà choisie | Option demandée | Résultat |
|---|---|---|---|
| 1 | Jeudi 8h00 | Jeudi 8h00 | Refus |
| 2 | Jeudi 8h00 | Lundi 10h00 | Pas de conflit |
| 3 | Lundi 10h00 | Lundi 14h00 | Pas de conflit |
| 4 | Aucune option | Jeudi 8h00 | Pas de conflit |

## Questions ouvertes
- Le client précise uniquement le conflit au même jour et à la même heure. Hypothèse : deux créneaux distincts ne sont pas en conflit, même s'ils ont lieu le même jour.
