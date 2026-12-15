# AXIA — instructions communes pour GitHub Copilot

## Autorité des décisions
- Le dépôt et ses documents officiels sont la source de vérité technique. En cas de contradiction, ne tranche pas silencieusement : documente le conflit et demande une décision.
- Identité : marque publique **AXIA** ; raison sociale **AXIA Imperium Kimia Global**. Conserver exactement **A-I Kimia Solar**.
- Distinguer strictement les **20 mégapôles publics MP01–MP20**, les **12 entités commerciales** et les **4 pôles internes A–D**. Ne jamais les fusionner dans un même registre.
- Préserver les noms, IDs, frontières de modules et décisions déjà actées. Lire les documents pertinents avant toute modification structurante.

## Façon de travailler
1. Inspecter l'arborescence, les conventions, les tests et l'historique avant de coder.
2. Définir un périmètre petit, livrable et vérifiable. Privilégier une tranche verticale fonctionnelle plutôt qu'une grande quantité de fichiers vides.
3. Réutiliser les composants et services existants ; ne pas dupliquer une fonctionnalité.
4. Implémenter du vrai code maintenable, avec validations, gestion d'erreurs, accessibilité et tests. Pas de TODO, `pass`, faux succès ou données fictives présentées comme réelles.
5. Lancer les commandes disponibles (`npm run check`, `npm test` et tests ciblés) et rapporter exactement les résultats, y compris les échecs.
6. Mettre à jour la documentation et les exemples quand le comportement change.
7. Travailler uniquement sur la branche explicitement assignée à la tâche et ouvrir une PR pour revue.

## Architecture et sécurité
- Respecter la stack réellement présente dans le dépôt ; ne pas migrer arbitrairement.
- Ne jamais inventer de routes API, contrats, fournisseurs, identifiants ou schémas. Vérifier les sources originales.
- Aucun secret, token, clé privée ou donnée personnelle dans le code, les logs, les commits ou le frontend. Utiliser variables d'environnement et gestionnaire de secrets.
- Les paiements restent informatifs ou en sandbox tant qu'une intégration réelle n'a pas été autorisée, documentée et testée. Ne jamais simuler une transaction en la présentant comme réelle.
- AXIA n'est pas à présenter comme une banque agréée. Toute fonction financière réglementée exige analyse juridique, partenaire agréé et contrôles adaptés.
- Ne pas connecter de fournisseur live, ne pas créer de frais d'infrastructure, ne pas publier de service public et ne pas déployer en production sans autorisation humaine explicite.
- Ne jamais fusionner dans `main`, modifier les secrets du dépôt ou supprimer des données sans approbation humaine.

## Interface et expérience
- Respecter l'identité visuelle existante : application sombre avec accents bleu/or ; sites institutionnels à fond clair lorsque spécifié.
- Mobile-first, responsive, accessible au clavier, contrastes lisibles, réduction des animations respectée.
- Les scènes 3D doivent rester progressives et facultatives ; le contenu et les actions principales restent accessibles sans WebGL.

## Définition de terminé
Une tâche est terminée seulement si le code est présent, les tests pertinents ont été exécutés, les limites connues sont documentées et une PR lisible est ouverte. Ne prétends jamais qu'une fonctionnalité est en production si elle ne l'est pas.
