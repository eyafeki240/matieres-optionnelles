# Exigences — Inscription aux matières optionnelles

**Sujet 15 — Inscription aux matières optionnelles**  
**Équipe :** Fatma Ben Hamouda, Eya Feki, Takwa Kebayer, Sywar Ajbouni  
**Version :** 2

## 1. Objectif du système

Le système permet aux étudiants de 3e année de s’inscrire en ligne aux matières optionnelles du second semestre, tout en respectant les règles définies par le responsable pédagogique.

Il vise notamment à empêcher les échanges de places entre étudiants et à gérer équitablement les places réservées aux différents parcours.

## 2. Utilisateurs et rôles

- **Étudiant non redoublant de 3e année :** consulte les options et s’inscrit ou se désinscrit en ligne.
- **Secrétaire :** inscrit les étudiants redoublants, en appliquant les mêmes règles d’inscription que pour les autres étudiants.
- **Responsable pédagogique :** gère l’offre, suit les inscriptions et peut inscrire lui-même un étudiant qui possède une équivalence du prérequis.
- **Enseignant :** consulte la liste des étudiants inscrits à ses propres options, sans pouvoir modifier les inscriptions.

## 3. Périmètre fonctionnel

Le système permet de :

- consulter les options proposées ;
- inscrire et désinscrire un étudiant pendant la période autorisée ;
- vérifier les prérequis, les crédits, les créneaux, les places disponibles et les règles de réservation par parcours ;
- gérer l’offre des options ;
- consulter les listes d’inscrits et les statistiques réservées au responsable pédagogique ;
- importer depuis la scolarité les données des étudiants, leurs parcours et leurs notes de 2e année.

## 4. Règles d’inscription et de désinscription

### 4.1 Période et personnes autorisées

- Les inscriptions ouvrent le lundi 18 janvier 2027 à 9h00.
- Les inscriptions et les désinscriptions ferment le vendredi 5 février 2027 à 18h00 précises.
- Seuls les étudiants de 3e année non redoublants s’inscrivent en ligne.
- Les étudiants redoublants sont inscrits par la secrétaire.
- La secrétaire applique les mêmes règles d’inscription que les autres étudiants.
- Le responsable pédagogique peut inscrire lui-même un étudiant qui possède une équivalence du prérequis. Toutes les autres règles s’appliquent également à cette inscription.

### 4.2 Conditions d’inscription

Une inscription est confirmée immédiatement si elle respecte toutes les règles. Sinon, elle est refusée avec le motif.

- Une option peut exiger un prérequis : une note d’au moins 10/20 dans une matière de 2e année. Une note de 10,00 est acceptée ; une note de 9,99 ne l’est pas.
- Une option vaut 3 ou 6 crédits.
- Un étudiant ne peut jamais dépasser 12 crédits d’options.
- À la clôture, un étudiant doit avoir au moins 9 crédits d’options.
- Un étudiant ne peut pas choisir deux options ayant le même jour et la même heure.
- Une inscription est refusée si l’option n’a plus de places disponibles.
- Il n’y a pas de liste d’attente : les places sont attribuées selon le principe « premier arrivé, premier servi ».

### 4.3 Places réservées par parcours

- Chaque option appartient à un parcours.
- Jusqu’au vendredi 22 janvier 2027 à 18h00, les 10 dernières places de chaque option sont réservées aux étudiants de son parcours.
- Avant cette heure, une option de 30 places ne peut donc pas accueillir plus de 20 étudiants des autres parcours.
- À 18h00 précises le vendredi 22 janvier, toutes les places deviennent accessibles aux étudiants de tous les parcours.

### 4.4 Désinscription et libération des places

- Un étudiant peut se désinscrire d’une option jusqu’à la clôture des inscriptions.
- Pour changer d’option, il doit d’abord se désinscrire, puis s’inscrire à une autre option.
- Une place libérée par une désinscription ne redevient disponible que 24 heures plus tard.
- Pendant ces 24 heures, la place compte encore comme occupée par l’étudiant qui s’est désinscrit, y compris pour la limite des places accessibles aux étudiants des autres parcours.
- Un étudiant ne peut jamais se réinscrire à une option qu’il a quittée.
- Après la clôture, aucune inscription ni désinscription n’est possible.

## 5. Gestion de l’offre et suivi des inscriptions

### 5.1 Gestion de l’offre

Seul le responsable pédagogique peut gérer l’offre des options.

Il peut :

- créer une option en précisant son parcours, son enseignant, son nombre de places, ses crédits, son créneau et son éventuel prérequis ;
- modifier le nombre de places, sans jamais le réduire en dessous du nombre d’inscrits ;
- fermer une option à la clôture si elle compte moins de 8 inscrits.

### 5.2 Suivi des inscriptions

Seul le responsable pédagogique peut consulter les statistiques suivantes :

- pour chaque option : le nombre d’inscrits, le taux de remplissage (nombre d’inscrits ÷ nombre de places, en pourcentage) et le nombre de désinscriptions ;
- pour le département : le nombre d’étudiants ayant moins de 9 crédits d’options.

### 5.3 Consultation par les enseignants

Chaque enseignant peut consulter la liste des étudiants inscrits à ses propres options. Il ne peut pas modifier les inscriptions.

## 6. Hors périmètre

- Le choix des options par ordre de préférence avec affectation automatique n’est pas prévu dans la première version.

## 7. Questions ouvertes

- **Affichage dans l’emploi du temps :** le système doit-il afficher les options choisies dans l’emploi du temps de l’étudiant ? Le client indique que la décision n’est pas encore prise.
- **Import des données :** le client confirme que les étudiants, leurs parcours et leurs notes de 2e année seront importés depuis la scolarité, mais le mécanisme d’import n’est pas précisé.

## 8. Changements depuis la version 1

1. Les règles d’éligibilité sont précisées : seuls les étudiants de 3e année non redoublants s’inscrivent en ligne ; la secrétaire inscrit les redoublants.
2. Les règles d’inscription sont détaillées : prérequis, crédits, créneaux, capacité, priorité « premier arrivé, premier servi » et absence de liste d’attente.
3. Les règles de désinscription et de disponibilité des places sont précisées, notamment le délai de 24 heures avant qu’une place libérée redevienne disponible.
4. Les rôles et les droits sont clarifiés : la secrétaire inscrit les redoublants, le responsable pédagogique gère l’offre et consulte les statistiques, et les enseignants consultent les inscrits de leurs options.
5. Les dates d’ouverture et de clôture, ainsi que la réservation temporaire des places par parcours, sont précisées.
6. Les statistiques à consulter par le responsable pédagogique et la règle de fermeture des options ayant moins de 8 inscrits sont ajoutées.
