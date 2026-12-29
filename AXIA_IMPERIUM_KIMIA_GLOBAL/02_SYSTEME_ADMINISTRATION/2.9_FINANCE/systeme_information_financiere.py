"""AXIA — Systeme information financiere (système 02 · Système d'administration).

Statut : SCAFFOLD_ONLY — coquille de référence, aucune logique métier implémentée.
Rempli le 2026-12-29 à partir du marqueur « AXIA SCAFFOLD ONLY ».

Contrat à définir avant toute implémentation :
- objectif métier et périmètre exact : [À FOURNIR] ;
- données lues/écrites, sensibilité et conservation : [À FOURNIR] ;
- propriétaire et rôles autorisés : [À FOURNIR] ;
- sécurité (secrets, habilitations, journalisation) et tests attendus : [À FOURNIR].

Ce module ne doit être importé par aucun service tant que le contrat ci-dessus n'est pas
validé et testé (voir AGENTS.md : « un fichier ne prouve pas une fonction »).
"""

STATUS = "SCAFFOLD_ONLY"
MODULE = 'systeme_information_financiere'
SYSTEM = '02'
TODO_CONTRACT = "[À FOURNIR]"


def describe() -> dict[str, str]:
    """Retourne les métadonnées de la coquille, sans aucune logique métier."""
    return {
        "module": MODULE,
        "system": SYSTEM,
        "status": STATUS,
        "contract": TODO_CONTRACT,
    }
