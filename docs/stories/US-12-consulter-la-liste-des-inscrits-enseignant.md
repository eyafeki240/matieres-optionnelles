# US-12 — Consulter la liste des inscrits à ses options

En tant qu'enseignant, je veux consulter la liste des étudiants inscrits à mes propres matières optionnelles afin de préparer mes cours et de connaître les étudiants de chaque groupe.

**Exigences liées :** `docs/exigences.md` §5.3 ; `responses.md` n°12 ; demandes D7 et D12.

## Critères d'acceptation

- [ ] Étant donné que l'enseignant enseigne l'option O1 et que Sami et Karim y sont inscrits, quand il consulte la liste des inscrits à O1, alors le système affiche Sami et Karim.
- [ ] Étant donné que l'option O2 appartient à un autre enseignant, quand l'enseignant tente de consulter la liste des inscrits à O2, alors le système refuse l'accès avec le code 403.
- [ ] Étant donné que la liste définitive doit être connue avant le premier cours, quand l'enseignant consulte ses options avant le début des cours, alors il peut consulter la liste définitive des inscrits à chacune de ses propres options.

## Questions ouvertes

- Aucune sur les droits d'accès : le client confirme que chaque enseignant consulte uniquement les inscrits de ses propres options et ne peut pas modifier les inscriptions (`responses.md`, réponse n°12).
