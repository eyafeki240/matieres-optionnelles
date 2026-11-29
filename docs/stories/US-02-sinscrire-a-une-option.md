# US-02 — S'inscrire à une option (story principale)

En tant qu'étudiant de 3e année non redoublant, je veux m'inscrire en ligne à une option
afin de compléter mes 9 à 12 crédits d'options, sans échange de places.

**Exigences liées :** exigences.md §4.1 (période, personnes autorisées), §4.2 (prérequis, crédits, créneaux, places),
§4.3 (places réservées par parcours), §4.4 (24 heures, option quittée) ;
responses.md n°1, 2, 4, 5, 10, 11, 14

## Exemples

**Situation de départ (fictive, pour les tests).** Chaque ligne repart de cette situation.

| Option | Parcours | Crédits | Créneau | Places | État |
|--------|----------|---------|---------|--------|------|
| O1 Machine Learning | Data | 3 | lundi 10h | 30 | 12 inscrits |
| O2 Cloud | Data | 6 | mardi 14h | 30 | 12 inscrits |
| O3 Big Data | Data | 3 | mercredi 10h | 30 | 12 inscrits · prérequis : Bases de données ≥ 10/20 |
| O4 Cryptographie | Data | 3 | jeudi 8h | 30 | 12 inscrits |
| O5 Sécurité réseau | Réseaux | 3 | vendredi 10h | 30 | 20 inscrits, tous d'autres parcours |
| O6 Statistiques | Data | 3 | lundi 14h | 30 | 30 inscrits (pleine) |
| O7 Gestion de projet | Data | 3 | vendredi 14h | 30 | 29 inscrits + 1 place libérée le mardi 19/01 à 10h15 |

| Étudiant | Statut | Parcours | Situation |
|----------|--------|----------|-----------|
| Sami | 3e année, non redoublant | Data | « Web avancé » (6 crédits, jeudi 8h) · Bases de données : 12,00 |
| Omar | 3e année, non redoublant | Data | 9 crédits (3 options de 3 crédits, sans conflit avec O2) |
| Karim | 3e année, non redoublant | Data | 0 crédit · Bases de données : 10,00 |
| Lina | 3e année, non redoublante | Data | 0 crédit · Bases de données : 9,99 |
| Nadia | 3e année, non redoublante | Réseaux | 0 crédit |
| Rim | redoublante | Data | 0 crédit |

Inscriptions ouvertes du lundi 18/01/2027 à 9h00 au vendredi 05/02/2027 à 18h00.
Réservation de 10 places par parcours jusqu'au vendredi 22/01/2027 à 18h00.

| # | Demande | Décision | Règle | Code HTTP |
|----|---------|----------|-------|-----------|
| 1 | Sami → O1, lun. 18/01 à 10h00 | Acceptée | Toutes les règles respectées (6 + 3 = 9 crédits) | 201 |
| 2 | Sami → O2, lun. 18/01 à 10h00 | Acceptée | Limite des 12 crédits incluse (6 + 6 = 12) | 201 |
| 3 | Omar → O2, lun. 18/01 à 10h00 | Refusée | 12 crédits maximum (9 + 6 = 15) | 400 |
| 4 | Rim (redoublante) → O1, en ligne, lun. 18/01 à 10h00 | Refusée | Seuls les non-redoublants s'inscrivent en ligne (la secrétaire inscrit les redoublants) | 400 |
| 5 | Karim → O3, lun. 18/01 à 10h00 | Acceptée | Prérequis : 10,00 suffit | 201 |
| 6 | Lina → O3, lun. 18/01 à 10h00 | Refusée | Prérequis : 9,99 ne suffit pas | 400 |
| 7 | Sami → O4 (jeudi 8h, comme « Web avancé »), lun. 18/01 à 10h00 | Refusée | Deux options au même jour et à la même heure | 400 |
| 8 | Sami → O6, lun. 18/01 à 10h00 | Refusée | Option pleine, pas de liste d'attente | 409 |
| 9 | Sami (Data) → O5, ven. 22/01 à 17h59 | Refusée | Réservation par parcours : 20 étudiants d'autres parcours déjà inscrits | 409 |
| 10 | Sami (Data) → O5, ven. 22/01 à 18h00 | Acceptée | À 18h00 précises, toutes les places s'ouvrent | 201 |
| 11 | Nadia (Réseaux) → O5, mer. 20/01 à 10h00 | Acceptée | Places réservées à son parcours | 201 |
| 12 | Sami → O7, mar. 19/01 à 12h00 | Refusée | Place libérée : compte encore comme occupée pendant 24 h | 409 |
| 13 | Sami → O7, mer. 20/01 à 10h16 | Acceptée | Les 24 h sont écoulées | 201 |
| 14 | Sami (désinscrit de O1 le lun. 18/01 à 9h30) → O1, lun. 18/01 à 10h00 | Refusée | Jamais de réinscription à une option quittée | 400 |
| 15 | Sami → O1, dim. 17/01 à 23h00 | Refusée | Avant l'ouverture (lun. 18/01 à 9h00) | 400 |
| 16 | Sami → O1, ven. 05/02 à 18h01 | Refusée | Après la clôture | 400 |
| 17 | Sami → O1, ven. 05/02 à 18h00 pile | À confirmer | Question ouverte 1 | — |
| 18 | Sami → O7, mer. 20/01 à 10h15 pile | À confirmer | Question ouverte 2 | — |
| 19 | Sami (déjà inscrit à O1) → O1, lun. 18/01 à 10h00 | À confirmer | Question ouverte 3 | — |

**Codes HTTP (choix d'équipe).** 400 : la demande ne respecte pas une règle d'inscription
(éligibilité, période, prérequis, crédits, créneau, option quittée). 409 : la demande est correcte
mais l'état de l'option l'empêche (pleine, places réservées, place libérée depuis moins de 24 h) ;
elle peut réussir plus tard.

## Critères d'acceptation

- [ ] Étant donné que Sami a 6 crédits et que « Machine Learning » (3 crédits, lundi 10h) a des places libres,
  quand il s'inscrit le lundi 18 janvier 2027 à 10h00, alors l'inscription est confirmée immédiatement
  et son total passe à 9 crédits.
- [ ] Étant donné que Omar a 9 crédits, quand il s'inscrit à « Cloud » (6 crédits) le lundi 18 janvier à 10h00,
  alors l'inscription est refusée avec le motif « 12 crédits d'options maximum ».
- [ ] Étant donné que Lina a 9,99 en Bases de données, quand elle s'inscrit à « Big Data » le lundi 18 janvier à 10h00,
  alors l'inscription est refusée avec le motif « prérequis non satisfait ».
- [ ] Étant donné que Sami a « Web avancé » le jeudi à 8h00, quand il s'inscrit à « Cryptographie » (jeudi 8h00)
  le lundi 18 janvier à 10h00, alors l'inscription est refusée avec le motif « conflit de créneau ».
- [ ] Étant donné que « Statistiques » a 30 inscrits sur 30 places, quand Sami s'inscrit le lundi 18 janvier à 10h00,
  alors l'inscription est refusée avec le motif « option complète ».
- [ ] Étant donné que « Sécurité réseau » (parcours Réseaux) compte 20 inscrits d'autres parcours,
  quand Sami (parcours Data) s'inscrit le vendredi 22 janvier 2027 à 17h59, alors l'inscription est refusée
  avec le motif « places réservées au parcours Réseaux ».
- [ ] Étant donné que Sami a libéré une place de « Gestion de projet » le mardi 19 janvier à 10h15,
  quand un autre étudiant s'inscrit le mardi 19 janvier à 12h00 alors que l'option était pleine,
  alors l'inscription est refusée avec le motif « option complète ».
- [ ] Étant donné que Sami s'est désinscrit de « Machine Learning », quand il s'y réinscrit,
  alors l'inscription est refusée avec le motif « réinscription impossible à une option quittée ».
- [ ] Étant donné que les inscriptions ferment le vendredi 5 février 2027 à 18h00, quand Sami s'inscrit
  le vendredi 5 février à 18h01, alors l'inscription est refusée avec le motif « inscriptions closes ».

## Questions ouvertes

1. **Ligne 17 :** à 18h00 pile le 5 février, l'inscription est-elle encore possible ? Le client dit « ferment à 18h00 précises »
   (n°14). Hypothèse : fermé à 18h00, la dernière inscription possible est à 17h59.
2. **Ligne 18 :** à 10h15 pile, la place libérée est-elle disponible ? Le client dit « redevient disponible le mercredi 20 janvier à 10h15 » (n°11).
   Hypothèse : oui, disponible dès 10h15 (24 h écoulées).
3. **Ligne 19 :** un étudiant déjà inscrit à une option peut-il s'y inscrire encore ? Le client ne le dit pas. Hypothèse :
   refusée avec le motif « déjà inscrit » (409).
4. **Rappel :** le minimum de 9 crédits se vérifie à la clôture (n°5), pas à l'inscription : ce n'est pas un motif de refus ici.
5. **Hors de cette story :** l'inscription par la secrétaire (redoublants) et par le responsable pédagogique (équivalence du prérequis).
