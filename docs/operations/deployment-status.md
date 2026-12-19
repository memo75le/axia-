# État des déploiements AXIA

## Déployable immédiatement depuis le dépôt
- Contrôles GitHub Actions à chaque push/PR sur les branches ciblées.
- Passerelle API de fondation exécutable sur Node.js 20+ et conteneurisable.
- Site institutionnel statique prêt à être configuré comme projet Vercel.

## Non déployé
- Aucun projet Vercel n'a été créé ni lié au dépôt.
- Aucun service Orange Cloud n'a été provisionné.
- Aucun domaine, certificat, secret, base de données ou réseau cloud n'a été configuré.
- Aucun endpoint métier n'est publié.

## Garde-fous
La passerelle ne sert que les endpoints techniques de santé et répond 404 pour les routes métier non enregistrées. Le site porte une mention de préparation et son contenu doit être validé avant publication publique.
