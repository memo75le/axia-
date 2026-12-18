# AXIA Automation Engine — lot 1

Moteur de génération de structure, piloté par manifeste et sans écrasement.

## Exécution

Depuis la racine du dépôt :

```bash
python automation/axia_scaffold.py
python automation/axia_scaffold.py --apply
python -m unittest discover -s automation -p 'test_*.py' -v
```

La simulation est le comportement par défaut. `--apply` crée uniquement les
README manquants pour les 20 plateformes, AXIA Lab et A-I Kimia Solar.
Le moteur ne lance pas de commandes shell, ne touche pas aux secrets, ne déploie
rien et ne remplace aucun fichier existant.

Les états `planned`, `development`, `beta` et `operational` sont des statuts
de maturité, pas des preuves de fonctionnement. Toute promotion nécessite des
tests et une validation distincte.
