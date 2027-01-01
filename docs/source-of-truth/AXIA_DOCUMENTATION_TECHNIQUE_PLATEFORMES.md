# AXIA — Documentation technique des plateformes (v1.0, 30 décembre 2026)

> **Source :** document fourni par le propriétaire le 29/12/2026 (`AXIA_Documentation_Technique.docx`),
> converti tel quel en Markdown. **Statut :** référence de conception — les marqueurs `[HYPOTHÈSE]`
> signalent les propositions à valider. Aucune fonction n'est déclarée opérationnelle.

## 1. Comment utiliser ce document

Niveaux : Groupe, Plateforme, Produit, Module, Fonction, Atomes. Un développeur prend une fonction, construit tous ses atomes (écrans, champs, API, données, règle, erreurs, tests) et la livre seule.
Une fonction = une branche Git = une demande de fusion.
Ordre de travail : données, API, tests, puis écrans.
Terminée quand les tests passent, la documentation d’API est à jour et une autre personne a relu.

## 2. Socle commun

### 2.1 Architecture 3 tiers
Présentation : sites web (React, fond clair), application mobile (React Native, TypeScript).
Métier : API FastAPI (Python 3.12), un module par domaine dans une seule application ; on sépare en services seulement quand la charge l’exige. [HYPOTHÈSE]
Données : PostgreSQL 16, Redis pour cache et limitation de débit, stockage objet pour les pièces.

### 2.2 Conventions d’API
Préfixe /v1. JSON. Jeton d’accès court (15 min) et jeton de renouvellement révocable.
En-tête Idempotency-Key obligatoire sur toute opération d’argent.
Montants en entiers XAF, jamais en nombre à virgule. Dates en UTC.
Erreur : { code, message, request_id }. Codes HTTP : 400, 401, 403, 404, 409, 422, 429, 503.
Listes paginées par curseur, 50 éléments au maximum.

### 2.3 Données communes
user(id uuid, phone unique, password_hash, status, created_at)
kyc_case(id, user_id, level, status, documents, reviewed_by)
account(id, owner_id, type, currency)
journal(id, reference unique, created_at) et ledger_entry(journal_id, account_id, debit, credit) : la somme des débits égale la somme des crédits ; aucune ligne n’est modifiée ni effacée.
audit_log(actor, action, object, before, after, at) : ajout seul.

### 2.4 Sécurité obligatoire
Mots de passe hachés avec Argon2id et vérifiés à chaque connexion.
Aucun secret dans le code : le service refuse de démarrer si une variable manque.
TLS partout ; chiffrement AES-256-GCM des pièces d’identité avec bibliothèque reconnue.
Rôles : client, agent, contrôleur, administrateur. Double validation pour les actions sensibles.
Limite de tentatives sur connexion, PIN et code SMS.
Sauvegarde quotidienne et restauration testée chaque mois.

### 2.5 Environnements et livraison
local (Docker Compose), test (bac à sable des opérateurs), production.
À chaque demande de fusion : format, analyse statique, tests, recherche de secrets.
Déploiement en production après validation humaine ; retour arrière préparé.
Journaux structurés, alertes sur erreurs, latence et écarts comptables.

## Carte des plateformes

AXIA Banques : KimiaPay, Kimia Bank virtuel, Kimia Pro Trading, AXIA Investissements.
AFRI-K Shop, AXIA Entreprise, AXIA IA (Kimia IA).
IMNA (immobilier, séjour), Énergie et BTP (dont A-I Kimia Solar), Agri-Tech, Juridique (ASJ), éducation (Africa Développement AXIA), santé et recherche (ADT), AXIA Dev Technologie.
Outils internes : AXIA OS Pilot, AXIA Nolva.

## 3. Plateforme AXIA Banques

Produits : KimiaPay (paiement), Kimia Bank virtuel, Kimia Pro Trading, Investissement. Construire d’abord Identité, Transferts et Mobile Money.

### 3.1 Identité
**Inscription** — Écrans : téléphone, code SMS, mot de passe. Champs : téléphone, code à 6 chiffres, mot de passe (8 caractères au moins). API : POST /v1/auth/register, POST /v1/auth/verify. Données : user, otp(phone, hash, expires_at, tries). Règle : code valable 5 minutes, 3 essais. Erreurs : numéro déjà utilisé, code expiré, trop d’essais. Tests : code faux, code expiré, double inscription.
**Connexion** — Écrans : connexion, PIN. Champs : téléphone, mot de passe, appareil. API : POST /v1/auth/login, /refresh, /logout. Données : session(user_id, device, refresh_hash, revoked_at). Règle : blocage temporaire après 5 échecs. Erreurs : identifiants invalides, compte bloqué. Tests : mauvais mot de passe refusé, jeton révoqué refusé.
**Vérification d’identité (KYC)** — Écrans : pièce, selfie, statut. Champs : type de pièce, numéro, photos. API : POST /v1/kyc, GET /v1/kyc/me. Données : kyc_case. Règle : décision par un contrôleur ; les plafonds dépendent du niveau. Erreurs : image illisible, pièce expirée. Tests : un client ne voit que son dossier.

### 3.2 Transferts
**Envoyer** — Écrans : destinataire, montant, confirmation, reçu. Champs : numéro ou @pseudo, montant, note, PIN. API : POST /v1/transfers/quote, POST /v1/transfers. Données : transfer, journal, ledger_entry. Règle : frais 1 %, minimum 100 XAF, maximum 5 000 XAF. Erreurs : solde insuffisant, destinataire inconnu, plafond dépassé. Tests : bornes des frais, double clic sans double débit.
**Demander de l’argent** — Écrans : demande, liste des demandes. Champs : payeur, montant, motif. API : POST /v1/requests, POST /v1/requests/{id}/accept. Données : payment_request. Règle : expire après 7 jours [HYPOTHÈSE] ; l’acceptation crée un transfert. Erreurs : demande expirée, déjà payée. Tests : une demande ne se paie qu’une fois.
**Historique et reçu** — Écrans : liste, détail. Champs : filtres date, type, statut. API : GET /v1/transfers, GET /v1/transfers/{id}. Données : transfer. Règle : un client ne lit que ses opérations. Erreurs : opération introuvable. Tests : accès à l’opération d’autrui refusé.
**Annulation et litige** — Écrans : signaler, suivi. Champs : opération, motif. API : POST /v1/transfers/{id}/disputes. Données : dispute. Règle : un transfert réussi ne s’efface jamais : on passe une écriture inverse. Erreurs : délai dépassé. Tests : écriture inverse équilibrée.

### 3.3 Mobile Money (via PawaPay)
PawaPay couvre MTN et Airtel au Congo (codes MTN_MOMO_COG et AIRTEL_COG, XAF). Confirmer la disponibilité avec PawaPay avant le lancement.
**Dépôt** — Écrans : opérateur, montant, attente, résultat. Champs : numéro, opérateur, montant. API : POST /v1/momo/deposits, POST /v1/webhooks/pawapay. Données : momo_operation(id, provider, external_id, status). Règle : créditer seulement après statut final confirmé ; un rappel reçu deux fois ne crédite qu’une fois. Erreurs : refus client, opérateur indisponible, expiration. Tests : rappel en double, rappel absent puis vérification.
**Retrait** — Écrans : montant, confirmation, résultat. Champs : numéro, montant, PIN. API : POST /v1/momo/withdrawals. Données : momo_operation, ledger_entry. Règle : réserver les fonds avant l’envoi, libérer en cas d’échec. Erreurs : solde insuffisant, échec opérateur. Tests : échec qui restitue le solde.
**Rapprochement** — Écrans : tableau de l’agent. Champs : date, opérateur. API : GET /v1/admin/reconciliation. Données : reconciliation_item. Règle : comparaison quotidienne avec le relevé PawaPay. Erreurs : écart détecté. Tests : écart provoqué et signalé.

### 3.4 Carte, investissement, trading
**Carte virtuelle** — Écrans : carte, blocage, plafonds. Champs : plafond, statut. API : POST /v1/cards, PATCH /v1/cards/{id}. Données : card(id, token_partenaire, last4, status). Règle : le numéro complet reste chez l’émetteur agréé. Erreurs : émetteur indisponible. Tests : blocage immédiat.
**Investir** — Écrans : projets, fiche, souscription. Champs : projet, montant. API : GET /v1/projects, POST /v1/subscriptions. Données : project, subscription. Règle : risques affichés et acceptés ; aucun rendement garanti. Erreurs : projet clos, montant minimal. Tests : souscription après clôture refusée.
**Ordre de trading** — Écrans : marché, ordre, portefeuille. Champs : actif, sens, montant. API : POST /v1/orders, GET /v1/positions. Données : order, position. Règle : exécution chez un intermédiaire agréé. Erreurs : marché fermé, solde insuffisant. Tests : ordre répété sans doublon.

## 4. Plateforme AFRI-K Shop

Trois applications : Simple (acheter), Pro (vendre), Admin (contrôler). Réutilise Identité et Transferts.
**Publier un produit** — Écrans : formulaire, aperçu. Champs : titre, prix, stock, photos, ville. API : POST /v1/listings. Données : listing. Règle : publication après contrôle. Erreurs : photo refusée, prix invalide. Tests : un vendeur ne modifie que ses annonces.
**Commander** — Écrans : panier, adresse, paiement. Champs : articles, quantité, adresse. API : POST /v1/orders/shop. Données : shop_order, order_line, escrow. Règle : paiement séquestré jusqu’à la livraison [HYPOTHÈSE]. Erreurs : rupture de stock. Tests : deux acheteurs sur le dernier article.
**Livrer et clore** — Écrans : suivi, code de remise. Champs : code de livraison. API : POST /v1/orders/shop/{id}/deliver. Données : delivery. Règle : le code libère le paiement au vendeur. Erreurs : code faux. Tests : libération unique.

## 5. Plateforme AXIA Entreprise

Kimia Bizness, AXIA Collab et ressources humaines. [HYPOTHÈSE] de regroupement.
**Créer une organisation** — Écrans : entreprise, membres, rôles. Champs : nom, pays, invitations. API : POST /v1/orgs, POST /v1/orgs/{id}/members. Données : org, membership. Règle : chaque donnée porte un org_id. Erreurs : invitation expirée. Tests : aucune lecture entre deux organisations.
**Messagerie d’équipe** — Écrans : canaux, conversation. Champs : canal, texte, fichier. API : POST /v1/channels/{id}/messages, WebSocket /v1/ws. Données : channel, message. Règle : membres seulement. Erreurs : fichier trop lourd. Tests : reconnexion sans perte ni doublon.
**Créer un compte employé** — Écrans : fiche, poste, accès. Champs : identité, poste, rôle. API : POST /v1/employees. Données : employee. Règle : créé par les RH ; accès coupés au départ. Erreurs : doublon. Tests : départ qui révoque les sessions.

## 6. Plateforme AXIA IA

Assistants pour les services et filiales du groupe, usage interne d’abord.
**Conversation** — Écrans : liste, discussion. Champs : message. API : POST /v1/ai/conversations/{id}/messages. Données : conversation, ai_message. Règle : indiquer que la réponse vient d’une IA ; aucune action d’argent sans confirmation humaine. Erreurs : modèle indisponible, quota atteint. Tests : quota, données d’un autre client inaccessibles.
**Base de connaissances** — Écrans : dépôt de documents, sources. Champs : document, droits. API : POST /v1/ai/documents. Données : document, chunk, embedding. Règle : réponses avec sources, droits respectés. Erreurs : format refusé. Tests : document supprimé qui n’est plus cité.
**Évaluation des modèles** — Écrans : jeux de tests, notes. Champs : modèle, jeu. API : POST /v1/ai/evals. Données : eval_run, score. Règle : licence de chaque modèle enregistrée ; aucun passage en production sans note minimale. Erreurs : jeu vide. Tests : résultat reproductible.

## 7. Plateformes des filiales

### 7.1 Plateforme IMNA (immobilier et séjour)
IMNA Services, Axia Immobilier, IMNA Stay.
**Annonce de bien** — Écrans : recherche, fiche, publication. Champs : type, ville, prix, photos. API : GET /v1/properties, POST /v1/properties. Données : property. Règle : publication après vérification du droit de louer ou vendre. Erreurs : photo refusée, bien en double. Tests : seul le propriétaire modifie.
**Réserver un séjour** — Écrans : calendrier, réservation, paiement. Champs : dates, voyageurs. API : POST /v1/bookings. Données : booking, availability. Règle : aucune double réservation d’une même nuit. Erreurs : dates prises. Tests : deux réservations simultanées.
**Bail et loyers** — Écrans : contrat, échéancier, quittance. Champs : locataire, loyer, jour d’échéance. API : POST /v1/leases, GET /v1/leases/{id}/invoices. Données : lease, rent_invoice. Règle : quittance seulement après paiement confirmé. Erreurs : retard, montant partiel. Tests : une échéance par mois.
**Service mobilier** — Écrans : catalogue, commande, livraison. Champs : article, quantité, adresse. API : POST /v1/furniture-orders. Données : furniture_order. Règle : devis accepté avant fabrication. Erreurs : article indisponible. Tests : statuts dans l’ordre.

### 7.2 Plateforme Énergie et BTP
A-I Kimia Solar et Énergie & BTP.
**Étude solaire** — Écrans : questionnaire, résultat, devis. Champs : appareils, heures d’usage, ville. API : POST /v1/solar/estimates. Données : solar_estimate. Règle : résultat indicatif, validé par un technicien. Erreurs : donnée manquante. Tests : calcul vérifié sur des cas connus.
**Installation et maintenance** — Écrans : planning, fiche d’intervention. Champs : technicien, date, photos. API : POST /v1/interventions. Données : installation, intervention. Règle : clôture avec signature du client. Erreurs : créneau pris. Tests : conflit de planning refusé.
**Chantier** — Écrans : projet, lots, avancement, réserves. Champs : lot, budget, pourcentage. API : POST /v1/sites/{id}/progress. Données : work_site, task, expense. Règle : dépense au-delà du budget soumise à validation. Erreurs : budget dépassé. Tests : cumul des dépenses exact.

### 7.3 Plateforme Agri-Tech
Exploitants, récoltes et vente.
**Fiche d’exploitation** — Écrans : parcelles, cultures. Champs : surface, culture, date de semis. API : POST /v1/farms. Données : farm, plot, crop_cycle. Règle : fonctionne hors connexion puis synchronise. Erreurs : conflit de synchronisation. Tests : saisie hors ligne sans perte.
**Vente de récolte** — Écrans : offre, commande, enlèvement. Champs : produit, quantité, prix. API : POST /v1/harvest-offers. Données : harvest_offer. Règle : quantité réservée à la commande. Erreurs : stock insuffisant. Tests : pas de survente.

### 7.4 Plateforme juridique (ASJ)
Africa Services Juridiques.
**Demande d’assistance** — Écrans : formulaire, dossier. Champs : sujet, pays, pièces. API : POST /v1/legal/cases. Données : legal_case, document. Règle : accès limité au client et au juriste désigné. Erreurs : pièce illisible. Tests : accès d’un tiers refusé.
**Modèles de documents** — Écrans : choix, questions, aperçu. Champs : réponses, parties. API : POST /v1/legal/drafts. Données : template, draft. Règle : relecture par un juriste avant remise. Erreurs : champ manquant. Tests : version du modèle conservée.

### 7.5 Plateforme éducation (Africa Développement AXIA)
Formation, académie et copilotage de projets.
**Cours et leçons** — Écrans : catalogue, lecteur, progression. Champs : cours, leçon. API : GET /v1/courses, POST /v1/progress. Données : course, lesson, enrollment. Règle : reprise à la dernière position, même en connexion faible. Erreurs : accès non inscrit. Tests : progression conservée.
**Quiz et certificat** — Écrans : questions, score, certificat. Champs : réponses. API : POST /v1/quizzes/{id}/attempts. Données : attempt, certificate. Règle : correction côté serveur, certificat vérifiable. Erreurs : tentatives épuisées. Tests : score impossible à falsifier.
**Accompagnement de projet** — Écrans : fiche projet, jalons, mentor. Champs : objectif, jalons. API : POST /v1/projects/coaching. Données : coaching_project, milestone. Règle : jalon validé par le mentor. Erreurs : mentor indisponible. Tests : droits du mentor limités à ses projets.

### 7.6 Plateforme santé, pharmacie et recherche (ADT)
AXIA Dev Technologie agit d’abord comme intermédiaire. Activités soumises à autorisation sanitaire ; données de santé protégées.
**Mise en relation médicale** — Écrans : annuaire, rendez-vous. Champs : spécialité, date. API : POST /v1/appointments. Données : practitioner, appointment. Règle : professionnels vérifiés ; consentement explicite. Erreurs : créneau pris. Tests : aucun accès aux données d’un autre patient.
**Courtage pharmacie** — Écrans : recherche, demande à une officine. Champs : produit, ville. API : POST /v1/pharmacy/requests. Données : pharmacy, availability_request. Règle : délivrance par la pharmacie agréée seulement. Erreurs : produit sur ordonnance sans ordonnance. Tests : refus sans ordonnance.
**Projet de recherche** — Écrans : fiche, échantillons, résultats. Champs : protocole, mesures. API : POST /v1/research/records. Données : study, sample, result. Règle : résultats horodatés, versions conservées. Erreurs : unité incohérente. Tests : traçabilité de l’échantillon.

### 7.7 Services AXIA Dev Technologie
Demandes de développement pour les filiales et les clients.
**Demande de projet** — Écrans : formulaire, devis, suivi. Champs : besoin, délai, budget. API : POST /v1/dev/requests. Données : dev_request, quote, ticket. Règle : devis accepté avant le début. Erreurs : périmètre incomplet. Tests : changement de périmètre tracé.

### 7.8 AXIA OS Pilot
Poste de travail interne (ordinateur et téléphone).
**Bureau et menu** — Écrans : bureau, menu Démarrer, zones de travail. Champs : rôle. API : GET /v1/os/me/apps. Données : app_entry, workspace. Règle : chacun ne voit que les apps de son rôle. Erreurs : accès refusé. Tests : rôle modifié appliqué aussitôt.
**Pilotage et lancement** — Écrans : tableau de bord, bouton LANCER. Champs : étape, motif. API : POST /v1/os/launches. Données : launch_step. Règle : réservé à la haute autorité, confirmation et journal. Erreurs : droit insuffisant. Tests : refus pour tout autre rôle.

### 7.9 AXIA Nolva
Éditeur de design interne.
**Édition** — Écrans : canevas, calques, propriétés. Champs : texte, forme, image, couleur. API : GET /v1/designs, PUT /v1/designs/{id}. Données : design, layer, asset. Règle : sauvegarde automatique avec versions. Erreurs : conflit de version. Tests : annuler et rétablir fidèles.
**Export** — Écrans : choix du format. Champs : PNG ou PDF, taille. API : POST /v1/designs/{id}/export. Données : export_job. Règle : export identique à l’aperçu. Erreurs : image trop grande. Tests : polices incluses.

## 8. Sites web par plateforme

Cinq sites par service : vitrine, catalogue de services, application, support, média, avec un sélecteur commun en en-tête.
Fond clair, une couleur dominante et un accent, deux typographies au plus, sans emoji.
Liens intégrés dans les phrases.
Accessibilité WCAG 2.2 AA, lisible sur téléphone et connexion lente.
Page de confidentialité, conditions et contact sur chaque site.

## 9. Ordre de construction

Étape 1 : socle, identité, comptabilité à double entrée.
Étape 2 : transferts et Mobile Money en bac à sable.
Étape 3 : KYC, administration, rapprochement, sites KimiaPay.
Étape 4 : pilote limité, après accord juridique.
Étape 5 : AFRI-K Shop et AXIA Entreprise, puis les autres plateformes.

## 10. Conformité (Congo, zone CEMAC)

Les services de paiement demandent un agrément, ou un partenariat avec un prestataire agréé.
De nouveaux règlements CEMAC sur les services de paiement ont été adoptés en décembre 2026 : le juriste doit travailler sur le nouveau texte, pas seulement sur le règlement 04/18.
Cantonnement des fonds clients, contrôle interne et lutte contre le blanchiment à prévoir dès la conception.
Investissement, trading, carte et assurance ont chacun leurs autorisations propres. Ce document n’est pas un avis juridique.

## 11. Sources

PawaPay, documentation
Droit Médias Finance : règlements CEMAC adoptés en décembre 2026
