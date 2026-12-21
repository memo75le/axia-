# Navigation et paramètres AXIA

## Structure commune

- Barre supérieure : retour AXIA, recherche `Ctrl+K`, sélecteur d’espace, notifications,
  aide et menu de profil.
- Sidebar : accueil, produits/services, workspaces, analytique, automatisations, sécurité
  et opérations. Les fonctions encore sans route restent désactivées et signalées.
- Navigation de plateforme : au plus sept entrées, avec fil d’Ariane limité à trois niveaux.
- Navigation mobile : barre inférieure à cinq entrées et tiroir latéral.
- Navigation secondaire : vue d’ensemble, détail, historique et paramètres.

La palette de commande recherche le catalogue des plateformes et supporte `Ctrl+K`, `?`,
`G` puis `D/P/S`, et `Échap`. Les menus natifs gardent leur navigation clavier et leurs
états focus visibles.

## Niveaux de paramètres

Les cinq niveaux publiés par chaque plateforme sont Personnel, Espace/Projet, Organisation,
Système et Module/Plateforme. Seuls les paramètres de Module/Plateforme sont modifiables
dans ce socle, par `system:operate` car ces options sont globales; ils sont volatils en mémoire.
L'indicateur activé ne démarre ni ne déploie un service. Les autres niveaux sont explicitement
non connectés et ne stockent aucune donnée.

## Accès et limites

`GET /api/v1/navigation` retourne les entrées globales filtrées selon le rôle actif.
`GET /api/v1/platforms/{code}/navigation/menu` filtre les entrées de plateforme et expose
`can_manage` sans révéler les paramètres. Les actions d’écriture restent vérifiées par les
routes API, indépendamment de ce qui est visible dans l’interface.

Recherche de documents/utilisateurs/actions, espaces réels, notifications, aide, billing,
support, préférences personnelles, sécurité d’organisation et accès par environnement ne
sont pas encore connectés. Aucun lien désactivé n’implique que le service existe.
