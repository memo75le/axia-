# AXIA Catalogue — design et accessibilité v1

**Périmètre :** application publique apps/axia-catalogue.  
**Date :** 1er janvier 2027.  
**État :** amélioration de code et documentation ; audit WCAG complet non réalisé.

## Principes visuels repris du code existant

- Fond sombre, surfaces séparées, texte clair, accent or.
- Identité commune AXIA ; l'accent de plateforme peut être surchargé par une variable CSS sans imposer une palette identique aux 20 plateformes.
- Les statuts sont affichés en texte, pas uniquement par couleur.
- Les composants restent lisibles sur mobile et les fonctions non disponibles ne sont pas présentées comme actives.

## Tokens CSS

| Token | Valeur initiale | Usage |
|---|---|---|
| --axia-bg | #0c0d0f | fond global |
| --axia-surface | #15171a | cartes et surfaces |
| --axia-text | #f5f2e9 | texte principal |
| --axia-muted | #c7c7c2 | texte secondaire |
| --axia-border | #4a4d52 | bordures |
| --axia-accent | #e6c46a | accent AXIA |
| --axia-focus | #ffe08a | focus clavier |
| --axia-platform-accent | var(--axia-accent) | accent remplaçable par plateforme |

## Corrections incluses

- Correction de color-scheme : dark, cohérent avec le fond sombre.
- Focus clavier visible et renforcé, avec indicateur de repli pour les navigateurs sans `:focus-visible`.
- Cibles tactiles minimales de 44 px sur les boutons, résumés interactifs (Aide/Profil) et liens du fil d’Ariane ciblés.
- Indication de focus et états désactivés plus visibles.
- Support prefers-reduced-motion et forced-colors.
- Ajustements pour écrans très étroits.
- Liens soulignés au survol et soulignement décalé pour une meilleure lisibilité.

## Critères de vérification

- Navigation clavier complète : NOT_RUN ; un indicateur de focus de repli est néanmoins conservé pour les navigateurs anciens.
- Contraste WCAG AA de tous les couples texte/fond : NOT_RUN ; mesures à automatiser.
- Lecteur d'écran (NVDA/VoiceOver/TalkBack) : NOT_RUN.
- Tests 320 px, 360 px, 768 px et desktop : NOT_RUN.
- Forced-colors Windows : NOT_RUN.
- Parcours catalogue avec API indisponible : comportement de message d'erreur présent dans catalogue.js, test E2E à ajouter.

## Limites

Cette livraison ne certifie pas WCAG 2.2 AA. Elle améliore des règles CSS identifiées, mais les labels, noms accessibles, ordre de focus, structure sémantique et parcours doivent être audités dans les pages réelles. Aucune donnée de catalogue n'est inventée.
