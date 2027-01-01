# AXIA ID — identité, inscription et cycle de vie client

**Statut au 1er janvier 2027 :** point d’entrée client, flux OIDC, sessions révocables, organisations et demandes d’accès implémentés dans la PR #93 ; fournisseur OIDC et base de données restent à configurer/exécuter avant toute inscription réelle. Pas de déploiement ni d’activation de production.

## 1. Décision d’architecture

AXIA ID est le service transverse unique d’identité et d’authentification. Il ne faut pas créer un compte indépendant pour chaque plateforme.

- **AXIA Catalogue** : vitrine publique, découverte et CTA « Créer un compte / Se connecter ».
- **AXIA ID** : identité, authentification, MFA, sessions, récupération, consentements et fédération.
- **AXIA Console** : espace client après authentification ; organisations, projets, plateformes, accès, API, usage, coûts, facturation et support.
- **AXIA Console-Dev** : espace privé du personnel technique et des administrateurs, avec contrôle renforcé.
- **Plateformes MP01–MP20** : consomment l’identité AXIA ID et les autorisations de plateforme ; elles ne créent pas leur propre identité concurrente.
- **Entités commerciales** : propriétaires métier distincts des plateformes ; un compte peut être membre de plusieurs organisations/entités selon des appartenances explicites.

## 2. Parcours public

1. Le visiteur arrive sur AXIA Catalogue.
2. Il choisit « Créer un compte » ou « Se connecter ».
3. Il choisit le profil : particulier, organisation/entreprise, développeur, partenaire/vendeur.
4. AXIA ID vérifie l’adresse e-mail ou le téléphone par un canal configuré.
5. Le client renseigne le profil minimal et accepte les CGU, la politique de confidentialité et les consentements requis.
6. Il crée un espace personnel ou une organisation ; pour une organisation, le créateur devient owner.
7. Il choisit une ou plusieurs plateformes et demande les accès.
8. Le moteur d’autorisations applique les droits par organisation, plateforme, projet et environnement.
9. AXIA Console présente les espaces réellement accessibles.
10. Le client configure MFA et les options de récupération.

La connexion utilise un fournisseur OIDC/OAuth 2.1 avec Authorization Code + PKCE. Les mots de passe ne sont pas gérés par les interfaces AXIA. Aucun secret n’est stocké dans le navigateur, dans Git ou dans Notion.

## 3. Types de comptes et rôles

| Type de profil | Usage | Rôles possibles |
|---|---|---|
| Particulier | Espace personnel et services grand public | owner, viewer |
| Entreprise / organisation | Espace d’équipe, projets et contrats | owner, admin, operator, viewer |
| Développeur | Projets API, environnements et clés | owner, admin, operator, viewer |
| Partenaire / vendeur | Accès métier après contrôle | owner, admin, operator, viewer |
| Personnel AXIA | Console-Dev et opérations internes | rôles internes distincts, MFA obligatoire |

Les rôles owner/admin/operator/viewer existants sont des rôles d’organisation ; ils ne suffisent pas à autoriser les opérations internes de Console-Dev. Les permissions internes doivent rester séparées et deny-by-default.

## 4. Modèle de données cible

- user_identities : identité externe stable (issuer, subject), état, e-mail/téléphone vérifiés, timestamps.
- user_profiles : nom affiché, langue, pays, préférences non sensibles.
- organizations : organisation, type, nom légal/affiché, état, pays, références de vérification.
- organization_memberships : identité, organisation, rôle, statut, date d’entrée/sortie.
- projects : projets et environnements d’une organisation.
- platform_entitlements : organisation, plateforme MP, plan, statut, dates, source d’approbation.
- access_requests : demande d’accès, motif, statut, décisionnaire, trace d’audit.
- invitations : organisation, adresse cible, rôle proposé, expiration, jeton haché, état.
- sessions / refresh_sessions : identifiants opaques hachés, appareil, expiration, révocation.
- consent_records : version du document, finalité, choix, horodatage et preuve.
- audit_events : création, connexion, échec, MFA, invitation, changement de rôle, accès et révocation.

Ne jamais stocker de mot de passe AXIA si un fournisseur OIDC est utilisé. Les jetons de session et invitations sont hachés au repos ; les données personnelles sont minimisées, chiffrées et soumises à une politique de rétention.

## 5. Accès plateforme

- L’inscription crée une identité ; elle n’ouvre pas automatiquement les 20 plateformes.
- La découverte publique du catalogue ne nécessite pas de compte.
- L’accès à une plateforme est demandé ou accordé selon le type de service, le contrat et le statut réel.
- Une approbation crée une entitlement liée à organization_id, platform_code, plan et environnement.
- Une plateforme vérifie l’identité, l’appartenance, l’entitlement et la permission à chaque requête sensible.
- Les clés API appartiennent à un projet/organisation, jamais à un simple profil navigateur ; affichage unique, rotation, révocation et scopes.
- Les opérations financières, KYC, crédit, trading, investissement et paiement restent bloquées tant que licences, partenaires, contrôles et validations ne sont pas achevés.

## 6. Écrans requis

1. /account/ : accueil inscription/connexion et choix de profil.
2. /account/register : création d’identité et vérification de canal via OIDC.
3. /account/login : connexion et MFA.
4. /account/recovery : récupération et révocation des sessions.
5. /account/organizations : créer, rejoindre et changer d’organisation.
6. /account/invitations : accepter/refuser invitation.
7. /account/platform-access : demander/suivre accès aux plateformes.
8. /console/profile : profil, sécurité, consentements et appareils.
9. /console/members : invitations, rôles, départ et révocation.
10. /console/projects : projets, environnements, clés, quotas et journaux.

## 7. Contrats API attendus

- GET /api/v1/identity/config — état public minimal : inscription disponible ou non, méthodes activées.
- GET /api/v1/identity/login — démarrer le flux OIDC, avec state, nonce et PKCE.
- GET /api/v1/identity/callback — valider le retour OIDC et établir une session sécurisée.
- POST /api/v1/identity/logout — révoquer la session.
- GET /api/v1/me — identité et organisations actives.
- POST /api/v1/organizations — créer une organisation et membership owner.
- POST /api/v1/organizations/{id}/invitations — inviter un membre.
- POST /api/v1/invitations/{token}/accept — accepter une invitation à usage unique.
- POST /api/v1/platform-access-requests — demander un accès.
- GET /api/v1/platform-access-requests — suivre ses demandes.
- GET /api/v1/organizations/{id}/entitlements — consulter les accès approuvés.

Les endpoints ne doivent être exposés qu’après définition du fournisseur OIDC, du stockage des sessions, des migrations, du rate-limit, de l’anti-automation, de la politique e-mail/SMS et des tests de sécurité.

## 8. États UI obligatoires

NOT_CONFIGURED, INVITATION_ONLY, REGISTRATION_OPEN, VERIFICATION_REQUIRED, PENDING_REVIEW, ACTIVE, SUSPENDED, RECOVERY_REQUIRED, CLOSED.

L’interface doit afficher l’état réel et ne jamais simuler une connexion, un compte, une invitation ou une approbation. Le point d’entrée livré dans ce lot affiche explicitement que l’inscription et la connexion sont indisponibles tant que le fournisseur d’identité n’est pas raccordé.

## 9. Tests d’acceptation

- Un visiteur peut trouver inscription et connexion depuis la vitrine.
- Aucun mot de passe, document KYC ou secret n’est collecté par une page statique.
- L’identité globale peut rejoindre plusieurs organisations sans doublon d’identité.
- L’organisation et ses membres sont isolés côté serveur.
- Aucun accès plateforme n’est accordé implicitement à l’inscription.
- Une invitation est limitée dans le temps, à usage unique et révocable.
- Un changement de rôle est journalisé et immédiatement appliqué.
- MFA, récupération et révocation invalident les sessions concernées.
- Un client ne peut jamais ouvrir Console-Dev par le seul fait de posséder un compte client.
- Les opérations financières restent désactivées sans autorisations et intégrations validées.

## 10. Dépendances et blocages explicites

- Choix et configuration du fournisseur OIDC (issuer, client, redirect URI, clés, rotation).
- Domaine HTTPS et URLs de callback validées.
- Fournisseur e-mail et/ou SMS avec politique anti-abus.
- Migration de données et règles de conservation.
- Règles de vérification des organisations/partenaires selon pays et domaine.
- Politique d’accès et catalogue des offres validés.
- Tests E2E multi-organisation, sécurité, accessibilité et récupération.

**État vérifié :** la base SQL existante possède organizations, user_identities et organization_memberships, et le backend sait vérifier un JWT RS256 puis résoudre un membership actif. Mais il n’existe pas encore de parcours public d’inscription/connexion ni de fournisseur OIDC configuré. C’est la lacune que ce lot rend visible et spécifie ; ce PR ne prétend pas la combler en production.

## 11. Implémentation disponible dans la PR #93

Le backend expose maintenant les routes suivantes sous `/api/v1/identity` :

- `GET /config` : indique si le fournisseur OIDC est configuré et si l’inscription est ouverte.
- `GET /login`, `POST /login` pour les invitations et `GET /callback` : Authorization Code + PKCE, state signé, nonce, validation de l’ID token RS256. Le jeton d’invitation est transmis au backend par POST, puis conservé dans le state signé, pas dans l’URL du fournisseur.
- `POST /logout` : révocation de la session serveur et suppression des cookies.
- `GET /me` et `GET /organizations` : identité, profil (nom affiché, pseudo, vérifications), espace actif et appartenances.
- `PUT /profile` : modifier le nom affiché et le pseudo AXIA.
- `GET /login?profile_type=...` : conserver le choix de profil (particulier, développeur, entreprise, association, partenaire, vendeur ou organisme public) pendant l’inscription ; les organisations partenaires, vendeurs et publiques sont créées en attente de vérification.
- `POST /organizations` et `POST /organizations/switch` : créer une organisation et changer d’espace.
- `GET /platform-access` et `POST /platform-access` : consulter les autorisations et demander un accès MP.

Les sessions navigateur sont des jetons opaques stockés sous forme de SHA-256 en base, en cookies HttpOnly/Secure selon l’environnement, avec cookie CSRF lié à la session et vérifié contre la valeur conservée en base. Les mutations exigent le jeton CSRF. Le dépôt inclut un realm Keycloak local de développement ; il n’est ni lancé ni provisionné automatiquement. Les transactions PostgreSQL sont validées explicitement dans l’adaptateur DB.

Migration : `database/migrations/0003_customer_identity.sql`. Le fichier est monté par le compose principal pour une base neuve. Pour une base déjà initialisée, appliquer explicitement la migration avant de démarrer la nouvelle version avec `bash scripts/identity-migrate.sh` ; les scripts d’initialisation PostgreSQL ne rejouent pas automatiquement les fichiers sur un volume existant. L’adaptateur PostgreSQL valide maintenant ses transactions d’écriture explicitement.

## 12. Fournisseur OIDC local

Un realm de développement Keycloak est fourni dans `infra/identity/keycloak/realm-axia-local.json` et le service dans `docker-compose.identity.yml`.

- Démarrer le fournisseur : `docker compose -f docker-compose.identity.yml up -d`.
- L’administration locale est disponible sur `http://localhost:8080`.
- Le realm importé est `axia`, client public `axia-console`, flux Authorization Code et PKCE S256.
- Pour le test local, le realm permet l’inscription et ne demande pas la vérification e-mail. Ce réglage est exclusivement destiné au développement.
- Quand le backend est lancé directement sur l’hôte, configurer `AXIA_OIDC_ISSUER=http://localhost:8080/realms/axia`, `AXIA_OIDC_CLIENT_ID=axia-console`, `AXIA_OIDC_REDIRECT_URI=http://localhost:8000/api/v1/identity/callback`, un `AXIA_SESSION_SECRET` aléatoire et `AXIA_ALLOW_REGISTRATION=true`.
- Ne pas réutiliser le realm de développement, son compte admin ou ses réglages en production. Une instance HTTPS, une vérification e-mail, MFA, SMTP/SMS et une configuration d’origine/callback de production sont nécessaires.

## 13. Éléments restant à raccorder

- SMS OTP et numéro de téléphone vérifié : colonnes préparées, fournisseur SMS et flux OTP non implémentés.
- Envoi e-mail automatique d’invitations : non raccordé ; création, listing, acceptation par adresse vérifiée et révocation d’un jeton à usage unique sont disponibles côté API. Le lien d’invitation est à transmettre manuellement pour l’instant.
- Approbation administrative des demandes et création d’entitlements actifs : demandes persistées, console d’approbation à construire.
- Profil client modifiable, pseudo unique, récupération, fermeture/export et gestion des sessions/appareils : à compléter.
- Abonnements et facturation : restent liés aux systèmes financiers et au fournisseur de facturation, non activés.
- Console-Dev doit utiliser une fédération et des rôles internes séparés ; un compte client ne doit jamais suffire à ouvrir les opérations internes.
- Tests d’intégration contre un vrai fournisseur OIDC, PostgreSQL, e-mail/SMS et tests E2E navigateur restent nécessaires.

Aucune route ne crédite de wallet, n’ouvre de compte bancaire, ne réalise de KYC, ne déclenche de transfert, de trading ou de paiement réel.
