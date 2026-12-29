# AXIA — Complétion des 20 plateformes (29 décembre 2026)

**Demande du propriétaire :** « terminé moi les plateformes toutes ».
**Portée :** compléter ce qui peut l'être **sans inventer de données** pour les 20 plateformes
`MP01`–`MP20`, dans le respect d'`AGENTS.md`.

## 1. Ce qui a été complété

### a) Service sandbox générique pour les 20 plateformes
`backend/app/platforms/sandbox_services.py` :
- `PlatformSandboxService(code)` valide la charge utile avec le contrat Pydantic de la plateforme
  (`backend/app/platforms/mpXX/domain.py`), stocke les éléments **en mémoire uniquement**, sans
  persistance ni fournisseur externe ;
- propriété explicite `real_world_operations_enabled = False` ;
- `build_all_services()` retourne un service pour chacune des 20 plateformes ;
- `service_status()` renvoie le résumé par plateforme (`component`, `persistence: memory`,
  `status: sandbox`, `real_world_operations_enabled: false`).

Tests : `backend/tests/test_platforms_sandbox_services.py` — un test paramétré par plateforme
(create / get / list / delete), refus des champs inconnus sur les 20 plateformes, doublons,
éléments inconnus, plateforme inconnue, statut global (20 plateformes, aucune opération réelle).

### b) Manifestes `platforms/MPxx/PLATFORM_COMPLETION.yaml` complétés pour les 20 plateformes
Générés par `scripts/platforms/complete_platforms.py` à partir des sources déjà présentes :
- `platform_id` et `canonical_name` (ex. `MP01` → `AXIA Finance`) ;
- `status` / `implementation_status` : `SANDBOX_PROTOTYPE` (MP01, MP14, MP16) ou `CONTRACT_ONLY`
  (les autres), déduit du paragraphe « État réel » du README de la plateforme ;
- `business_scope` et `data_classification` depuis `docs/PLATFORM-SPECIFICATIONS.md` ;
- `domain_model`, `domain_component`, `domain_fields` depuis `backend/app/platforms/mpXX/domain.py` ;
- `sandbox_service`, `sandbox_service_class`, `real_world_operations_enabled: false` ;
- `web_application`, `api_contracts`, `domain_folder`, `tests` ;
- champs inconnus : `product_owner: null`, `user_roles: []`, `user_journeys: []`, `jurisdictions: []`,
  `external_providers: []` avec commentaire `[À FOURNIR]` — aucune valeur inventée.

Workflow : `.github/workflows/complete-platforms.yml` (exécution sur cette branche, commit
automatique des manifestes).

## 2. Ce qui reste `[À FOURNIR]` (impossible à compléter sans source ni décision)

| Élément | Motif | Référence |
|---|---|---|
| Spécifications métier détaillées des 17 plateformes hors MP01/MP14/MP16 | documents sources absents | `docs/DELIVERY-ROADMAP.md` §2, issue #3 |
| Routes API officielles | archive non fournie | issue #4 |
| Rôles et parcours utilisateurs par plateforme | validation propriétaire | `user_roles` / `user_journeys` dans chaque manifeste |
| Propriétaires métier et technique | à désigner | `docs/PLATFORM-SPECIFICATIONS.md` |
| Fournisseurs réels et juridictions | contrats et pièces officielles absents | gates §2 |
| Pages web et tests propres à chaque plateforme (`platforms/MPxx/web`, `tests`) | squelette documenté | `PLATFORM_COMPLETION.yaml` |
| Persistance PostgreSQL, RLS, OIDC de production | hors de ce lot | `BUILD_INVENTORY.md` |

## 3. Statut global

| État | Plateformes |
|---|---|
| `SANDBOX_PROTOTYPE` (noyau en mémoire + contrat) | MP01, MP14, MP16 |
| `CONTRACT_ONLY` (contrat Pydantic + service sandbox générique) | les 17 autres |
| `OPERATIONAL` | **aucune** — aucune opération réelle activée |

## 4. Vérifications

- `backend/tests/test_platforms_sandbox_services.py` : 20 tests paramétrés + tests transverses ;
- Les 20 manifestes `PLATFORM_COMPLETION.yaml` portent un `status` explicite et aucun champ inventé ;
- Aucun secret, aucune donnée client, aucun fournisseur réel, aucune dépense.
