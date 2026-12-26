# Application du méga-dossier AXIA — 26 décembre 2026

## Objet

Ce document applique le fichier fourni `AXIA_MEGA_DOSSIER_NOTION.txt` au dépôt `memo75le/axia-`. Il complète les registres sans remplacer l'architecture déjà versionnée, sans recréer les systèmes 00–55 et sans transformer des spécifications historiques en fonctionnalités réelles.

## Référentiels canoniques à maintenir séparés

| Couche | Référence | Rôle |
|---|---|---|
| Espaces | AXIA Catalogue, AXIA Console, AXIA Console-Dev, AXIA Lab | Vitrine, espace client, espace interne et laboratoire |
| Entités commerciales | 12 entités | Structure juridique/commerciale du groupe |
| Plateformes | MP01–MP20 | Portefeuille de produits et domaines de service |
| Services transverses | 8 services | Capacités partagées entre plateformes |
| Systèmes | 00–55, soit 56 identifiants | Architecture interne de l'entreprise |
| Domaines métier | 27 domaines N2 | Référentiel métier fourni par le propriétaire du projet |
| Modèles IA | catalogue séparé de 27 noms | Moteurs potentiels, pas agents métier |
| Agents | cible actuelle de 3 413 profils | Profils à générer depuis des taxonomies validées |
| Parcours client | 13 phases | Parcours fonctionnel de bout en bout |

Les données structurées sont dans `architecture/enterprise/enterprise-reference.json`, `orchestration/agents/domains/registry-27.json` et `architecture/customer-journey/README.md`.

## Architecture et rattachements

- Les systèmes 00–55 sont conservés sous `architecture/`. Leur présence est vérifiée ; leur niveau d'implémentation reste celui de `architecture/README.md`.
- Les 20 plateformes MP01–MP20 restent les identifiants produit canoniques ; elles ne sont pas les systèmes 00–55.
- Les 8 services transverses et leurs liens candidats vers les systèmes reprennent la carte existante `docs/architecture/AXIA_SYSTEM_MAP_00_55.md`. Les liens sont candidats, pas des décisions de fusion.
- Les 12 entités commerciales sont enregistrées séparément. La source ne fournit pas une matrice complète entité → plateforme ; aucun rattachement n'est inventé.
- Les 27 domaines fournis par le propriétaire sont enregistrés au niveau N2. Les liens vers MPxx et systèmes restent à cartographier depuis les sources et composants vérifiés.
- Les 27 noms du catalogue de modèles restent distincts des 27 domaines N2. Aucun modèle n'est affecté arbitrairement à un domaine.
- Le parcours client conserve les 13 phases et leurs sous-domaines ; les chiffres et promesses commerciales présents dans les commentaires ne deviennent pas des règles de production.

## Invariants

1. MP01 AXIA Finance est l'unique autorité du grand livre, des paiements, transferts, remboursements et règlements.
2. Les autres plateformes et agents peuvent soumettre des demandes financières, mais ne créent pas de grand livre concurrent et n'écrivent pas directement dans le ledger.
3. Les identifiants externes ISCO-08, ESCO, O*NET et ROME restent dans leurs espaces de noms d'origine avec source, version, URI et date d'import.
4. Aucun code métier, métier, emploi ou compétence externe ne doit être inventé pour compléter les taxonomies.
5. Toute création de nœud métier reste au statut `propose` jusqu'à validation humaine.
6. Un README, un dossier, un contrat API, un prototype ou un test isolé ne prouve pas le déploiement ou l'exploitation.
7. Aucun paiement réel, fournisseur externe, modèle IA, agent autonome ou déploiement n'est activé par cette application documentaire.

## Sécurité : code historique non réutilisable tel quel

Le dossier source avertit lui-même que les exemples historiques ne sont pas prêts pour la production. Les éléments suivants doivent rester exclus des chemins exécutables tant qu'ils ne sont pas réécrits et testés :

- Connexion de démonstration qui accepte n'importe quel mot de passe et délivre un rôle GOLDEN.
- Secrets de remplacement codés en dur et valeurs par défaut de type `CHANGE_IN_PRODUCTION`.
- Soldes, KYC, IBAN, cartes, cours, rendements, transactions et réponses IA fictifs.
- Couches cryptographiques présentées comme Kyber ou XSalsa20 alors qu'elles sont simulées.
- Chiffrement réversible d'un mot de passe ; utiliser un hachage de mot de passe adapté, par exemple Argon2id, dans un flux d'authentification revu.
- Déploiement, publication d'application, intégrations Mobile Money et services tiers non vérifiés.

Le code historique doit être importé comme référence, puis réécrit par composants, avec tests, revue sécurité et preuves CI. Ne pas le copier dans les services actifs.

## Écarts à conserver visibles

- Le texte dit « 55 blocs » alors que la plage inclusive 00–55 contient 56 systèmes.
- L'ancienne somme N0–N5 donne 3 430 (1 + 27 + 27 + 540 + 2 700 + 135), alors que le registre cible actuel conserve 3 413. L'écart de 17 n'est pas résolu.
- Le « pool théorique 20 095 » est une capacité théorique de l'ancien texte, pas un nombre d'agents actifs ni une cible vérifiée.
- Le parcours d'inscription mentionne 11 plateformes alors que le registre d'entreprise en contient 20.
- Les extraits FastAPI indiquent le port 8000, tandis que la documentation historique indique localhost:8080 ; les contrats et ports effectifs doivent être vérifiés dans le dépôt avant usage.
- Les chiffres et versions des taxonomies cités dans le dossier sont des valeurs rapportées par la source, non revalidées ici.
- Le dossier mentionne des estimations de taille d'arborescence (environ 2 570 dossiers et 15 689 fichiers) ; elles ne sont pas considérées comme un inventaire du dépôt actuel.

## Références GitHub

- `architecture/README.md` — état des systèmes 00–55.
- `docs/architecture/AXIA_SYSTEM_MAP_00_55.md` — nomenclature et liens transverses candidats.
- `docs/PLATFORM-REGISTRY.md` — registre MP01–MP20 et statuts réels.
- `docs/STATUS-REAL.md` — état réel du socle et limites.
- `orchestration/README.md` — moteur de référence, cible 3 413, garde-fous.
- `orchestration/models/catalog-27.json` — 27 noms de modèles, aucun téléchargement vérifié.
- `orchestration/agents/registry-target.json` — schéma cible des profils et écart 3 430/3 413.

## Prochaines tranches de réalisation

1. Construire la matrice de correspondance 27 domaines ↔ MP01–MP20 ↔ systèmes 00–55, avec preuves et validation humaine.
2. Importer les référentiels ISCO-08, ESCO, O*NET et ROME dans des espaces de noms séparés.
3. Générer les profils métier à partir des données importées ; ne pas générer les 3 413 profils depuis des noms seuls.
4. Relier chaque phase du parcours client à des contrats API réellement présents et à des tests de bout en bout.
5. Remplacer progressivement les démonstrations historiques par des composants sûrs, sans activer les opérations réelles.

## Traçabilité

Source primaire de cette application : fichier fourni dans la conversation `AXIA_MEGA_DOSSIER_NOTION.txt`, version indiquée au 26 décembre 2026. Cette PR ajoute les registres et garde-fous d'application ; elle ne déclare pas l'entreprise achevée.
