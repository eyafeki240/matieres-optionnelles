Travail M4 – Sujet 15 : Inscription aux matières optionnelles

1. Thème D – Enseignants, délégués et simplicité

Q5 – Besoins identifiés

Source	Besoin exprimé
D7	Chaque enseignant souhaite connaître la liste des étudiants inscrits à ses matières.
D12	Les enseignants souhaitent recevoir la liste définitive avant le premier cours.
D13	Les délégués souhaitent pouvoir changer les options après les premières séances.
D14	Le département souhaite une application simple et rapide.

Hypothèses et points à valider

* La consultation des listes par les enseignants pourrait se faire directement dans l’application. [À valider]
* Le rôle exact des délégués dans les changements d’options n’est pas précisé. [À valider]
* Les conditions et la période autorisée pour changer une option doivent être définies. [À valider]
* Les critères permettant de mesurer la simplicité et la rapidité doivent être précisés. [À valider]

2. Q7 – Exigences proposées

Identifiant provisoire	Exigence	Source
REQ-F-M4-01	Le système doit permettre à chaque enseignant de consulter la liste des étudiants inscrits à ses matières.	D7
REQ-F-M4-02	Le système doit permettre aux enseignants de consulter la liste définitive de leurs étudiants avant le premier cours.	D12
REQ-F-M4-03	Le système doit prendre en charge les changements d’option souhaités par les délégués après les premières séances. Les modalités restent à valider.	D13
REQ-NF-M4-01	Le système doit être simple à utiliser. Les critères de simplicité restent à préciser.	D14
REQ-NF-M4-02	Le système doit être rapide à utiliser. Les critères de rapidité restent à préciser.	D14

Remarque : les identifiants sont provisoires et doivent être harmonisés avec les exigences des autres membres.

3. Q8 – Critique de deux exigences ambiguës

Exigence 1 : « Le système doit être équitable. »

Cette exigence est ambiguë car le terme « équitable » ne précise pas les règles à appliquer. Il faut demander au client quels critères garantissent l’équité entre les étudiants.

Exigence 2 : « Le système doit être simple et rapide. »

Cette exigence est difficile à vérifier car les notions de simplicité et de rapidité ne sont pas mesurables. Il faut définir des critères précis avec le client.

4. Q10 – Analyse des propositions de l’IA

Prompt utilisé

Analyse cette demande client pour un système universitaire d’inscription aux matières optionnelles. Identifie les ambiguïtés, les informations manquantes et les questions qui devraient être posées au client. N’invente pas de nouvelles exigences.

Exemples de propositions à analyser

Proposition	Décision	Justification
Permettre aux enseignants de consulter la liste des étudiants inscrits.	Acceptée	Cette demande est exprimée dans D7.
Permettre aux enseignants de consulter la liste définitive avant le premier cours.	Acceptée	Cette demande est exprimée dans D12.
Permettre aux délégués de demander un changement d’option après les premières séances.	À valider	Cette possibilité est évoquée dans D13, mais les modalités ne sont pas précisées.
Autoriser les délégués à modifier directement les options de tous les étudiants.	À valider	Le pouvoir exact des délégués n’est pas précisé.
Définir une date limite pour les changements d’options.	À valider	Aucune date limite n’est indiquée dans la demande.
Envoyer automatiquement un e-mail aux enseignants lorsque les listes sont disponibles.	Rejetée	Cette fonctionnalité n’est pas demandée par le client.
Bloquer automatiquement tous les changements après le premier cours.	Rejetée	D13 évoque des changements après les premières séances.
Définir des critères mesurables pour la simplicité et la rapidité.	Acceptée	D14 nécessite des précisions pour être vérifiable.
Permettre le téléchargement des listes en PDF.	Rejetée	Cette fonctionnalité n’est pas mentionnée dans la demande.
Préciser les conditions et les autorisations pour changer une option.	À valider	Les modalités de changement ne sont pas précisées.

Important : ce tableau contient des exemples de propositions à confronter aux résultats réels du prompt IA avant la remise finale.

5. Q11 – Proposition plausible mais inventée

Proposition : Le système doit envoyer automatiquement un e-mail aux enseignants lorsque la liste définitive des étudiants est disponible.

Pourquoi cette proposition semble plausible ?

Dans D12, les enseignants souhaitent connaître la liste définitive des étudiants avant le premier cours. Une notification par e-mail pourrait faciliter cette information.

Pourquoi cette proposition est-elle inventée ?

Le client demande uniquement que les enseignants connaissent la liste définitive. Il ne demande pas l’envoi automatique d’e-mails.

Risque :

Cette proposition peut ajouter de la complexité au système, ainsi que du travail supplémentaire de développement et de test. Il faut donc demander au client s’il souhaite réellement cette fonctionnalité.

6. Q12 – Ambiguïté concernant le rôle des délégués

Dans D13, le client indique que les délégués souhaitent pouvoir changer les options après les premières séances.

Cependant, plusieurs informations restent inconnues :

* Les délégués peuvent-ils changer uniquement leur propre option ou également celle des autres étudiants ?
* Peuvent-ils effectuer directement le changement ou doivent-ils envoyer une demande ?
* Qui valide le changement ?
* Existe-t-il une période précise pour effectuer ces changements ?
* Les changements dépendent-ils des places disponibles, des prérequis et des emplois du temps ?

Ces questions doivent être posées au client afin de préciser le fonctionnement attendu.

7. Questions à poser au client – Thème D

1. Comment les enseignants souhaitent-ils consulter la liste des étudiants inscrits à leurs matières ?
2. À quel moment la liste définitive doit-elle être disponible ?
3. Les délégués peuvent-ils changer uniquement leur propre option ou également celle des autres étudiants ?
4. Les délégués peuvent-ils effectuer directement les changements ?
5. Qui doit valider les changements d’options ?
6. Quelle est la période autorisée pour effectuer les changements ?
7. Les changements doivent-ils respecter les places disponibles, les prérequis et les emplois du temps ?
8. Quels critères permettent de définir une application simple à utiliser ?
9. Quel délai de réponse peut être considéré comme rapide pour l’application ?

8. Conclusion

Le travail M4 permet d’identifier les besoins des enseignants et des délégués, ainsi que les exigences liées à la simplicité et à la rapidité du système.

Plusieurs informations restent à clarifier avec le client, notamment les modalités de changement des options et les critères de simplicité et de rapidité.

Les identifiants des exigences restent provisoires jusqu’à leur harmonisation avec les autres membres du groupe.
