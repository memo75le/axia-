# U-ARCH-INTERNET

Phase 1 chantier réseau de 20 plateformes atomiques strictement indépendantes.

## Contraintes

- Aucun frontend
- Aucune interface publique
- Aucun port HTTP/gRPC/GraphQL exposé
- Aucun contrat inter-plateformes
- Aucun DNS, CA, load balancer, état ou ressource partagée
- 1 350 feuilles atomiques par plateforme
- 27 000 feuilles atomiques au total

## Plateformes

1. `platform-01-identite`
2. `platform-02-secrets`
3. `platform-03-configuration`
4. `platform-04-schemas`
5. `platform-05-politiques`
6. `platform-06-stockage`
7. `platform-07-index-recherche`
8. `platform-08-audit`
9. `platform-09-synchronisation`
10. `platform-10-ordonnanceur`
11. `platform-11-runtime-calcul`
12. `platform-12-workflow`
13. `platform-13-regles-metier`
14. `platform-14-bus-evenements`
15. `platform-15-file-messages`
16. `platform-16-notifications`
17. `platform-17-quotas`
18. `platform-18-facturation-interne`
19. `platform-19-sante`
20. `platform-20-metriques`

## Vérification

```sh
make verify
make test
```
