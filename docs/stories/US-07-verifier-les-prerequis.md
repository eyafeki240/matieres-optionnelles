# US-07 — Vérifier les prérequis d'une option

**En tant que** étudiant de 3e année non redoublant,  
**Je veux** que le système vérifie automatiquement les prérequis d'une option avant mon inscription,  
**Afin de** m'inscrire uniquement aux options pour lesquelles je remplis les conditions pédagogiques.

**Exigences liées :** `docs/exigences.md` §4.2.

**Priorité :** Must

## Règles métier
- Une option peut exiger une note minimale de 10/20 dans une matière de 2e année.
- Une note égale à 10,00 satisfait le prérequis.
- Une note inférieure à 10,00 ne satisfait pas le prérequis.
- Le contrôle est effectué avant la confirmation de l'inscription.
- Le responsable pédagogique peut inscrire un étudiant disposant d'une équivalence du prérequis (voir US-13).

## Critères d'acceptation
- [ ] Étant donné que Big Data exige au moins 10/20 en Bases de données et que Karim a 10,00, quand Karim demande son inscription, alors le prérequis est satisfait.
- [ ] Étant donné que Lina a 9,99 en Bases de données, quand elle demande son inscription à Big Data, alors le système refuse avec le motif « prérequis non satisfait ».
- [ ] Étant donné qu'une option ne définit aucun prérequis, quand un étudiant éligible demande son inscription, alors aucun contrôle de note n'est exigé.
- [ ] Étant donné que la note nécessaire n'est pas disponible, quand l'étudiant demande son inscription, alors le système ne confirme pas l'inscription et signale que le prérequis ne peut pas être vérifié.

## Exemples
| Cas | Situation | Résultat attendu |
|---|---|---|
| 1 | Note = 10,00/20 | Prérequis satisfait |
| 2 | Note = 9,99/20 | Refus : prérequis non satisfait |
| 3 | Aucun prérequis défini | Contrôle non applicable |
| 4 | Note absente des données | Inscription non confirmée |

## Questions ouvertes
- Le client doit préciser le traitement exact d'une note absente. Hypothèse : l'inscription est bloquée jusqu'à vérification par le service compétent.
