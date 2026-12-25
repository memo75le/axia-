# AXIA — audit des fichiers de taille zéro

**Audit de référence :** branche `main`, commit `969205fb3ff773e49ae0b31c65f4a804e8d39f4a`. L'inventaire complet est dans `agents/business/empty-files-manifest.json`.

## Résultat

- 686 blobs de taille zéro trouvés dans l'arbre Git.
- 138 fichiers `.gitkeep` : marqueurs de dossiers intentionnels, à conserver.
- 2 fichiers `__init__.py` vides : marqueurs de paquet Python, à conserver sauf besoin prouvé.
- **546 fichiers candidats à compléter**, répartis comme suit :

- `py` : 438
- `tsx` : 1
- `json` : 11
- `js` : 2
- `yml` : 10
- `yaml` : 27
- `tf` : 3
- `1_COLLECTE` : 1
- `2_ANALYSE` : 1
- `3_DASHBOARDS` : 1
- `4_IA_PREDICTIVE` : 1
- `5_DATA_WAREHOUSE` : 1
- `1_BANQUES` : 1
- `2_TELECOMS` : 1
- `3_GOUVERNEMENTS` : 1
- `4_ENTREPRISES` : 1
- `1_RGPD` : 1
- `2_BCEAO` : 1
- `3_CENTIF` : 1
- `4_CONTRATS` : 1
- `5_PROPRIETE_INTELLECTUELLE` : 1
- `md` : 13
- `1_UNITAIRES` : 1
- `2_INTEGRATION` : 1
- `3_E2E` : 1
- `4_SECURITE` : 1
- `5_CHARGE` : 1
- `sh` : 8
- `conf` : 1
- `html` : 3
- `txt` : 2
- `go` : 1
- `java` : 1
- `kt` : 1
- `php` : 1
- `rs` : 1
- `swift` : 1
- `hcl` : 1
- `[sans extension]` : 1

## Règle de traitement

Ne pas remplacer tous les fichiers par des commentaires génériques. Pour chaque candidat : lire la source d'origine, le système 00–55, la spécification MP01–MP20 et les consommateurs du code ; identifier le contrat attendu ; implémenter uniquement ce qui est démontré ; ajouter tests et documentation. Si la spécification manque, produire un rapport `[À FOURNIR]` plutôt qu'inventer une logique.

## Ordre recommandé

1. Documentation, schémas JSON de localisation et modèles de communication non sensibles.
2. Modules métier avec spécification et tests disponibles.
3. Contrats d'API et modules de plateforme après vérification des routes sources.
4. Scripts shell, workflows CI, Terraform, Kubernetes et configurations de production en revue isolée ; ne jamais exécuter ni déployer automatiquement.
5. Modules Python du noyau KIMIA uniquement après vérification des dépendances et de l'architecture réelle.

Les 47 entrées sans extension ou à nom atypique sont ambiguës : ne pas les renommer, déplacer ou supprimer sans validation du propriétaire. Cet audit n'a supprimé ni déplacé aucun fichier.

## Statut

Cet inventaire est un point de départ, pas une déclaration de finalisation. Un fichier ne sera marqué terminé qu'après implémentation, test exécuté et revue.
