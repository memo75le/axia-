# AXIA Nolva, Bibliothèque AXIA et AXIA Security

## AXIA Nolva
Le premier lot reconstruit un atelier de création visuelle autonome : zone de travail SVG, ajout de texte et de formes, import d'images, couleur, sélection et export SVG/PNG. Les exports sont des fichiers réels produits dans le navigateur. Ce lot n'est pas encore un éditeur vidéo, une plateforme collaborative ni un moteur de rendu 3D.

## Bibliothèque AXIA
La bibliothèque du premier lot accepte les images importées par l'utilisateur et les conserve dans IndexedDB sur le navigateur courant. Elle permet de réutiliser ou supprimer ces ressources depuis AXIA Nolva. Il n'y a pas encore de synchronisation cloud, partage entre utilisateurs, antivirus serveur, contrôle de droits ni sauvegarde distante. Les ressources ne quittent pas l'appareil via ce module.

## AXIA Security
Le module serveur `src/security/crypto.js` utilise AES-256-GCM fourni par Node.js, avec nonce aléatoire de 96 bits et tag d'authentification de 128 bits. Les clés de 32 octets sont injectées par un gestionnaire de secrets ou l'environnement ; aucune clé par défaut n'existe. Les données associées (AAD) peuvent lier le contenu à un `entity_id`.

### Limites et exigences avant production
- Le module n'est pas un service HTTP, un KMS ou un HSM.
- La rotation, la révocation, les sauvegardes, le contrôle d'accès et l'audit des clés restent à implémenter côté serveur.
- Aucun stockage de mots de passe n'est implémenté ici. Ajouter Argon2id via une bibliothèque maintenue et revue avant d'activer les comptes.
- Ed25519, X25519, ML-KEM-768 et ML-DSA ne sont pas déclarés disponibles tant qu'une implémentation maintenue, testée et approuvée n'est pas intégrée.
- Ne jamais réutiliser un nonce avec la même clé. Ne pas placer les clés dans le frontend, Git ou les journaux.
- Faire auditer l'implémentation et la configuration avant toute donnée réelle ou mise en production. Les scripts embarqués des interfaces sont également analysés par le contrôle de syntaxe automatisé.

## Modèle de données
Tout enregistrement métier doit porter un `entity_id` validé contre le registre officiel des 12 entités. Le chiffrement authentifié peut inclure cette valeur comme AAD pour empêcher le déplacement silencieux d'un enregistrement entre entités.
