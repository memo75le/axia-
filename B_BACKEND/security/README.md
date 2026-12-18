# Sécurité backend

Exigences minimales à implémenter et tester :
- Authentification distincte de l'autorisation.
- RBAC/ABAC selon le modèle métier validé.
- Isolation des tenants et des données.
- TLS en transit et chiffrement au repos selon les services.
- Rotation et stockage externe des secrets.
- Validation stricte des entrées, protections anti-abus et quotas.
- Journaux d'audit sans secrets ni données sensibles inutiles.
- Sauvegardes, restauration testée et plan de réponse aux incidents.

Les exigences réglementaires financières, paiement, assurance et données seront validées avec les responsables compétents avant mise en production.
