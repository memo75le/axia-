# AXIA Skills — inventaire et règles d'utilisation

Cette branche rassemble les Skills AXIA et les procédures de développement destinées à préparer les travaux de l'écosystème AXIA et à guider les agents autorisés, dont Hermès.

## Inventaire de cette branche

- **82 Skills U-ARCH/UOS** existants dans `.github/skills/u-arch-uos/`.
- **5 Skills Copilot** existants dans `.github/skills/`.
- **54 Skills d'agents AXIA** AG-001 à AG-054, dérivés des fiches individuelles Notion.
- **15 Skills de workflow AXIA**, adaptés de procédures de développement, vérification, documentation et coordination.
- **30 Skills AXIA déjà présents dans main**, conservés sans écrasement.

Total attendu : **186 fichiers SKILL.md**. Le script `npm run verify:skill-inventory` contrôle les nombres, les frontmatters et les doublons de noms.

## Structure

```text
.github/skills/
├── u-arch-uos/       # 82 Skills techniques U-ARCH/UOS
├── axia-agents/      # 54 Skills liés aux rôles AG-001 à AG-054
├── axia-workflows/   # 15 procédures de travail AXIA
└── [5 Skills Copilot existants]
docs/skills/
├── README.md
├── catalog.json
└── NOTION-GITHUB-MAP.md
```

## Règles d'usage

1. Charger uniquement le Skill pertinent à la tâche et autorisé par l'utilisateur.
2. Lire `AGENTS.md`, `docs/DELIVERY-ROADMAP.md`, `docs/INTEGRATION-API.md` et `docs/SECURITY-BASELINE.md` avant toute tâche de développement.
3. Respecter les décisions AXIA : pas d'API inventée, pas de secret dans le dépôt, pas d'intégration fictive, pas de paiement réel, pas de merge ou de déploiement sans accord humain.
4. Un Skill décrit une méthode ; il ne prouve pas qu'un agent, service, outil ou runtime est installé et opérationnel.
5. Les Skills d'agents sont des spécifications de rôle, pas des prompts d'exécution approuvés.

## Sources externes

Quinze workflows ont été adaptés à partir de procédures listées dans le document utilisateur `hermes-skills-for-claude-code.md` et de fichiers actuels du dépôt NousResearch/hermes-agent. Ils ont été réécrits pour AXIA, pas copiés comme s'ils étaient directement compatibles avec le runtime AXIA. La licence MIT et l'attribution sont conservées dans `LICENSES/NOUSRESEARCH-HERMES-AGENT-MIT.txt`.

## Statut

Branche candidate non fusionnée. Les Skills ne sont pas déclarés installés dans Hermès et leur compatibilité d'exécution doit être évaluée par l'agent cible avant activation.
