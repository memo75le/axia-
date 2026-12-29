# Fiche de remplissage — AXIA-VAULT-NEURAL

> Statut initial : SECURITY_CRITICAL. Fiche de travail, pas preuve de fonctionnalité opérationnelle.

## Identité
- **Composant :** KIMIA Vault / Neural / SPOKER
- **Cible :** `ai/KIMIA-VAULT-NEURAL-SPOKER-SPEC.md`
- **Source Notion :** KIMIA Vault Neural System / SPOKER
- **Statut :** SECURITY_CRITICAL
- **Responsable :** à attribuer après validation

## Objectif
Auditer les primitives simulées (XSalsa20, Kyber, BLAKE3) et la réalité des protections.

## Périmètre et garde-fous
Ne jamais exposer une primitive simulée comme cryptographie réelle; remplacer par bibliothèques standard auditées ou désactiver.

## Exigences à remplir
Threat model; KDF; chiffrement; stockage clés; rotation; anti-rejeu; audit; récupération.

## Dépendances à documenter
- Composants parents/enfants et propriétaires.
- API, événements, modèles de données et versions.
- Dépendances internes et externes, licences et disponibilité.
- Gestion des erreurs, reprise, observabilité et compatibilité.

## Sécurité et conformité
- Authentification et autorisation au moindre privilège.
- Classification des données et règles de conservation.
- Gestion des secrets hors du dépôt.
- Menaces, abus, journalisation et audit.
- Validation humaine obligatoire pour les opérations sensibles.

## Tests et preuves exigés
Vecteurs officiels; tests crypto; fuzzing; pentest; revue indépendante.
- Commit et fichiers livrés :
- CI / logs expurgés :
- Environnement testé :
- Preuve d'intégration :
- Validateur et date :

## Critères d'acceptation
- [ ] Sources exactes et versionnées.
- [ ] Toutes les exigences reliées à un livrable.
- [ ] Code réel, sans faux résultat ni placeholder critique.
- [ ] Tests reproductibles réussis.
- [ ] Dépendances et sécurité revues.
- [ ] Intégration démontrée.
- [ ] Documentation d'exploitation et retour arrière.
- [ ] Revue humaine enregistrée.

## Questions ouvertes
- [ ] Inventaire exhaustif des sous-pages, blocs et pièces jointes consulté.
- [ ] Décisions contradictoires résolues sans inventer de données.
- [ ] Responsable et priorité confirmés.

## Historique
| Date | Événement | Référence |
|---|---|---|
| 2026-12-26 | Création de la fiche initiale | PR #58 |
