# Politique de sécurité AXIA

## Signaler une vulnérabilité

Ne pas ouvrir d'issue publique pour une vulnérabilité. Contacter le propriétaire du dépôt
(`memo75le`) en privé avec : la zone concernée, les étapes de reproduction, l'impact estimé et,
si possible, une proposition de correction. Aucun secret réel ne doit être joint au signalement.

Délai indicatif : réponse sous 72 heures ouvrées. Aucun engagement de prime n'est défini à ce jour
`[À FOURNIR]`.

## Périmètre

- Code et documentation de ce dépôt (`memo75le/axia-`).
- Applications de démonstration et socle backend qui s'y trouvent.
- Ne sont **pas** couverts : les environnements de production (aucun n'est déployé), les
  fournisseurs tiers et les services juridiquement non validés.

## Principes appliqués

- Aucun secret dans le frontend, la documentation ou les commits ; secrets en variables
  d'environnement ou coffre (voir `docs/operations/secrets-and-environments.md`).
- HTTPS obligatoire en production ; CSP adaptée aux ressources réelles.
- Autorisation côté serveur à refus par défaut (`backend/app/core/authorization.py`), JWT RS256
  (`backend/app/core/authentication.py`).
- Actions financières et sensibles désactivées tant que les prestataires et validations ne sont
  pas en place (`docs/SECURITY-BASELINE.md`).
- Journal d'audit protégé et rotation des secrets : exigences documentées, mise en œuvre à
  compléter `[À FOURNIR]`.

## Signalements connus et limites

- Aucun fournisseur OIDC de production n'est configuré ; les routes protégées répondent 503 sans
  lui.
- Aucune revue sécurité indépendante n'a encore été réalisée (issue #6).
- Aucune conformité (RGPD, PCI-DSS, BCEAO, CENTIF) n'est revendiquée sans preuve.
