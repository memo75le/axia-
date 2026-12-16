# AXIA — feuille de route et maturité

## Règle de mesure

Le pourcentage de maturité mesure la **couverture du dépôt par rapport au périmètre global annoncé**, pas la valeur de l'entreprise, son chiffre d'affaires, son statut juridique ni sa disponibilité commerciale. Un registre n'équivaut pas à un service opérationnel.

Chaque élément progresse par étapes : **décrit → spécifié → codé → testé → intégré → déployé → exploité**. Le niveau annoncé doit être démontré par une preuve vérifiable.

## Périmètre de référence

| Domaine | Cible connue | Preuve disponible | Limite actuelle |
|---|---:|---|---|
| Plateformes publiques | 20 | Registre et tests de cohérence | Pas 20 backends indépendants |
| Pôles internes | 4 | Affectations vérifiées | Gouvernance à formaliser |
| Entités métier | 12 | Registre et portail préparatoire | Pas de preuve d'immatriculation ou d'activité effective |
| Catalogue de services | 385 canoniques | Import du classeur source | Les statuts du classeur ne prouvent pas un branchement |
| Microservices | 35 référencés | Registre et volumes source | Déploiement non réalisé |
| Agents IA | Profils spécialisés documentés | Instructions et registres | Runtime multi-agent et fournisseurs non activés |
| Runtime | API locale et file persistante en développement | Tests sur PR dédiée | Pas de production, d'authentification Internet ou de file distribuée |
| Paiements | Sandbox puis intégrations contractuelles | Registre de connecteurs et garde-fous | Aucun paiement live |

## Jalons

### J1 — identité et registres
- [x] Distinguer les 20 plateformes, 4 pôles et 12 entités.
- [x] Importer le catalogue source en séparant les variantes.
- [x] Présenter l'identité du projet et ses limites dans le README.
- [ ] Publier un glossaire commun et résoudre les écarts documentaires sans inventer de données.

### J2 — fondations logicielles
- [x] Registres versionnés et tests de validation.
- [x] Première bibliothèque fonctionnelle de suivi UTM.
- [x] File de tâches locale persistante et API HTTP de développement sur PR.
- [x] Corriger les expressions de routage HTTP dans le runtime local.
- [ ] Valider les cas d'erreur et la suite CI sur la dernière version.
- [ ] Ajouter authentification, autorisation, journalisation et stockage transactionnel avant exposition réseau.

### J3 — orchestration IA contrôlée
- [ ] Contrat fournisseur neutre (Gemini, OpenAI, Anthropic et autres).
- [ ] Adaptateurs avec secrets côté serveur uniquement.
- [ ] Mesure des tokens et estimation des coûts par tâche et par agent.
- [ ] Budgets stricts, quotas, coupe-circuit et approbation humaine.
- [ ] Tests simulés sans appels externes, puis activation réelle uniquement après accord.

### J4 — services métier
- [ ] Implémenter les API métier une par une depuis le catalogue canonique.
- [ ] Ajouter contrats, validations, tests et journalisation.
- [ ] Séparer les environnements local, test, sandbox et production.
- [ ] Obtenir les partenaires et autorisations requis avant les fonctions réglementées.

### J5 — produits et déploiement
- [ ] Construire les interfaces web et mobiles reliées à de vrais services.
- [ ] Mettre en place observabilité, sauvegardes, reprise et gestion d'incidents.
- [ ] Revue de sécurité indépendante.
- [ ] Déploiement pilote après validation humaine et budgétaire.

## Mesure honnête du progrès

Ne pas afficher un pourcentage arbitraire. Pour annoncer 10 %, il faut un inventaire complet des livrables pondérés et marquer chaque élément uniquement avec une preuve vérifiable. Les documents, prototypes, tests, intégrations et déploiements ont des poids différents.

**État de cette version :** plusieurs registres et tranches logicielles existent dans des branches et pull requests ouvertes. Certaines livraisons restent non fusionnées ; les services externes, les paiements live et l'infrastructure de production ne sont pas activés.
