# AXIA — Référentiel mondial des activités et professions

**Statut : EMPTY_SCAFFOLD.** Contenant extensible pour domaines, secteurs, sous-domaines, professions, métiers, emplois, postes, tâches, compétences et spécialisations rares.

## Hiérarchie cible
Famille d’activité → domaine → sous-domaine → secteur → profession/métier → emploi/fonction → poste → tâche → compétence → spécialisation rare → agent.

## 40 familles d’entrée
- 01 — Agriculture, sylviculture et pêche — profil `.github/agents/axia-world-agriculture-forestry-fisheries.agent.md`
- 02 — Mines et carrières — profil `.github/agents/axia-world-mining-extractive.agent.md`
- 03 — Industrie et fabrication — profil `.github/agents/axia-world-manufacturing.agent.md`
- 04 — Énergie et services publics — profil `.github/agents/axia-world-energy-utilities.agent.md`
- 05 — Eau, déchets et environnement — profil `.github/agents/axia-world-water-waste-environment.agent.md`
- 06 — Construction et infrastructures — profil `.github/agents/axia-world-construction-infrastructure.agent.md`
- 07 — Transport et logistique — profil `.github/agents/axia-world-transport-logistics.agent.md`
- 08 — Commerce et distribution — profil `.github/agents/axia-world-wholesale-retail-commerce.agent.md`
- 09 — Hébergement et restauration — profil `.github/agents/axia-world-accommodation-food.agent.md`
- 10 — Information et communication — profil `.github/agents/axia-world-information-communication.agent.md`
- 11 — Logiciels, données et IA — profil `.github/agents/axia-world-software-data-ai.agent.md`
- 12 — Finance et banque — profil `.github/agents/axia-world-finance-banking.agent.md`
- 13 — Assurance et retraite — profil `.github/agents/axia-world-insurance-pensions.agent.md`
- 14 — Immobilier et foncier — profil `.github/agents/axia-world-real-estate-property.agent.md`
- 15 — Services professionnels et scientifiques — profil `.github/agents/axia-world-professional-scientific-technical.agent.md`
- 16 — Services administratifs et soutien — profil `.github/agents/axia-world-administrative-support.agent.md`
- 17 — Administration publique et gouvernance — profil `.github/agents/axia-world-public-administration-governance.agent.md`
- 18 — Droit et justice — profil `.github/agents/axia-world-law-justice-regulation.agent.md`
- 19 — Défense, sécurité et urgence — profil `.github/agents/axia-world-defense-security-emergency.agent.md`
- 20 — Éducation et formation — profil `.github/agents/axia-world-education-training.agent.md`
- 21 — Santé, médecine et pharmacie — profil `.github/agents/axia-world-health-medicine.agent.md`
- 22 — Action sociale et accompagnement — profil `.github/agents/axia-world-social-care-community.agent.md`
- 23 — Arts, culture et patrimoine — profil `.github/agents/axia-world-arts-culture-heritage.agent.md`
- 24 — Médias, édition et divertissement — profil `.github/agents/axia-world-media-publishing-entertainment.agent.md`
- 25 — Sport et loisirs — profil `.github/agents/axia-world-sports-recreation.agent.md`
- 26 — Tourisme et voyage — profil `.github/agents/axia-world-tourism-travel-hospitality.agent.md`
- 27 — Services personnels et bien-être — profil `.github/agents/axia-world-personal-beauty-wellness.agent.md`
- 28 — Services domestiques — profil `.github/agents/axia-world-household-domestic-services.agent.md`
- 29 — Ressources humaines et emploi — profil `.github/agents/axia-world-human-resources-work.agent.md`
- 30 — Relations internationales et diplomatie — profil `.github/agents/axia-world-international-relations-diplomacy.agent.md`
- 31 — Associations et humanitaire — profil `.github/agents/axia-world-nonprofit-humanitarian-development.agent.md`
- 32 — Services religieux et spirituels — profil `.github/agents/axia-world-religion-spiritual-care.agent.md`
- 33 — Sciences et recherche — profil `.github/agents/axia-world-science-research.agent.md`
- 34 — Ingénierie, architecture et design — profil `.github/agents/axia-world-engineering-architecture-design.agent.md`
- 35 — Aéronautique et espace — profil `.github/agents/axia-world-aerospace-space.agent.md`
- 36 — Maritime et océan — profil `.github/agents/axia-world-maritime-ocean.agent.md`
- 37 — Systèmes alimentaires et nutrition — profil `.github/agents/axia-world-food-systems-nutrition.agent.md`
- 38 — Artisanat et maintenance — profil `.github/agents/axia-world-crafts-repair-maintenance.agent.md`
- 39 — Travail indépendant et informel — profil `.github/agents/axia-world-informal-independent-work.agent.md`
- 40 — Métiers émergents et interdisciplinaires — profil `.github/agents/axia-world-emerging-cross-disciplinary.agent.md`

## Grands groupes CITP/ISCO-08 (OIT)
- 00 Forces armées
- 01 Cadres et dirigeants
- 02 Professions intellectuelles et scientifiques
- 03 Techniciens et professions intermédiaires
- 04 Employés administratifs
- 05 Services et vente
- 06 Agriculture, sylviculture et pêche qualifiées
- 07 Artisanat et métiers qualifiés
- 08 Opérateurs d’installations et de machines
- 09 Professions élémentaires

Les 40 familles sont des points d’entrée, pas une limite ni une prétention d’exhaustivité. Une profession peut relever de plusieurs secteurs. Préserver les appellations locales, variantes linguistiques, activités informelles, traditionnelles, historiques et émergentes.

Chaque entrée future devra avoir un identifiant stable, nom canonique, synonymes/traductions, relations parentales, pays/région, source/organisme/date, correspondances de classification, statut de vérification et historique.

Référentiels à raccorder : OIT CITP/ISCO https://isco.ilo.org/ ; ONU CITI/ISIC https://unstats.un.org/unsd/classifications/Econ/isic ; OIT statistiques https://ilostat.ilo.org/.

Distinctions obligatoires : domaine/secteur = champ d’activité ; profession/métier = type de travail ; emploi = fonction exercée ; poste = place et responsabilités ; tâche = action ; compétence = capacité démontrable.

Les profils sont des coquilles `SCAFFOLD_ONLY`, non actives et non connectées à un modèle. Cycle : `EMPTY_SCAFFOLD → DISCOVERED → SOURCED → REVIEWED → APPROVED → AGENT_SPECIFIED → TESTED → RUNTIME_CONNECTED`.
