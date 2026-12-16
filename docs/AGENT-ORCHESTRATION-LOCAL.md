# AXIA — orchestration locale des agents

## Ce qui fonctionne dans cette tranche

- Enregistrement d'agents spécialisés avec types de tâches explicites.
- Routage d'une tâche vers le premier agent compatible.
- Exécution locale du gestionnaire de tâche fourni par le développeur.
- États de tâche et journal d'audit des événements soumis, démarrés, terminés ou échoués.
- Garde-fou d'usage avec plafonds par tâche, agent et budget global.
- Limite d'appels par minute dans le garde-fou.
- Fournisseurs IA fermés par défaut : aucun appel Gemini, OpenAI ou Anthropic n'est effectué.

## Ce qui ne fonctionne pas encore

Ce module n'est pas un service d'agents autonome en arrière-plan. Il ne démarre pas lui-même un processus permanent et ne lance pas de modèles externes. Les agents de cette tranche sont des fonctions locales enregistrées par le code. Le journal d'audit et le compteur de tokens sont en mémoire dans ce prototype ; ils ne constituent pas encore une comptabilité persistante ni un calcul monétaire.

## Prochaine étape

1. Persister les événements d'audit et les métriques.
2. Ajouter un worker long-running avec arrêt propre et reprise après panne.
3. Ajouter un adaptateur LLM neutre et un adaptateur Gemini configuré par variables d'environnement serveur.
4. Brancher les métriques réelles retournées par le fournisseur, sans jamais exposer les clés.
5. Garder les appels réels désactivés jusqu'à validation des budgets et autorisation explicite.
