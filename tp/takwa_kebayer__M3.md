# Brouillon M3 — Exigences (Q7, Q8, Q9) et questions client (secrétaire)

*Sources : D1 à D14 (voir le référentiel de `TP1-cadrage.md`).*

## Q7 — Tableau des exigences

| ID | Exigence | Type (F / NF) | Source |
|---|---|---|---|
| REQ-F-01 | Le système doit permettre à un étudiant de choisir ses options en ligne. | F | D3 |
| REQ-F-02 | Le système doit refuser l'inscription d'un étudiant à une option dont il ne remplit pas les prérequis. | F | D8 |
| REQ-F-03 | Le système doit empêcher l'inscription à une option dont les places disponibles sont épuisées. | F | D8 |
| REQ-F-04 | Le système doit empêcher l'inscription d'un étudiant à deux options dont les horaires se chevauchent dans l'emploi du temps. | F | D8 |
| REQ-F-05 | Le système doit permettre à un enseignant de consulter la liste de ses inscrits. | F | D7 |

*Exigences initiales : les termes « prérequis », « places disponibles » et « emploi du temps » seront précisés avec les réponses du client.*

## Q8 — Critique de deux exigences ambiguës de notre sujet

| Exigence à critiquer | Problème | Version corrigée ou point ouvert |
|---|---|---|
| « Le système doit être équitable. » (D9) | « Équitable » n'est pas défini, donc non vérifiable. Le client donne seulement deux symptômes de l'an dernier : des échanges de places entre amis (D10) et des étudiants d'un parcours sans place dans leurs propres options (D11). Écrire une règle d'attribution reviendrait à l'inventer. | **Point ouvert :** « Qu'appelez-vous équitable (règle d'attribution des places, réserve de places par parcours, interdiction des échanges) ? » |
| « Le système doit permettre aux délégués de changer d'option à tout moment. » (reformulation trop rapide de D13) | « À tout moment » n'est pas dans la demande : D13 dit « après avoir assisté aux premières séances ». Cette reformulation contredit aussi D12 (liste définitive avant le premier cours). | **Version corrigée :** « Le système doit permettre aux délégués de changer d'option après avoir assisté aux premières séances. » **Points ouverts :** combien de séances et jusqu'à quand ? seuls les délégués ou tous les étudiants ? **Conflit à soumettre au client :** D13 (changement après les premières séances) et D12 (liste définitive avant le premier cours) ne peuvent pas être satisfaits ensemble tels quels. |

## Q9 — « Simple et rapide » (D14)

**Pourquoi ce n'est pas vérifiable :** « simple » et « rapide » sont subjectifs, non quantifiés, sans indicateur de mesure. De plus, deux idées sont regroupées dans une seule phrase.

**Questions à poser au client, sans inventer de valeur cible :**
1. Quel temps maximum est acceptable pour qu'un étudiant effectue son inscription ?
2. Combien d'étapes au maximum souhaitez-vous ?
3. L'application doit-elle être utilisable sans formation ?
4. Combien d'étudiants se connecteront en même temps à l'ouverture des inscriptions, et quel temps de réponse est acceptable ?
5. Sur quels appareils doit-elle fonctionner (ordinateur, téléphone) ?
6. « Rapide » désigne-t-il le temps de réponse de l'application ou le temps total pour s'inscrire ?

## Lignes pour le tableau Q5 (thème secrétaire), à transmettre à M2

| Élément | Catégorie | Source |
|---|---|---|
| La secrétaire s'occupe des cas particuliers | Dans le périmètre, à préciser | D6 |
| Quels sont les cas particuliers (exemples) ? | Point ouvert | à valider |
| La secrétaire peut-elle déroger aux prérequis, aux places ou à l'emploi du temps ? | Point ouvert | à valider |

## Questions pour le client (thème secrétaire), à transmettre à M4

1. Quels sont les cas particuliers que traite la secrétaire (exemples) ?
2. La secrétaire peut-elle inscrire un étudiant en dérogeant aux prérequis, aux places ou à l'emploi du temps ?
3. La secrétaire inscrit-elle l'étudiant à sa place, ou valide-t-elle des demandes ?
4. Les décisions de la secrétaire doivent-elles être justifiées ou conservées ?
5. La secrétaire peut-elle échanger ou transférer une place d'un étudiant à un autre (D10) ?
