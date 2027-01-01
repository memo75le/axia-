# AXIA — composants natifs C++ (C++20)

Ce dossier regroupe les composants natifs écrits en C++ pour renforcer le socle AXIA là où
Python seul n'apporte pas la garantie ou la performance voulue. Tout reste dans les règles du
dépôt (`AGENTS.md`) : aucune donnée inventée, aucune opération réelle activée, aucun secret,
aucun déploiement.

## Composants

| Composant | Rôle | Statut |
|---|---|---|
| `settings_engine/` | Registre de paramètres des plateformes : lecture d'un fichier `.def`, validation, résolution par niveau (Personnel > Espace > Organisation > Système > Module), CLI `axia-settings`. Répond à l'issue #64 et à `docs/NAVIGATION-SETTINGS.md`. | IMPLEMENTED (en attente de CI) |
| `ledger_invariants/` | Contrôles d'invariants du grand livre de MP01 AXIA Finance en 128 bits : montants strictement positifs, comptes distincts, clé d'idempotence unique, équilibre par devise, cumuls sans débordement. | IMPLEMENTED (en attente de CI) |
| `tools/` | `axia-gen-params` : génère un gabarit déterministe de N paramètres par plateforme (ex. 86 000) au format `.def`, tous marqués `SCAFFOLD_ONLY` et `[À FOURNIR]`, puis vérifie le résultat avec le moteur. | IMPLEMENTED (en attente de CI) |

## Construire et tester

Prérequis : CMake ≥ 3.20 et un compilateur C++20 (g++ ≥ 11 ou clang++ ≥ 14).

```bash
cmake -S native/cpp -B native/cpp/build -DCMAKE_BUILD_TYPE=Release
cmake --build native/cpp/build --parallel
ctest --test-dir native/cpp/build --output-on-failure
```

Exemples :

```bash
# valider le fichier d'exemple MP01
./native/cpp/build/settings_engine/axia-settings validate native/cpp/settings_engine/examples/mp01.def

# résoudre une valeur avec des surcharges par niveau
./native/cpp/build/settings_engine/axia-settings resolve native/cpp/settings_engine/examples/mp01.def MP01.CFG.OUTBOUND_TIMEOUT_MS personal=60000

# générer un gabarit de 86 000 paramètres pour MP01
./native/cpp/build/tools/axia-gen-params --platform MP01 --count 86000 --out /tmp/mp01.def
./native/cpp/build/settings_engine/axia-settings stats /tmp/mp01.def
```

La CI `.github/workflows/native-cpp.yml` compile et lance les tests sur `ubuntu-latest` (g++ et
CMake fournis par le runner). Le fichier d'exemple `mp01.def` contient uniquement des valeurs par
défaut de configuration non sensibles ; aucune valeur de production n'est fournie.

## Format `.def`

Une ligne par paramètre, neuf champs séparés par `|` :

```
key|level|type|default|min|max|category|status|description
```

- `key` : segments majuscules séparés par des points (`MP01.CFG.OUTBOUND_TIMEOUT_MS`).
- `level` : `personal`, `space`, `organization`, `system`, `module`.
- `type` : `string`, `integer`, `decimal`, `boolean`.
- `default`, `min`, `max` : `min`/`max` seulement pour `integer`/`decimal`.
- `category` : code de catégorie (ex. `CFG`, `LIMIT`, `SECURITY`, `AUDIT`).
- `status` : `SPECIFIED`, `IMPLEMENTED`, `TESTED`, `SCAFFOLD_ONLY`, `BLOCKED`.
- `description` : texte libre, sans `|` ni retour à la ligne.

Les lignes vides et les lignes commençant par `#` sont ignorées. L'analyseur refuse une clé
invalide, une clé en double, un niveau ou un type inconnu, une valeur par défaut hors plage, et
signale chaque erreur par son numéro de ligne.

## Limites connues

- Ces composants ne sont pas encore branchés à l'API FastAPI (aucun adaptateur Python n'est
  fourni dans cette PR). Les routes `GET /api/v1/platforms/{code}/settings` restent celles du
  socle Python actuel.
- `axia-gen-params` produit un gabarit de paramètres vides marqués `[À FOURNIR]` : aucune valeur
  métier n'est inventée. Le nombre cible (86 000 par plateforme, ou pour l'ensemble) reste à
  confirmer par le propriétaire (issue #64).
- Aucun accès à un ordinateur/CI dans la session de rédaction : la compilation et les tests sont
  vérifiés par l'action GitHub `native-cpp.yml` à l'ouverture de la PR.
