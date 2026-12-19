# AXIA — moteur de règles d'accès inter-domaines (V3)

## Objet
Fournir un garde-fou déterministe et réutilisable par les 20 plateformes avant toute opération métier. Le module est indépendant des transports HTTP, bases de données et fournisseurs d'identité.

## Contrat
`authorizeDomainAction({subject, resource, action})` retourne :
- `{allowed: true, code: "ALLOW"}` si toutes les conditions sont satisfaites ;
- un refus explicite si la requête est invalide, traverse un tenant, demande une classe de données non autorisée ou ne possède pas la permission exacte.

Le sujet doit être construit côté serveur à partir d'une identité authentifiée et vérifiée. Le module ne réalise ni authentification, ni session, ni stockage de permissions.

## Règles appliquées
1. Refus par défaut des entrées incomplètes.
2. Isolation stricte du tenant.
3. Autorisation explicite par permission `MPxx:action`.
4. Autorisation explicite de la classe de données.
5. Les actions financières sensibles listées dans le module sont réservées à MP01 (AXIA Finance).

## Limites et risques
- [ALERTE] Ce moteur ne remplace pas une authentification, une autorisation serveur complète, une MFA, une journalisation protégée ou une revue de sécurité.
- [À FOURNIR] Source de vérité des rôles, permissions et classifications métier à valider par les responsables AXIA.
- [HYPOTHÈSE] Les identifiants de tenant sont fournis par une couche serveur de confiance.
- Aucun endpoint public ni route API n'est défini dans cette version.

## Vérification
`npm test` exécute les tests de politique. `npm run check:policy` exécute uniquement cette suite ciblée.
