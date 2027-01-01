# Documentation des plateformes AXIA

**Référence :** registre technique global AXIA, version de travail 1.0 du 18 décembre 2026.  
**Dépôt :** `memo75le/axia-`  
**Statut de ce lot :** documentation source versionnée ; aucune publication web n'est effectuée par cette PR.

## Règles de lecture

- Les 20 plateformes sont des domaines produits ; les 12 entités commerciales et les systèmes historiques 00–55 sont des registres distincts.
- Les états ci-dessous reprennent le registre de référence. Ils ne signifient jamais qu'un service est exploitable en production.
- Aucun endpoint, partenaire, tarif, parcours métier, pays disponible ou engagement commercial n'est inventé.
- Les références API restent marquées **BLOCKED** tant que l'archive officielle des routes et simulations n'est pas fournie et auditée.
- Les opérations financières, paiements, transferts, crédit, investissement, KYC décisionnel et intégrations réglementées restent désactivés.

## Catalogue

| ID | Plateforme | Pôle | État de référence | Documentation |
|---|---|---|---|---|
| MP01 | AXIA Finance | Pôle A — Finance et services économiques | `IN_DEVELOPMENT` | [Ouvrir](./MP01.md) |
| MP02 | AXIA Assurance | Pôle A — Finance et services économiques | `PLANNED` | [Ouvrir](./MP02.md) |
| MP03 | AXIA Santé | Pôle B — Humain, savoir et société | `PLANNED` | [Ouvrir](./MP03.md) |
| MP04 | AXIA Science | Pôle B — Humain, savoir et société | `PLANNED` | [Ouvrir](./MP04.md) |
| MP05 | AXIA Éducation | Pôle B — Humain, savoir et société | `PLANNED` | [Ouvrir](./MP05.md) |
| MP06 | AXIA Territoire | Pôle C — Territoires, technologies et industrie | `PLANNED` | [Ouvrir](./MP06.md) |
| MP07 | AXIA Tech | Pôle C — Territoires, technologies et industrie | `PLANNED` | [Ouvrir](./MP07.md) |
| MP08 | AXIA Intelligence | Pôle C — Territoires, technologies et industrie | `PLANNED` | [Ouvrir](./MP08.md) |
| MP09 | AXIA Connect | Pôle D — Réseaux, souveraineté et communication | `PLANNED` | [Ouvrir](./MP09.md) |
| MP10 | AXIA Industrie | Pôle C — Territoires, technologies et industrie | `PLANNED` | [Ouvrir](./MP10.md) |
| MP11 | AXIA Énergie | Pôle C — Territoires, technologies et industrie | `PLANNED` | [Ouvrir](./MP11.md) |
| MP12 | AXIA Défense | Pôle D — Réseaux, souveraineté et communication | `PLANNED` | [Ouvrir](./MP12.md) |
| MP13 | AXIA Planète | Pôle C — Territoires, technologies et industrie | `PLANNED` | [Ouvrir](./MP13.md) |
| MP14 | AXIA Mobilité | Pôle C — Territoires, technologies et industrie | `IN_DEVELOPMENT` | [Ouvrir](./MP14.md) |
| MP15 | AXIA Média | Pôle D — Réseaux, souveraineté et communication | `PLANNED` | [Ouvrir](./MP15.md) |
| MP16 | AXIA Commerce | Pôle A — Finance et services économiques | `IN_DEVELOPMENT` | [Ouvrir](./MP16.md) |
| MP17 | AXIA État | Pôle D — Réseaux, souveraineté et communication | `PLANNED` | [Ouvrir](./MP17.md) |
| MP18 | AXIA Social | Pôle B — Humain, savoir et société | `PLANNED` | [Ouvrir](./MP18.md) |
| MP19 | AXIA Loisirs | Pôle A — Finance et services économiques | `PLANNED` | [Ouvrir](./MP19.md) |
| MP20 | AXIA Exploration | Pôle B — Humain, savoir et société | `PLANNED` | [Ouvrir](./MP20.md) |

## Services transverses

Les plateformes consomment les services partagés sans créer de doublons fonctionnels :

1. AXIA ID — identité, authentification, sessions et autorisations.
2. AXIA Gateway — entrée API, routage, contrôle d'accès et quotas.
3. AXIA Data — gouvernance, accès aux données et politiques.
4. AXIA AI Studio — intégration des modèles, agents, prompts et évaluations.
5. AXIA Search — indexation et recherche.
6. AXIA Notify — notifications et événements sortants.
7. AXIA Documents — stockage, génération, versionnement et accès documentaire.
8. AXIA Audit & Security — journaux, sécurité, alertes et preuves.

**Finance :** MP01 AXIA Finance est l'autorité technique partagée du grand livre et des paiements. AXIA Banques est le propriétaire métier des services bancaires ; KimiaPay est son application cliente. Les autres plateformes ne doivent pas créer de grand livre concurrent.

## Publication

Cette documentation est prête à être branchée sur un générateur statique. Le choix du générateur, le domaine et la publication GitHub Pages restent hors de ce lot. Aucun workflow de publication n'est activé ici.
