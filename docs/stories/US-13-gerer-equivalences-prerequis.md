# US-13 — Gérer les équivalences des prérequis

**En tant que** responsable pédagogique,  
**Je veux** pouvoir inscrire un étudiant bénéficiant d'une équivalence reconnue pour un prérequis,  
**Afin de** permettre son inscription à une option malgré l'absence du prérequis académique habituel.

**Priorité :** Must

## Règles métier
- Seul le responsable pédagogique peut autoriser une inscription avec une équivalence reconnue.
- L'équivalence doit être reconnue pour le prérequis de l'option concernée.
- L'équivalence permet de déroger uniquement à la règle du prérequis.
- Toutes les autres règles d'inscription restent applicables : capacité disponible, conflits horaires, limite de crédits et règles de répartition des places.
- Sans équivalence reconnue, le prérequis normal reste obligatoire.

## Critères d'acceptation
1. Le responsable pédagogique peut inscrire un étudiant qui bénéficie d'une équivalence reconnue pour le prérequis de l'option.
2. Le système autorise l'inscription malgré l'absence du prérequis habituel lorsque l'équivalence est reconnue.
3. Le système refuse l'inscription lorsque l'équivalence n'est pas reconnue et que le prérequis n'est pas satisfait.
4. Le système vérifie toutes les autres règles d'inscription même en présence d'une équivalence.
5. Un utilisateur autre que le responsable pédagogique ne peut pas autoriser une inscription par équivalence.

## Exemples
- Étant donné un étudiant ne satisfaisant pas le prérequis habituel, lorsque le responsable pédagogique confirme qu'il bénéficie d'une équivalence reconnue, alors son inscription peut être autorisée si les autres règles sont respectées.
- Étant donné un étudiant bénéficiant d'une équivalence reconnue, lorsque le responsable pédagogique tente de l'inscrire à une option complète, alors le système refuse l'inscription.
- Étant donné un étudiant ne satisfaisant pas le prérequis et ne disposant pas d'une équivalence reconnue, lorsque le responsable pédagogique tente de l'inscrire, alors le système refuse l'inscription.
- Étant donné un étudiant bénéficiant d'une équivalence reconnue, lorsque son inscription provoque un conflit horaire, alors le système refuse l'inscription.
- Étant donné un utilisateur qui n'est pas responsable pédagogique, lorsqu'il tente d'autoriser une inscription par équivalence, alors le système refuse l'opération.
