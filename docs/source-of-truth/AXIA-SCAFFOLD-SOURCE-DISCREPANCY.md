# Écart de source — génération de l'arborescence AXIA

Date de vérification : 26 décembre 2026  
Source : `AXIA_MEGA_DOSSIER_NOTION.txt`, section 6, script `Script_arborescence_`.

## Résultat vérifié

Le commentaire d'en-tête du script annonce environ **2 570 dossiers** et **15 689 fichiers**. L'exécution du corps réellement présent dans le fichier, dans un répertoire propre, produit :

- 843 dossiers ;
- 325 fichiers explicitement créés par les commandes du script ;
- 660 fichiers `.gitkeep` ajoutés pour rendre les dossiers autrement vides visibles dans Git ;
- 985 fichiers au total après ajout des `.gitkeep`.

Le script disponible ne contient donc pas les définitions nécessaires pour générer les 2 570 dossiers et 15 689 fichiers annoncés. Le reste n'est pas inventé dans ce dépôt.

## Garde-fous appliqués

- Génération additive et relançable.
- Un fichier existant n'est jamais remplacé.
- Les fichiers Python générés portent un TODO et ne sont pas présentés comme du code opérationnel.
- Les dossiers vides sont matérialisés par `.gitkeep`.
- Les fichiers existants et prototypes historiques sont conservés.

## Élément source manquant

Le dossier indique qu'une pièce jointe séparée, `AXIA_ARBORESCENCE.txt`, existe dans la page Notion « prototype AXIA ». Ce fichier détaillé n'est pas inclus dans le TXT fourni ici. Il sera nécessaire pour compléter les chemins non décrits par le script actuellement disponible.

## Statut

Le générateur et son workflow sont proposés dans la PR #61. Le workflow est configuré pour s'exécuter sur `main` après fusion approuvée de la PR. Aucune fusion ni exécution sur `main` n'a été faite par cette opération.
