# AXIA — Plateformes MP01–MP20 et trois espaces

Source : page AXIA Imperium Kimia Global, fichiers du projet (Parcours client, Business Plan, API).

**Statut réel :** les plateformes sont des structures versionnées avec README. Elles ne sont pas codées comme applications fonctionnelles ; voir `docs/STATUS-REAL.md`.

## Les trois espaces

- **AXIA Console** : portail commercial pour clients et particuliers (clés API, usage, coûts, limites, facturation, documentation, support).
- **AXIA Console-Dev** : espace interne développeurs et administrateurs (plateformes, applications, sites, API, infrastructures, utilisateurs, déploiements, tests, journaux, sécurité). AXIA Lab y est rattaché.
- **AXIA Catalogue** : vitrine publique (AXIA, plateformes, informations, liens).

## Les 20 plateformes

| Code | Plateforme | Statut |
| --- | --- | --- |
| MP01 | Finance | Structure + README |
| MP02 | Assurance | Structure + README |
| MP03 | Santé | Structure + README |
| MP04 | Science | Structure + README |
| MP05 | Éducation | Structure + README |
| MP06 | Territoire | Structure + README |
| MP07 | Tech | Structure + README |
| MP08 | Intelligence | Structure + README |
| MP09 | Connect | Structure + README |
| MP10 | Industrie | Structure + README |
| MP11 | Énergie | Structure + README |
| MP12 | Défense | Structure + README |
| MP13 | Planète | Structure + README |
| MP14 | Mobilité | Structure + README |
| MP15 | Média | Structure + README |
| MP16 | Commerce | Structure + README |
| MP17 | État | Structure + README |
| MP18 | Social | Structure + README |
| MP19 | Loisirs | Structure + README |
| MP20 | Exploration | Structure + README |

Chaque plateforme contient quatre sous-modules : `api/`, `web/`, `domain/`, `tests/`.

## Contenu métier existant dans les fichiers

Ces rapprochements viennent des documents (Parcours client, Business Plan, API). Ils ne sont pas vérifiés dans le dépôt.

- **MP01 Finance** : wallet multi-devises, IBAN, Mobile Money (MTN, Wave, Orange, Moov, Wizall, UBA), cartes virtuelles Visa/Mastercard, transferts P2P, trading (crypto, BRVM/BVMAC), DeFi et staking, micro-finance, prêts, tontine numérique, KYC/AML.
- **MP02 Assurance** : santé, décès, moto, boutique (500 à 1 500 XAF/mois), sinistre par photo, indemnisation.
- **MP03 Santé** : télémédecine, triage IA, consultation vidéo, ordonnance, livraison de médicaments.
- **MP05 Éducation** : AXIA Academy, cours, certificats Bronze à Diamant, récompenses.
- **MP06 Territoire** : immobilier (annonces, bail, loyer automatique, foncier).
- **MP08 Intelligence** : KIMIA (LLM, Vision, Agent), SANDRA.
- **MP11 Énergie** : kits solaires (150 W et 500 W), paiement à l'usage, suivi IoT, crédits carbone.
- **MP13 Planète** : agro (catalogue cultures, météo, prix du marché), crédits carbone.
- **MP14 Mobilité** : taxi/VTC, livraison, suivi de colis, drone.
- **MP16 Commerce** : AXIA Market (annonces temporaires 7/15/30 jours, négociation, paiement MoMo, livraison), e-commerce.
- **MP18 Social** : AXIA Pulse, chat, groupes, communautés, parrainage.
- **MP04, MP07, MP09, MP10, MP12, MP15, MP17, MP19, MP20** : contenu à définir.

## Règles de lancement

- Interfaces publiques visibles avec statuts transparents : opérationnel, bêta, Bientôt opérationnel.
- Ne jamais déclarer une intégration fonctionnelle si elle n'est pas connectée.
- Paiements, transferts et mouvements financiers réels désactivés tant que les intégrations, tests, sécurité et validations ne sont pas terminés.
