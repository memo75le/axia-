# AXIA Imperium Kimia Global

**AXIA** est un projet d'écosystème technologique et de services conçu avec une priorité africaine. Son ambition est de relier des plateformes numériques, des applications, des services métier et des outils d'intelligence artificielle dans une architecture cohérente.

> **Statut : projet en construction.** Ce dépôt contient des registres, des prototypes et des fondations logicielles. Ce dépôt ne prouve pas la mise en production, l'agrément, la connexion ou la disponibilité publique de toutes les activités.

## Identité et périmètre

- **Nom du projet :** AXIA Imperium Kimia Global
- **Marque publique :** AXIA
- **Approche :** écosystème multi-services, modulaire et interopérable
- **Priorité géographique :** Afrique, avec un pilote envisagé au Congo
- **Principe :** livrer des composants testés, traçables et activés progressivement

## Architecture de l'écosystème

Le registre technique distingue :
- **20 plateformes publiques** (MP01 à MP20) ;
- **4 pôles internes** de gouvernance ;
- **12 entités métier** répertoriées séparément des plateformes ;
- un catalogue source de **385 services canoniques** et **35 microservices référencés**. Ces volumes ne signifient pas que tous les services sont déployés.

## Les 20 plateformes

1. AXIA Finance
2. AXIA Assurance
3. AXIA Santé
4. AXIA Science
5. AXIA Éducation
6. AXIA Territoire
7. AXIA Tech
8. AXIA Intelligence
9. AXIA Connect
10. AXIA Industrie
11. AXIA Énergie
12. AXIA Défense
13. AXIA Planète
14. AXIA Mobilité
15. AXIA Média
16. AXIA Commerce
17. AXIA État
18. AXIA Social
19. AXIA Loisirs
20. AXIA Exploration

Les quatre pôles sont des regroupements internes et ne remplacent pas les marques ni les plateformes publiques.

## Priorités techniques

- Registres canoniques des plateformes, entités, services et agents.
- API et contrats de services documentés.
- Identité, contrôle d'accès, sécurité et audit.
- Orchestration locale déterministe des agents spécialisés et journal d'audit.
- Garde-fous de consommation de tokens par tâche, agent et budget global (sans appel fournisseur activé).
- Connecteurs externes isolés derrière des adaptateurs.
- Mesure des tokens, budgets, quotas et coûts avant tout appel payant.
- Tests automatisés et intégration continue.
- Applications web et mobiles progressivement reliées aux services.

## Sécurité et transparence

- Les fournisseurs IA externes restent désactivés par défaut.
- Aucun secret ou jeton d'accès ne doit être commité.
- Les paiements réels restent désactivés tant que les contrats, autorisations et contrôles nécessaires ne sont pas réunis.
- Les prototypes locaux ne sont pas des services de production.
- Aucun déploiement payant sans approbation explicite.

## État des livraisons

Consulter [la feuille de route et le tableau de maturité](docs/ROADMAP-AND-MATURITY.md). Ils distinguent les éléments documentés, codés, testés, intégrés et déployés.

## Développement

Node.js 20 ou supérieur :

```bash
npm test
npm run check
```

Les changements sont livrés par tranches avec tests et limites documentées. Une pull request ouverte ou un test réussi ne signifie pas que la fonctionnalité est fusionnée ou déployée.
