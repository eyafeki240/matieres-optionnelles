# TP1 — Cadrage du projet

**Sujet 15 — Inscription aux matières optionnelles**
**Équipe :** Fatma Ben Hamouda, Eya Feki, Takwa Kebayer, Sywar Ajbouni

*Sources : D1 à D14 (référentiel en annexe).*

---

## 1. Vision

### Q1 — Problème métier

> Aujourd'hui, les inscriptions aux options du second semestre se font sur des listes papier et l'attribution des places n'est pas équitable : des étudiants échangent leurs places entre amis et d'autres ne trouvent plus de place dans les options de leur propre parcours.

*Sources : D2, D9, D10, D11.*

**Phrase qui décrit déjà une solution :** D1 — « Le département veut une application pour les inscriptions… ». Elle décrit un moyen (une application), pas le problème.

### Q2 — Parties prenantes

| Partie prenante | Statut | Intérêt ou attente | Source |
|---|---|---|---|
| Étudiants de 3e année (3 parcours) | Explicite | Choisir leurs options en ligne et trouver une place | D3, D11 |
| Délégués des étudiants | Explicite | Changer d'option après les premières séances | D13 |
| Responsable pédagogique | Explicite | Gérer l'offre des options et suivre les inscriptions | D4, D5 |
| Secrétaire du département | Explicite | Traiter les cas particuliers | D6 |
| Enseignants | Explicite | Connaître leurs inscrits et la liste définitive avant le premier cours | D7, D12 |
| Département d'informatique (client) | Explicite | Remplacer les listes papier | D1, D2 |
| Service informatique / hébergement | Potentielle | Exploitation et maintenance éventuelles | non cité |
| Responsable de l'emploi du temps | Potentielle | D8 impose de respecter l'emploi du temps : quelqu'un le tient à jour | non cité |
| Direction de la faculté | Potentielle | Équité, absence de contestations | non cité |

*Les trois dernières lignes sont des parties prenantes possibles, pas des utilisateurs confirmés.*

### Q3 — Objectifs

> **OBJ-01** — Réduire le nombre d'étudiants qui ne trouvent pas de place dans une option de leur propre parcours, de [valeur actuelle à mesurer] à [valeur cible à valider] d'ici [délai à valider]. *(D9, D11)*

> **OBJ-02** — Réduire le temps nécessaire à un étudiant pour s'inscrire à ses options, de [valeur actuelle à mesurer] à [valeur cible à valider] d'ici [délai à valider] après la mise en service. *(D2, D3, D14)*

### Q4 — Objectif le plus difficile à mesurer

L'objectif lié à l'**équité** (D9) est le plus difficile à mesurer : le client ne dit pas ce que « équitable » veut dire et ne donne que deux symptômes de l'an dernier (D10, D11). Il faut d'abord qu'il définisse une règle d'attribution ou de réserve de places avant de choisir un indicateur.

---

## 2. Périmètre

### Q5 — Tableau connu / inconnu

| N° | Élément | Catégorie | Source (D1 à D14) ou « à valider » |
|---|---|---|---|
| 1 | Les étudiants choisissent leurs options en ligne | Dans le périmètre | D3 |
| 2 | Le responsable pédagogique gère l'offre des options | Dans le périmètre, à préciser | D4 |
| 3 | Le responsable pédagogique suit les inscriptions | Dans le périmètre, à préciser | D5 |
| 4 | La secrétaire s'occupe des cas particuliers | Dans le périmètre, à préciser | D6 |
| 5 | Chaque enseignant consulte la liste de ses inscrits | Dans le périmètre | D7 |
| 6 | Les enseignants reçoivent la liste définitive avant le premier cours | Dans le périmètre, à préciser | D12 |
| 7 | Les délégués changent d'option après les premières séances | Dans le périmètre, à préciser | D13 |
| 8 | L'attribution des places doit être équitable | Dans le périmètre, à préciser | D9, D10, D11 |
| 9 | Les inscriptions respectent les prérequis, les places disponibles et l'emploi du temps | Contrainte, à préciser | D8 |
| 10 | L'application doit être simple et rapide | Besoin non fonctionnel, non mesurable en l'état | D14 |
| 11 | La capacité totale des options suffit pour accueillir les étudiants | Hypothèse | à valider |
| 12 | Les prérequis sont des matières déjà validées par l'étudiant | Hypothèse | à valider |
| 13 | Les étudiants ont déjà un compte universitaire | Hypothèse | à valider |
| 14 | Quelles opérations « gérer l'offre » inclut-il (créer, modifier, supprimer) ? | Point ouvert | à valider |
| 15 | Quelle est la capacité d'une option, et que se passe-t-il quand elle est pleine ? | Point ouvert | à valider |
| 16 | Qu'est-ce qu'un prérequis exactement, et d'où viennent les données ? | Point ouvert | à valider |
| 17 | Comment les étudiants s'identifient-ils ? | Point ouvert | à valider |
| 18 | Un étudiant peut-il se désinscrire d'une option ? | Point ouvert | à valider |
| 19 | Quelles sont les dates d'ouverture et de fermeture des inscriptions ? | Point ouvert | à valider |
| 20 | L'application doit-elle seulement consulter l'emploi du temps existant ou aussi le gérer ? | Point ouvert | à valider |
| 21 | Quels sont les cas particuliers traités par la secrétaire ? | Point ouvert | à valider |
| 22 | La secrétaire peut-elle déroger aux prérequis, aux places ou à l'emploi du temps ? | Point ouvert | à valider |
| 23 | Les délégués changent-ils seulement leur propre option ou celle des autres, directement ou sur demande, et qui valide ? | Point ouvert | à valider |
| 24 | Quelle est la période autorisée pour changer d'option ? | Point ouvert | à valider |
| 25 | « Liste définitive avant le premier cours » (D12) et « changement après les premières séances » (D13) sont incompatibles tels quels | Point ouvert (conflit à soumettre au client) | D12, D13 |

*Chaque hypothèse a son point ouvert : capacité → ligne 15 ; prérequis → ligne 16 ; compte universitaire → ligne 17.*

### Q6 — Élément hors périmètre ou point ouvert

**La création de l'emploi du temps.** La demande dit que les inscriptions doivent « respecter l'emploi du temps » (D8), ce qui suppose qu'il existe déjà. Le texte ne permet pas de conclure avec certitude : on le classe donc en **point ouvert** (« L'application doit-elle seulement consulter l'emploi du temps ou aussi le gérer ? »).

---

## 3. Exigences

### Q7 — Tableau des exigences

| ID | Exigence | Type (F / NF) | Source |
|---|---|---|---|
| REQ-F-01 | Le système doit permettre à un étudiant de choisir ses options en ligne. | F | D3 |
| REQ-F-02 | Le système doit refuser l'inscription d'un étudiant à une option dont il ne remplit pas les prérequis. | F | D8 |
| REQ-F-03 | Le système doit empêcher l'inscription à une option dont les places disponibles sont épuisées. | F | D8 |
| REQ-F-04 | Le système doit empêcher l'inscription d'un étudiant à une option incompatible avec l'emploi du temps. | F | D8 |
| REQ-F-05 | Le système doit permettre à un enseignant de consulter la liste de ses inscrits. | F | D7 |
| REQ-F-06 | Le système doit permettre à un enseignant de consulter la liste définitive de ses étudiants avant le premier cours. | F | D12 |
| REQ-F-07 | Le système doit permettre aux délégués de changer d'option après avoir assisté aux premières séances. | F | D13 |
| REQ-F-08 | Le système doit permettre au responsable pédagogique de gérer l'offre des options. | F | D4 |
| REQ-F-09 | Le système doit permettre au responsable pédagogique de suivre les inscriptions. | F | D5 |
| REQ-F-10 | Le système doit permettre à la secrétaire de traiter les cas particuliers. | F | D6 |
| REQ-NF-01 | Le système doit être simple à utiliser. | NF | D14 |
| REQ-NF-02 | Le système doit être rapide. | NF | D14 |

*Exigences initiales. À préciser avec les réponses du client :*
- *REQ-F-02, F-03, F-04 : « prérequis », « places disponibles » et « incompatible avec l'emploi du temps » ne sont pas encore définis.*
- *REQ-F-06 et REQ-F-07 : « définitive » n'est pas défini et les deux exigences ne peuvent pas être satisfaites ensemble telles quelles (conflit D12 / D13, voir Q5 ligne 25).*
- *REQ-F-07, F-08, F-10 : modalités et opérations à préciser.*
- *REQ-NF-01 et REQ-NF-02 : non vérifiables en l'état (voir Q9).*
- *Aucune exigence n'est écrite pour l'équité (D9, D10, D11) : la règle d'équité est un point ouvert.*

### Q8 — Critique de deux exigences ambiguës de notre sujet

| Exigence à critiquer | Problème | Version corrigée ou point ouvert |
|---|---|---|
| « Le système doit être équitable. » (D9) | « Équitable » n'est pas défini, donc non vérifiable. Le client donne seulement deux symptômes de l'an dernier : des échanges de places entre amis (D10) et des étudiants d'un parcours sans place dans leurs propres options (D11). Écrire une règle d'attribution reviendrait à l'inventer. | **Point ouvert :** « Qu'appelez-vous équitable (règle d'attribution des places, réserve de places par parcours, interdiction des échanges) ? » |
| « Le système doit permettre aux délégués de changer d'option à tout moment. » (reformulation trop rapide de D13) | « À tout moment » n'est pas dans la demande : D13 dit « après avoir assisté aux premières séances ». Cette reformulation contredit aussi D12 (liste définitive avant le premier cours). | **Version corrigée :** « Le système doit permettre aux délégués de changer d'option après avoir assisté aux premières séances. » **Points ouverts :** combien de séances et jusqu'à quand ? seuls les délégués ou tous les étudiants ? **Conflit à soumettre au client :** D13 et D12 ne peuvent pas être satisfaits ensemble tels quels. |

### Q9 — « Simple et rapide » (D14)

**Pourquoi ce n'est pas vérifiable :** « simple » et « rapide » sont subjectifs, non quantifiés, sans indicateur de mesure. De plus, deux idées sont regroupées dans une seule phrase (d'où REQ-NF-01 et REQ-NF-02 séparées).

**Questions à poser au client, sans inventer de valeur cible :**
1. Quel temps maximum est acceptable pour qu'un étudiant effectue son inscription ?
2. Combien d'étapes au maximum souhaitez-vous ?
3. L'application doit-elle être utilisable sans formation ?
4. Combien d'étudiants se connecteront en même temps à l'ouverture des inscriptions, et quel temps de réponse est acceptable ?
5. Sur quels appareils doit-elle fonctionner (ordinateur, téléphone) ?
6. « Rapide » désigne-t-il le temps de réponse de l'application ou le temps total pour s'inscrire ?

---

## 4. Analyse IA

**Prompt utilisé :** *Analyse cette demande client pour un système universitaire d'inscription aux matières optionnelles. Identifie les ambiguïtés, les informations manquantes et les questions qui devraient être posées au client. N'invente pas de nouvelles exigences.*

### Q10 — Tableau de classement

| Proposition IA | Décision | Justification (preuve dans la demande ?) |
|---|---|---|
| Permettre aux enseignants de consulter la liste des étudiants inscrits | Acceptée | Exprimé dans D7. |
| Permettre aux enseignants de consulter la liste définitive avant le premier cours | Acceptée | Exprimé dans D12. |
| Permettre aux délégués de demander un changement d'option après les premières séances | À valider | Évoqué dans D13, mais les modalités ne sont pas précisées. |
| Autoriser les délégués à modifier directement les options de tous les étudiants | Rejetée | Rien dans D13 ne l'indique : pouvoir inventé. |
| Définir une date limite pour les changements d'options | À valider | Aucune date limite n'est indiquée dans la demande. |
| Envoyer automatiquement un e-mail aux enseignants lorsque les listes sont disponibles | Rejetée | Fonctionnalité non demandée. |
| Bloquer automatiquement tous les changements après le premier cours | Rejetée | D13 évoque des changements après les premières séances. |
| Définir des critères mesurables pour la simplicité et la rapidité | Acceptée | D14 nécessite des précisions pour être vérifiable. |
| Permettre le téléchargement des listes en PDF | Rejetée | Fonctionnalité non mentionnée dans la demande. |
| Préciser les conditions et les autorisations pour changer une option | À valider | Les modalités de changement ne sont pas précisées. |

### Q11 — Proposition plausible mais inventée

**Proposition :** Le système doit envoyer automatiquement un e-mail aux enseignants lorsque la liste définitive des étudiants est disponible.

**Pourquoi elle semble plausible :** dans D12, les enseignants veulent connaître la liste définitive avant le premier cours. Une notification par e-mail pourrait faciliter cette information.

**Pourquoi elle est inventée :** le client demande uniquement que les enseignants connaissent la liste définitive. Il ne demande pas l'envoi automatique d'e-mails.

**Risque :** elle ajoute de la complexité, du travail de développement et de test. Il faut demander au client s'il souhaite réellement cette fonctionnalité.

### Q12 — Ambiguïté concernant le rôle des délégués

Dans D13, le client indique que les délégués souhaitent pouvoir changer les options après les premières séances. Plusieurs informations restent inconnues :
- Les délégués peuvent-ils changer uniquement leur propre option ou également celle des autres étudiants ?
- Peuvent-ils effectuer directement le changement ou doivent-ils envoyer une demande ?
- Qui valide le changement ?
- Existe-t-il une période précise pour effectuer ces changements ?
- Les changements dépendent-ils des places disponibles, des prérequis et des emplois du temps ?

---

## 5. Traçabilité

*Besoin métier → objectif → exigence initiale → source dans la demande client.*

| Besoin métier | Objectif | Exigence initiale | Source |
|---|---|---|---|
| Remplacer les listes papier par un choix en ligne | OBJ-02 | REQ-F-01 | D2, D3 |
| Respecter prérequis, places, emploi du temps | OBJ-01 (places) | REQ-F-02, REQ-F-03, REQ-F-04 | D8 |
| Équité entre étudiants (échanges, parcours) | OBJ-01 | Aucune pour l'instant (règle d'équité = point ouvert) | D9, D10, D11 |
| Informer les enseignants | — | REQ-F-05, REQ-F-06 | D7, D12 |
| Permettre le changement d'option | — | REQ-F-07 | D13 |
| Gérer l'offre et suivre les inscriptions | — | REQ-F-08, REQ-F-09 | D4, D5 |
| Traiter les cas particuliers | — | REQ-F-10 | D6 |
| Faciliter l'usage | OBJ-02 | REQ-NF-01, REQ-NF-02 | D14 |

---

## 6. Questions pour le client

### Thème A — Étudiants et équité

1. Qu'appelez-vous « équitable » (règle d'attribution des places, réserve de places par parcours, interdiction des échanges) ?
2. Quand plusieurs étudiants demandent la dernière place d'une option, comment doit-on décider ?
3. Les places sont-elles réservées par parcours, et dans quelle proportion ?
4. Comment les échanges de places se faisaient-ils l'an dernier, et que considère-t-on comme un échange interdit ?
5. Comment les étudiants s'identifient-ils (compte universitaire existant) ?
6. Quelles sont les dates d'ouverture et de fermeture des inscriptions ?
7. Combien d'options un étudiant doit-il ou peut-il choisir ?
8. Un étudiant peut-il se désinscrire, et que devient sa place ?
9. Dans quel ordre doit-on appliquer les règles (prérequis, places, emploi du temps) ?
10. Combien d'étudiants ont été concernés l'an dernier par les échanges de places et par le manque de place dans leur parcours ?
11. Combien de temps prend une inscription aujourd'hui ?

### Thème B — Responsable pédagogique, offre, prérequis, emploi du temps

1. Quelles opérations le responsable pédagogique peut-il faire sur une option (créer, modifier, supprimer) ?
2. Quelle est la capacité de chaque option, et que se passe-t-il quand elle est pleine ?
3. Qu'est-ce qu'un prérequis exactement, et d'où viennent les résultats des étudiants ?
4. Que veut suivre le responsable pédagogique, et sous quelle forme ?
5. L'application doit-elle seulement consulter l'emploi du temps existant, ou aussi le gérer ?

### Thème C — Secrétaire

1. Quels sont les cas particuliers que traite la secrétaire (exemples) ?
2. La secrétaire peut-elle inscrire un étudiant en dérogeant aux prérequis, aux places ou à l'emploi du temps ?
3. La secrétaire inscrit-elle l'étudiant à sa place, ou valide-t-elle des demandes ?
4. Les décisions de la secrétaire doivent-elles être justifiées ou conservées ?
5. La secrétaire peut-elle échanger ou transférer une place d'un étudiant à un autre (D10) ?

### Thème D — Enseignants, délégués et simplicité

1. Comment les enseignants souhaitent-ils consulter la liste des étudiants inscrits à leurs matières ?
2. À quel moment la liste définitive doit-elle être disponible ?
3. Comment concilier la liste définitive avant le premier cours (D12) et les changements après les premières séances (D13) ?
4. Les délégués peuvent-ils changer uniquement leur propre option ou également celle des autres étudiants ?
5. Les délégués peuvent-ils effectuer directement les changements ?
6. Qui doit valider les changements d'options ?
7. Quelle est la période autorisée pour effectuer les changements ?
8. Les changements doivent-ils respecter les places disponibles, les prérequis et les emplois du temps ?
9. Quel temps maximum est acceptable pour qu'un étudiant effectue son inscription ?
10. Combien d'étapes au maximum souhaitez-vous ?
11. L'application doit-elle être utilisable sans formation ?
12. Combien d'étudiants se connecteront en même temps à l'ouverture des inscriptions, et quel temps de réponse est acceptable ?
13. Sur quels appareils l'application doit-elle fonctionner (ordinateur, téléphone) ?
14. « Rapide » désigne-t-il le temps de réponse de l'application ou le temps total pour s'inscrire ?

---

## Annexe — Référentiel de la demande client

| N° | Phrase de la demande |
|---|---|
| D1 | Le département veut une application pour les inscriptions aux matières optionnelles du second semestre. |
| D2 | Aujourd'hui, tout se fait sur des listes papier affichées devant le secrétariat. |
| D3 | Les étudiants doivent pouvoir choisir leurs options en ligne. |
| D4 | Le responsable pédagogique doit gérer l'offre des options. |
| D5 | Le responsable pédagogique veut suivre les inscriptions. |
| D6 | La secrétaire du département s'occupe des cas particuliers. |
| D7 | Chaque enseignant veut connaître ses inscrits. |
| D8 | Les inscriptions doivent respecter les prérequis, les places disponibles et l'emploi du temps. |
| D9 | Il faut que ce soit équitable. |
| D10 | L'an dernier, des étudiants s'échangeaient leurs places entre amis. |
| D11 | L'an dernier, des étudiants d'un parcours ne trouvaient plus de place dans les options de leur propre parcours. |
| D12 | Les enseignants veulent connaître la liste définitive de leurs étudiants avant le premier cours. |
| D13 | Les délégués des étudiants voudraient pouvoir changer d'option après avoir assisté aux premières séances. |
| D14 | L'application doit être simple et rapide. |
