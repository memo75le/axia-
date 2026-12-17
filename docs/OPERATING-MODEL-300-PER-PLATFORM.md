# Modèle cible : 300 personnes par plateforme AXIA

## Hypothèses

- « Agents » désigne ici des collaborateurs humains, pas des agents logiciels ou IA.
- Chaque plateforme MP01–MP20 dispose de **300 personnes dédiées** : cible de planification de **6 000 personnes** au total.
- Les chiffres ci-dessous sont une proposition d'organisation, pas des recrutements réalisés, une capacité budgétée ou une structure déjà en place.
- Les chapitres et l'encadrement sont inclus dans les 300 de chaque plateforme ; aucune équipe centrale supplémentaire n'est ajoutée au total.
- Les 54 agents IA du registre KIMIA sont un artefact logiciel distinct et ne sont pas inclus dans cet effectif.

## Répartition exacte par plateforme

| Unité | Composition | Effectif | Part |
|---|---|---:|---:|
| Squads produit pluridisciplinaires | 30 squads × 7 personnes | 210 | 70 % |
| Management et coordination | Direction plateforme, directeurs de groupes, EM, programme, chapitres et opérations | 45 | 15 % |
| Plateforme/SRE | SRE, DevOps, plateforme et fiabilité partagés entre les squads | 30 | 10 % |
| Chapitres spécialistes | Sécurité/conformité, architecture, données/IA, release/observabilité | 15 | 5 % |
| **Total** |  | **300** | **100 %** |

Les catégories sont disjointes dans ce tableau : une personne ne doit être comptée qu'une fois. Les estimations par métier du texte de départ se chevauchent et leurs minima dépassent 300 ; elles ne doivent donc pas être additionnées telles quelles.

### Composition des squads

Chaque squad de 7 personnes est responsable d'un flux de valeur de bout en bout :

- 4 ingénieurs : 2 backend/API, 1 frontend/mobile et 1 intégration ou ingénierie de domaine ;
- 1 Product Manager/Product Owner ;
- 1 spécialiste QA/test ;
- 1 designer UX/UI.

Cela représente 120 ingénieurs, 30 responsables produit, 30 QA et 30 designers dans les squads. Les compétences spécialisées peuvent être organisées en chapters, mais le chapitre n'est pas un silo d'exécution qui bloque les livraisons.

### Management et équipes transverses

**45 personnes de management et coordination :**

- 1 direction de plateforme ;
- 4 directeurs de groupes produit ;
- 30 Engineering Managers, environ un par squad ;
- 2 responsables programme/portefeuille ;
- 6 responsables de chapters ;
- 2 rôles d'opérations de plateforme (coordination, administration).

**30 personnes plateforme/SRE :** ingénierie de plateforme, DevOps, SRE, automatisation et fiabilité, avec une cible de service claire pour les squads.

**15 spécialistes transverses :** 6 sécurité, confidentialité et conformité ; 3 architecture ; 4 données/IA ; 2 release et observabilité. Les spécialistes intègrent les squads selon le risque et le cycle de vie, plutôt que d'imposer une validation manuelle à chaque livraison.

## Groupes produit

Les 30 squads peuvent être réparties en quatre groupes de flux utilisateur, par exemple **8 + 8 + 7 + 7 squads** (56 + 56 + 49 + 49 personnes). Les noms et responsabilités doivent être adaptés à chaque plateforme. Exemple de flux :

1. Découverte, accès et onboarding ;
2. Parcours métier principal ;
3. Partenaires, intégrations et réalisation du service ;
4. Suivi, assistance, confiance et cycle de vie.

Ces groupes possèdent des résultats utilisateur de bout en bout. Backend, frontend, QA et SRE restent des compétences transverses et ne deviennent pas des équipes composant qui se renvoient le travail.

## Spécialités à prévoir par plateforme

Les spécialistes sont intégrés aux squads ou chapters ci-dessus ; cette liste ne s'ajoute pas aux 300.

| Plateforme | Expertise de domaine à intégrer |
|---|---|
| MP01 Finance | Paiements, grand livre, risque, KYC/AML, sécurité et conformité financière |
| MP02 Assurance | Actuariat, produits d'assurance, souscription et gestion des sinistres |
| MP03 Santé | Professionnels de santé, sécurité clinique, interopérabilité et confidentialité des données de santé |
| MP04 Science | Recherche, curation et provenance des données, reproductibilité |
| MP05 Éducation | Conception pédagogique, enseignants, accessibilité et interopérabilité LTI si retenue |
| MP06 Territoire | Géospatial, immobilier, cadastre et expertise juridique locale |
| MP07 Tech | API, expérience développeur, catalogue de services et documentation |
| MP08 Intelligence | Évaluation des modèles, sécurité IA, données et permissions des agents |
| MP09 Connect | Identité, fédération, webhooks et protocoles d'interopérabilité à confirmer |
| MP10 Industrie | Opérations industrielles/OT, interopérabilité et sûreté ; accès de démonstration en lecture seule |
| MP11 Énergie | Systèmes électriques, solaire, IoT et sécurité fonctionnelle |
| MP12 Défense | Gouvernance, conformité, protection des données et sécurité civile non opérationnelle |
| MP13 Planète | Agronomie, climat, données météo et provenance des données de marché |
| MP14 Mobilité | Transport, logistique, sécurité des déplacements et opérations terrain |
| MP15 Média | Édition, provenance, droits d'auteur, modération et distribution |
| MP16 Commerce | Vendeurs, catalogue, commandes, protection du consommateur et paiements conformes |
| MP17 État | Services publics, accessibilité, confidentialité et intégrations autorisées |
| MP18 Social | Communautés, modération, confiance/sécurité et protection des données |
| MP19 Loisirs | Événements, tourisme, accessibilité, billetterie et remboursements |
| MP20 Exploration | Recherche, catalogues spatio-temporels et données scientifiques ouvertes |

Les périmètres MP04, MP07, MP09, MP10, MP12, MP15, MP17, MP19 et MP20 sont encore à confirmer par le propriétaire produit. Les [références sectorielles](PLATFORM-REFERENCE-RESEARCH.md) donnent des exemples de conception, pas des décisions métier. Les opérations financières, médicales, industrielles ou gouvernementales restent soumises aux validations et autorisations propres à leur domaine.

## Vue consolidée sur 20 plateformes

| Mesure | Par plateforme | Pour 20 plateformes |
|---|---:|---:|
| Effectif cible | 300 | 6 000 |
| Squads | 30 | 600 |
| Personnel des squads | 210 | 4 200 |
| Management et coordination | 45 | 900 |
| Plateforme/SRE | 30 | 600 |
| Chapitres spécialistes | 15 | 300 |

À titre d'hypothèse seulement, une capacité effective de 70–75 % représenterait 210–225 personnes équivalent-capacité par plateforme, soit 4 200–4 500 pour l'ensemble. Ce facteur ne modifie pas les effectifs nominaux.
