# Outil d'import du catalogue API

Formats acceptés : CSV et JSONL. Colonnes minimales : `method`, `path`. Colonnes facultatives : `source_id`, `domain`, `service`, `version`, `description`, `consumer`, `auth`, `sensitivity`, `status`.

Exemple : `python A_IMPORTS/tools/import_api_inventory.py export.csv --out A_IMPORTS/processed/api-inventory.normalized.jsonl`

L'outil conserve le fichier source, son SHA-256 et le numéro de ligne. Les doublons sont signalés, jamais supprimés silencieusement. Tout enregistrement importé reste non validé jusqu'à revue humaine. Les archives sources doivent rester intactes.
