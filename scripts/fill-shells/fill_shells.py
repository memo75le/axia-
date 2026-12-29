#!/usr/bin/env python3
"""Remplit les coquilles vides (AXIA SCAFFOLD ONLY) par un contenu de référence honnête.

Règles (AGENTS.md) :
- aucune logique métier inventée, aucun secret, aucune donnée réelle ;
- chaque fichier rempli reste marqué SCAFFOLD_ONLY et porte un contrat à compléter [À FOURNIR] ;
- le script ne touche QUE les fichiers dont le contenu actuel est le marqueur de coquille ;
- il est idempotent : relancé, il ne modifie plus rien.

Usage :
  python3 scripts/fill-shells/fill_shells.py [--root AXIA_IMPERIUM_KIMIA_GLOBAL] [--dry-run]
"""
from __future__ import annotations

import argparse
import datetime as _dt
import json
import re
import sys
from collections import Counter
from pathlib import Path

MARKERS = (
    "AXIA SCAFFOLD ONLY — emplacement réservé, non implémenté.",
    "AXIA SCAFFOLD ONLY — interface réservée, non implémentée.",
    "AXIA SCAFFOLD ONLY",
)

SYSTEM_LABELS = {
    "00": "QG Digital", "01": "Système d'exploitation", "02": "Système d'administration",
    "03": "Business & revenus", "04": "Applications", "05": "Sites internet",
    "06": "IA & systèmes", "07": "Sécurité globale", "08": "Infrastructure",
    "09": "Data & analytics", "10": "Partenaires B2B", "11": "Légal & conformité",
    "12": "Documentation", "13": "Tests & QA", "14": "Scripts",
    "15": "Configuration", "16": "Workflows", "17": "Notifications", "18": "Queues",
    "19": "Storage", "20": "Logs", "21": "Templates", "22": "Search",
    "23": "Billing", "24": "Support", "25": "Éducation", "26": "Projets",
    "27": "Analytics avancé", "28": "Partenaires externes", "29": "API Gateway",
    "30": "Microservices", "31": "Événements", "32": "Cache", "33": "Reporting",
    "34": "Intégrations", "35": "SDK", "36": "CLI", "37": "Plugins",
    "38": "Marketplace", "39": "Localisation", "40": "Accessibilité",
    "41": "DevOps avancé", "42": "Observabilité", "43": "Compliance avancée",
    "44": "Recherche & R&D", "45": "Incubateur", "46": "Academy",
    "47": "Fondation", "48": "Presse & médias", "49": "Investisseurs",
    "50": "Bourse & IPO", "51": "Gouvernance", "52": "RSE & impact",
    "53": "Risques", "54": "Finance avancée", "55": "Innovation Lab",
}

DATE = _dt.date.today().isoformat()


def system_of(path: Path, root: Path) -> tuple[str, str]:
    rel = path.relative_to(root)
    first = rel.parts[0]
    code = first.split("_", 1)[0] if "_" in first else first[:2]
    label = SYSTEM_LABELS.get(code, first)
    return code, label


def human_name(path: Path) -> str:
    stem = path.stem.replace("_", " ").replace("-", " ").strip()
    return stem[:1].upper() + stem[1:] if stem else path.name


def is_shell(text: str) -> bool:
    head = text.lstrip()[:200]
    return any(m in head for m in MARKERS)


def py_content(path: Path, code: str, label: str) -> str:
    name = human_name(path)
    return f'''"""AXIA — {name} (système {code} · {label}).

Statut : SCAFFOLD_ONLY — coquille de référence, aucune logique métier implémentée.
Rempli le {DATE} à partir du marqueur « AXIA SCAFFOLD ONLY ».

Contrat à définir avant toute implémentation :
- objectif métier et périmètre exact : [À FOURNIR] ;
- données lues/écrites, sensibilité et conservation : [À FOURNIR] ;
- propriétaire et rôles autorisés : [À FOURNIR] ;
- sécurité (secrets, habilitations, journalisation) et tests attendus : [À FOURNIR].

Ce module ne doit être importé par aucun service tant que le contrat ci-dessus n'est pas
validé et testé (voir AGENTS.md : « un fichier ne prouve pas une fonction »).
"""

STATUS = "SCAFFOLD_ONLY"
MODULE = {str(path.stem)!r}
SYSTEM = {str(code)!r}
TODO_CONTRACT = "[À FOURNIR]"


def describe() -> dict[str, str]:
    """Retourne les métadonnées de la coquille, sans aucune logique métier."""
    return {{
        "module": MODULE,
        "system": SYSTEM,
        "status": STATUS,
        "contract": TODO_CONTRACT,
    }}
'''


def sh_content(path: Path, code: str, label: str) -> str:
    name = path.stem
    safe_read_only = name in {"clean", "backup"}
    if name == "deploy":
        body = '''# Déploiement : volontairement refusé tant que les cibles, sauvegardes et validations
# ne sont pas définies (AGENTS.md : aucun déploiement sans approbation explicite).
echo "AXIA deploy.sh — non configuré : déploiement refusé ([À FOURNIR])." >&2
exit 2'''
    elif name == "install":
        body = '''# Installation : refuse d'écrire toute configuration tant que les prérequis ne sont pas définis.
echo "AXIA install.sh — prérequis et cibles [À FOURNIR] : aucune installation effectuée." >&2
exit 2'''
    elif name in {"restore", "benchmark"}:
        body = '''# Opération sensible : refusée par défaut tant que la procédure et les preuves manquent.
echo "AXIA %s.sh — non configuré ([À FOURNIR]) : opération refusée." >&2
exit 2''' % name
    elif safe_read_only:
        body = '''# Script de démonstration sûr : n'écrit et ne supprime rien.
echo "AXIA %s.sh — aucune action réelle configurée ([À FOURNIR])." >&2
exit 0''' % name
    else:
        body = '''# Script non configuré : aucune action effectuée.
echo "AXIA %s.sh — action non implémentée ([À FOURNIR])." >&2
exit 0''' % name
    return f'''#!/usr/bin/env bash
# AXIA — {name}.sh (système {code} · {label})
# Statut : SCAFFOLD_ONLY — coquille de référence, aucune action réelle.
# Rempli le {DATE}. Contrat, cibles et preuves de test : [À FOURNIR].
set -euo pipefail

{body}
'''


def md_content(path: Path, code: str, label: str) -> str:
    name = human_name(path)
    return f'''# AXIA — {name}

**Système :** {code} · {label}
**Statut :** SCAFFOLD_ONLY — coquille documentaire, aucune fonction opérationnelle.
**Rempli le :** {DATE}

## Mission
[À FOURNIR] Décrire en une ou deux phrases le rôle de « {name} » dans le système {code} ({label}).

## Contenu attendu
- [ ] Contrat (entrées, sorties, erreurs) : [À FOURNIR]
- [ ] Données et classification : [À FOURNIR]
- [ ] Propriétaire et rôles : [À FOURNIR]
- [ ] Tests reproductibles et preuve : [À FOURNIR]

## Règles
Aucune donnée réelle, aucun secret, aucune promesse de disponibilité. Ne pas déclarer cette
coquille terminée sans implémentation, test exécuté et revue (voir `AGENTS.md`).
'''


def txt_content(path: Path, code: str, label: str) -> str:
    name = path.stem
    if "otp" in name:
        return (
            "AXIA — modèle SMS OTP ([À FOURNIR] longueur et validité)\n"
            "Code de vérification : {{code}}\n"
            "Valable {{ttl_minutes}} minutes. Ne communiquez ce code à personne.\n"
        )
    if "alert" in name:
        return (
            "AXIA — modèle SMS d'alerte\n"
            "[{{level}}] {{service}} : {{message}} ({{occurred_at}})\n"
            "Référence : {{incident_id}} — [À FOURNIR] destinataires et seuils.\n"
        )
    return f"AXIA — modèle {name} (système {code} · {label})\nStatut : SCAFFOLD_ONLY\n[À FOURNIR] contenu à valider.\n"


def html_content(path: Path, code: str, label: str) -> str:
    name = human_name(path)
    return f'''<!doctype html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>AXIA — {name} (modèle)</title>
</head>
<body>
  <main>
    <h1>AXIA — {name}</h1>
    <p>Modèle {code} · {label}. Statut : SCAFFOLD_ONLY — contenu et variables [À FOURNIR].</p>
    <p>Exemple de variable : {{{{code}}}} — durée de validité : {{{{ttl_minutes}}}} minutes.</p>
  </main>
</body>
</html>
'''


def yaml_content(path: Path, code: str, label: str) -> str:
    name = path.stem
    if "docker-compose" in path.name:
        return (
            f"# AXIA — {path.name} (système {code} · {label})\n"
            f"# Statut : SCAFFOLD_ONLY ({DATE}). Aucun service activé ; images, ports et secrets [À FOURNIR].\n"
            "services: {}\n"
        )
    if code == "15":
        return (
            f"# AXIA — configuration {name} (système {code} · {label})\n"
            f"# Statut : SCAFFOLD_ONLY ({DATE}). Valeurs réelles [À FOURNIR] ; aucun secret dans Git.\n"
            f"locale: {name}\n"
            "messages:\n"
            f"  welcome: \"[À FOURNIR] message de bienvenue ({name})\"\n"
            "  error: \"[À FOURNIR] message d'erreur ({name})\"\n"
        )
    return (
        f"# AXIA — {path.name} (système {code} · {label})\n"
        f"# Statut : SCAFFOLD_ONLY ({DATE}). Configuration réelle [À FOURNIR].\n"
        f"axia:\n"
        f"  file: {json.dumps(path.name)}\n"
        f"  status: SCAFFOLD_ONLY\n"
    )


def tf_content(path: Path, code: str, label: str) -> str:
    name = path.stem
    if name == "variables":
        return '''# AXIA — variables Terraform (système 08 · Infrastructure)
# Statut : SCAFFOLD_ONLY. Aucune ressource provisionnée. [À FOURNIR] : cloud cible, région, noms.
variable "environment" {
  description = "Environnement cible (dev, staging, prod) — [À FOURNIR]"
  type        = string
  default     = "dev"
}

variable "project_name" {
  description = "Nom du projet AXIA — [À FOURNIR]"
  type        = string
  default     = "axia"
}
'''
    if name == "outputs":
        return '''# AXIA — sorties Terraform (système 08 · Infrastructure)
# Statut : SCAFFOLD_ONLY. [À FOURNIR] lorsque les ressources seront définies.
output "environment" {
  description = "Environnement en cours"
  value       = var.environment
}
'''
    return '''# AXIA — main.tf (système 08 · Infrastructure)
# Statut : SCAFFOLD_ONLY. Aucun provider, aucune ressource, aucun coût engagé.
# [À FOURNIR] : cloud cible, réseau, sauvegardes, chiffrement, politique de rétention.
terraform {
  required_version = ">= 1.5.0"
}
'''


def conf_content(path: Path, code: str, label: str) -> str:
    return (
        f"# AXIA — {path.name} (système {code} · {label})\n"
        f"# Statut : SCAFFOLD_ONLY ({DATE}). Chemins réels et rétention [À FOURNIR].\n"
        "# Exemple de rotation non activé : la directive ci-dessous ne référence aucun fichier existant.\n"
        "# /var/log/axia/*.log {\n"
        "#     daily\n"
        "#     rotate 14\n"
        "#     missingok\n"
        "#     notifempty\n"
        "#     compress\n"
        "# }\n"
    )


def json_content(path: Path, code: str, label: str) -> str:
    return json.dumps({
        "schema_version": 1,
        "status": "SCAFFOLD_ONLY",
        "filled": DATE,
        "system": code,
        "label": label,
        "content": "[À FOURNIR]",
    }, ensure_ascii=False, indent=2) + "\n"


def sdk_content(path: Path, code: str, label: str) -> str:
    name = path.stem
    lang = path.suffix.lstrip(".")
    if lang == "go":
        return '''// AXIA SDK Go — statut SCAFFOLD_ONLY, aucune opération réseau.
package axia

import "errors"

// ErrNotConfigured est retournée tant que l'endpoint et les contrats [À FOURNIR] ne sont pas définis.
var ErrNotConfigured = errors.New("AXIA: [À FOURNIR]")

// Client représente un client SDK minimal ; aucune URL ni clé par défaut.
type Client struct {
	BaseURL string // [À FOURNIR]
}

// NewClient refuse de se construire sans configuration explicite.
func NewClient(baseURL string) (*Client, error) {
	if baseURL == "" {
		return nil, ErrNotConfigured
	}
	return &Client{BaseURL: baseURL}, nil
}
'''
    if lang == "rs":
        return '''// AXIA SDK Rust — statut SCAFFOLD_ONLY, aucune opération réseau.
#[derive(Debug, Clone)]
pub struct Client {
    /// Endpoint réel [À FOURNIR]
    pub base_url: String,
}

#[derive(Debug)]
pub enum AxiaError {
    NotConfigured,
}

impl Client {
    /// Refuse de se construire sans configuration explicite.
    pub fn new(base_url: &str) -> Result<Self, AxiaError> {
        if base_url.is_empty() {
            return Err(AxiaError::NotConfigured);
        }
        Ok(Self { base_url: base_url.to_string() })
    }
}
'''
    if lang == "js":
        return '''// AXIA SDK JavaScript — statut SCAFFOLD_ONLY, aucune opération réseau.
export const STATUS = "SCAFFOLD_ONLY";

export class AxiaClient {
  constructor(baseUrl) {
    if (!baseUrl) throw new Error("AXIA SDK: endpoint [À FOURNIR]");
    this.baseUrl = baseUrl;
  }
}

export default AxiaClient;
'''
    if lang == "php":
        return '''<?php
// AXIA SDK PHP — statut SCAFFOLD_ONLY, aucune opération réseau.
declare(strict_types=1);

final class AxiaClient
{
    /** Endpoint réel [À FOURNIR] */
    public function __construct(private string $baseUrl)
    {
        if ($baseUrl === '') {
            throw new \\RuntimeException('AXIA SDK: endpoint [À FOURNIR]');
        }
    }
}
'''
    if lang == "java":
        return '''// AXIA SDK Java — statut SCAFFOLD_ONLY, aucune opération réseau.
package com.axia.sdk;

public final class AxiaClient {
    private final String baseUrl;

    public AxiaClient(String baseUrl) {
        if (baseUrl == null || baseUrl.isBlank()) {
            throw new IllegalArgumentException("AXIA SDK: endpoint [À FOURNIR]");
        }
        this.baseUrl = baseUrl;
    }

    public String getBaseUrl() {
        return baseUrl;
    }
}
'''
    if lang == "kt":
        return '''// AXIA SDK Kotlin — statut SCAFFOLD_ONLY, aucune opération réseau.
package com.axia.sdk

class AxiaClient(val baseUrl: String) {
    init {
        require(baseUrl.isNotBlank()) { "AXIA SDK: endpoint [À FOURNIR]" }
    }
}
'''
    if lang == "swift":
        return '''// AXIA SDK Swift — statut SCAFFOLD_ONLY, aucune opération réseau.
import Foundation

public struct AxiaClient {
    public let baseUrl: URL

    /// Endpoint réel [À FOURNIR]
    public init?(baseUrl: URL?) {
        guard let baseUrl else { return nil }
        self.baseUrl = baseUrl
    }
}
'''
    return f"// AXIA SDK ({lang}) — statut SCAFFOLD_ONLY, aucune opération réseau. Endpoint [À FOURNIR].\n"


def fill(path: Path, code: str, label: str) -> str:
    ext = path.suffix.lower()
    if ext == ".py":
        return py_content(path, code, label)
    if ext == ".sh":
        return sh_content(path, code, label)
    if ext == ".md":
        return md_content(path, code, label)
    if ext == ".txt":
        return txt_content(path, code, label)
    if ext in {".html", ".htm"}:
        return html_content(path, code, label)
    if ext in {".yml", ".yaml"}:
        return yaml_content(path, code, label)
    if ext == ".tf":
        return tf_content(path, code, label)
    if ext == ".conf":
        return conf_content(path, code, label)
    if ext == ".json":
        return json_content(path, code, label)
    if ext in {".go", ".rs", ".js", ".php", ".java", ".kt", ".swift"}:
        return sdk_content(path, code, label)
    return (
        f"AXIA — {path.name} (système {code} · {label})\n"
        f"Statut : SCAFFOLD_ONLY ({DATE}). Contrat et contenu [À FOURNIR].\n"
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default="AXIA_IMPERIUM_KIMIA_GLOBAL")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    if not root.is_dir():
        print(f"Racine introuvable : {root}", file=sys.stderr)
        return 1

    filled = Counter()
    skipped = 0
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        if path.name in {".gitkeep", ".env.example"}:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            skipped += 1
            continue
        if not is_shell(text):
            continue
        code, label = system_of(path, root)
        new_text = fill(path, code, label)
        if args.dry_run:
            print(f"[dry-run] {path.relative_to(root)} -> {len(new_text)} octets")
        else:
            path.write_text(new_text, encoding="utf-8")
        filled[path.suffix.lower() or "(sans extension)"] += 1

    print(f"Coquilles remplies : {sum(filled.values())} ; fichiers ignorés : {skipped}")
    for ext, count in sorted(filled.items()):
        print(f"  {ext}: {count}")

    if not args.dry_run:
        report = Path("docs/status/SHELL-FILL-REPORT.md")
        report.parent.mkdir(parents=True, exist_ok=True)
        lines = [
            "# AXIA — Rapport de remplissage des coquilles vides",
            "",
            f"**Date :** {DATE}  ",
            "**Script :** `scripts/fill-shells/fill_shells.py`  ",
            "**Statut :** toutes les entrées restent `SCAFFOLD_ONLY` ; aucun contrat métier n'est inventé.",
            "",
            "## Comptage par type",
            "",
            "| Extension | Fichiers remplis |",
            "|---|---|",
        ]
        for ext, count in sorted(filled.items()):
            lines.append(f"| `{ext}` | {count} |")
        lines += [
            "",
            "## Règles appliquées",
            "",
            "- seuls les fichiers portant encore le marqueur `AXIA SCAFFOLD ONLY` sont modifiés ;",
            "- `.py` : docstring de contrat + `STATUS = \"SCAFFOLD_ONLY\"`, aucune logique métier ;",
            "- `.sh` : scripts sûrs qui n'écrivent rien (`deploy`, `install`, `restore` refusent et sortent en 2) ;",
            "- `.tf` / `.yml` / `.yaml` : squelettes sans ressource, sans provider, sans secret ;",
            "- modèles SMS/e-mail, locales, configs : variables `{{...}}` et valeurs `[À FOURNIR]` ;",
            "- `.go/.rs/.js/.php/.java/.kt/.swift` : types minimaux sans opération réseau.",
            "",
            "## Suite",
            "",
            "Chaque coquille reste à implémenter avec contrat, tests et preuve (voir `AGENTS.md`).",
            "Un fichier rempli n'est pas une fonction opérationnelle.",
            "",
        ]
        report.write_text("\n".join(lines), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
