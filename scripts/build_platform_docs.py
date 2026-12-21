#!/usr/bin/env python3
"""Generate the platform README files from the documented AXIA business scopes."""

import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

PLATFORMS = [
    (
        "MP01",
        "Finance",
        "Wallet multidevises, IBAN, Mobile Money, cartes virtuelles, transferts P2P, trading crypto/BRVM/BVMAC, DeFi et staking, microfinance, prêts, tontine numérique et KYC/AML.",
    ),
    (
        "MP02",
        "Assurance",
        "Offres santé, décès, moto et boutique ; déclaration de sinistre par photo et indemnisation. Les tarifs mentionnés dans les documents restent des hypothèses non validées.",
    ),
    (
        "MP03",
        "Santé",
        "Télémédecine, triage assisté par IA, consultation vidéo, ordonnance et livraison de médicaments.",
    ),
    ("MP04", "Science", "Périmètre métier à définir ; aucun détail spécifique n'est fourni dans les documents de référence."),
    (
        "MP05",
        "Éducation",
        "AXIA Academy, cours, évaluations, certificats Bronze à Diamant et récompenses.",
    ),
    (
        "MP06",
        "Territoire",
        "Services immobiliers : annonces, bail, loyer automatique et foncier.",
    ),
    ("MP07", "Tech", "Périmètre métier à définir ; aucun détail spécifique n'est fourni dans les documents de référence."),
    (
        "MP08",
        "Intelligence",
        "KIMIA (LLM, Vision et Agent) et SANDRA. Le dépôt contient un registre d'agents et un adaptateur Gemini configurable, mais pas de modèle AXIA entraîné ni de système autonome.",
    ),
    ("MP09", "Connect", "Périmètre métier à définir ; aucun détail spécifique n'est fourni dans les documents de référence."),
    ("MP10", "Industrie", "Périmètre métier à définir ; aucun détail spécifique n'est fourni dans les documents de référence."),
    (
        "MP11",
        "Énergie",
        "Kits solaires 150 W et 500 W, paiement à l'usage, suivi IoT et crédits carbone.",
    ),
    ("MP12", "Défense", "Périmètre métier à définir ; aucun détail spécifique n'est fourni dans les documents de référence."),
    (
        "MP13",
        "Planète",
        "Services agro : catalogue des cultures, météo, prix du marché et crédits carbone.",
    ),
    (
        "MP14",
        "Mobilité",
        "Taxi/VTC, livraison, suivi de colis et usages de drones.",
    ),
    ("MP15", "Média", "Périmètre métier à définir ; aucun détail spécifique n'est fourni dans les documents de référence."),
    (
        "MP16",
        "Commerce",
        "AXIA Market et e-commerce : annonces temporaires de 7/15/30 jours, négociation, paiement Mobile Money et livraison.",
    ),
    ("MP17", "État", "Périmètre métier à définir ; aucun détail spécifique n'est fourni dans les documents de référence."),
    (
        "MP18",
        "Social",
        "AXIA Pulse, chat, groupes, communautés et parrainage.",
    ),
    ("MP19", "Loisirs", "Périmètre métier à définir ; aucun détail spécifique n'est fourni dans les documents de référence."),
    ("MP20", "Exploration", "Périmètre métier à définir ; aucun détail spécifique n'est fourni dans les documents de référence."),
]

IMPLEMENTATION_PATHS = [
    ("Source détaillée des périmètres proposés", "docs/AXIA-PLATEFORMES-MP01-MP20.md"),
    ("Registre des 20 plateformes", "database/seeds/0001_platforms.sql"),
    ("Schéma canonique", "database/migrations/0001_core.sql"),
    ("Routes génériques de liste et détail", "backend/app/main.py"),
    ("Contrats validables sans persistance", "backend/app/platforms/domain_registry.py"),
    ("Profil d'ingénierie partagé", "backend/app/core/platform_engineering.py"),
    ("Standards d'ingénierie", "docs/ENGINEERING-STANDARDS.md"),
    ("Matrice polyglotte", "docs/POLYGLOT-LANGUAGES.md"),
    ("Accès au registre PostgreSQL", "backend/app/db.py"),
    ("Tests d'intégration du registre", "backend/tests/test_db_integration.py"),
    ("État réel du dépôt", "docs/STATUS-REAL.md"),
    ("Registre documentaire", "docs/PLATFORM-REGISTRY.md"),
]


def markdown_link(from_dir: Path, label: str, target: str) -> str:
    target_path = ROOT / target
    if not target_path.is_file():
        raise FileNotFoundError(f"Missing implementation reference: {target}")
    relative = Path(os.path.relpath(target_path, from_dir)).as_posix()
    return f"[{label}]({relative})"


def render_platform(code: str, name: str, scope: str) -> str:
    platform_dir = ROOT / "platforms" / code
    module_links = [
        f"- [{module}/]({module}/README.md)"
        for module in ("api", "web", "domain", "tests")
    ]
    implementation_links = [
        f"- {markdown_link(platform_dir, label, target)}"
        for label, target in IMPLEMENTATION_PATHS
    ]
    implementation_links.insert(
        0,
        f"- {markdown_link(platform_dir, 'Contrat métier de cette plateforme', f'backend/app/platforms/{code.lower()}/domain.py')}",
    )
    if code == "MP01":
        implementation_links.insert(
            0,
            f"- {markdown_link(platform_dir, 'Noyau métier wallet en mémoire', 'backend/app/platforms/mp01/wallet.py')}",
        )
        platform_status = (
            "**Prototype sandbox limité.** Le noyau wallet est relié à des routes de développement "
            "désactivées par défaut ; pas de persistance ni d'intégration financière. Le contrat "
            "métier peut aussi être prévisualisé sans sauvegarde."
        )
    elif code == "MP16":
        implementation_links.insert(
            0,
            f"- {markdown_link(platform_dir, 'Logique métier marketplace en mémoire', 'backend/app/platforms/mp16/marketplace.py')}",
        )
        platform_status = (
            "**Prototype sandbox limité.** Les annonces temporaires et offres sont reliées au backend, "
            "sans paiement, livraison automatisée ni stockage durable. Le contrat métier peut aussi "
            "être prévisualisé sans sauvegarde."
        )
    elif code == "MP14":
        implementation_links.insert(
            0,
            f"- {markdown_link(platform_dir, 'Machine d’état de livraison en mémoire', 'backend/app/platforms/mp14/delivery.py')}",
        )
        platform_status = (
            "**Prototype sandbox limité.** Le suivi des livraisons est relié au backend, "
            "sans GPS, dispatch ni stockage durable. Le contrat métier peut aussi être prévisualisé "
            "sans sauvegarde."
        )
    else:
        platform_status = (
            "**Contrat métier validable uniquement.** L'API peut prévisualiser et normaliser les "
            "données selon ce contrat, sans les sauvegarder. Les workflows métier décrits ci-dessus "
            "ne sont pas implémentés."
        )
    return "\n".join(
        [
            f"# {code} — AXIA {name}",
            "",
            "Identifiant canonique du registre AXIA ; il reste stable.",
            "",
            "## Périmètre métier documenté",
            "",
            scope,
            "",
            "**Origine et fiabilité :** périmètre repris des documents AXIA fournis. Il s'agit d'une proposition de cadrage, pas d'une spécification métier validée.",
            "",
            "## Structure du module",
            "",
            *module_links,
            "",
            "## État réel",
            "",
            platform_status,
            "",
            "Les mouvements financiers réels, paiements et transferts restent désactivés tant que les intégrations, contrôles et validations requis ne sont pas terminés.",
            "",
            "## Chemins existants dans le dépôt",
            "",
            *implementation_links,
            "",
            "Ces composants sont mutualisés : leur présence ne signifie pas que les fonctions propres à cette plateforme sont disponibles.",
            "",
            "## Références sectorielles",
            "",
            f"Voir les [références d'étude sectorielles](../../docs/PLATFORM-REFERENCE-RESEARCH.md). Elles ne sont ni des exigences validées ni des intégrations effectuées.",
            "",
        ]
    )


def main() -> None:
    for code, name, scope in PLATFORMS:
        platform_dir = ROOT / "platforms" / code
        if not platform_dir.is_dir():
            raise FileNotFoundError(f"Missing platform directory: {platform_dir}")
        for module in ("api", "web", "domain", "tests"):
            module_readme = platform_dir / module / "README.md"
            if not module_readme.is_file():
                raise FileNotFoundError(f"Missing {code}/{module}/README.md")
            content = module_readme.read_text(encoding="utf-8")
            backlink = f"Fiche plateforme : [{code} — AXIA {name}](../README.md)."
            if backlink not in content:
                module_readme.write_text(
                    content.rstrip() + "\n\n## Fiche plateforme\n\n" + backlink + "\n",
                    encoding="utf-8",
                )
        (platform_dir / "README.md").write_text(
            render_platform(code, name, scope),
            encoding="utf-8",
        )
    print(f"Generated platform docs: {len(PLATFORMS)}")


if __name__ == "__main__":
    main()
