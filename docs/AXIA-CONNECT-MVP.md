# AXIA Connect (MP09) — première tranche fonctionnelle

## Objectif livré

Un portail web responsive qui donne un point d'entrée commun au registre des 20 plateformes publiques AXIA.

## Fonctions incluses

- Affichage des 20 plateformes à partir du registre canonique `src/platforms.js`.
- Recherche par nom, code MP et identifiant, sans sensibilité aux accents.
- Filtre par les quatre pôles internes.
- Accès direct à la page de domaine correspondante dans le site AXIA.
- Interface adaptée au mobile et au bureau, navigation clavier et prise en compte de la préférence de réduction des animations.
- Tests automatisés du catalogue, des recherches et des affectations.

## Lancer

Depuis la racine du dépôt :

```bash
python3 -m http.server 8000
```

Puis ouvrir `http://127.0.0.1:8000/apps/axia-connect/`.

Exécuter les contrôles :

```bash
npm run check
npm test
```

## Limites explicites

Cette tranche est un répertoire public navigable. Elle ne fournit pas encore de compte utilisateur, SSO, messagerie, appels, notifications, annuaire privé, gestion de rôles, backend utilisateur ni stockage personnel. Aucun compte, mot de passe ou donnée personnelle n'est collecté. Les liens de navigation ne signifient pas que les services métier sont déployés.

## Suite technique proposée

1. Définir les rôles et le modèle d'identité commun avant d'implémenter l'authentification.
2. Concevoir le contrat API d'identité et de session, avec tests de sécurité.
3. Ajouter l'annuaire utilisateur privé et les préférences de communication après validation du modèle de données et de la politique de confidentialité.
4. Ajouter notifications et messagerie comme modules séparés, avec contrôle d'accès et audit.
