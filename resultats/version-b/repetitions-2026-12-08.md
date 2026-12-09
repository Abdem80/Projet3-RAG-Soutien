# Version B (n8n) — trois répétitions sur les 29 documents (2026-12-08)

## Conditions

| Élément | Valeur |
|---|---|
| Workflow | `n8n/workflow-assistant-webhook.json` (n8n 3.4.2), même prompt et mêmes réglages que le 2026-12-04 |
| Magasin vectoriel | Simple Vector Store de n8n (en mémoire) |
| Corpus indexé | **29 documents** (notes de cours 01 à 25 et rapports 26 à 29), **388 passages** (nombre affiché par le workflow ; corrigé le 2026-12-08, voir plus bas) |
| Découpage | 1000 caractères, **chevauchement de 200** (comme BM25 ; 150 le 2026-12-04) |
| Embeddings | `bge-m3` |
| Génération | `llama3.2:3b`, température 0, 4 passages donnés au modèle |
| Ollama | **0.40.21** (0.40.19 le 2026-12-04, mise à jour automatique) |
| Envoi des questions | `n8n/tester-webhook.ps1`, lancé par Abdoulaye, trois fois de suite après une seule indexation |

Résultats bruts : `repetition-1-2026-12-08.json`, `repetition-2-2026-12-08.json`, `repetition-3-2026-12-08.json`. Correction faite à la main par rapport au corrigé de `questions-notes-techniques.md`, avec les critères de la proposition : pour les tests 1 et 3, une réponse compte seulement si elle est correcte **et** cite la bonne source ; pour le test 1, le bon document doit aussi être dans les 3 premiers passages.

## Taux de réussite

| Test | Seuil | Rép. 1 | Rép. 2 | Rép. 3 | Résultat | 2026-12-04 (4 documents) |
|---|---|---|---|---|---|---|
| 1 — Cas normal (15) | 12 / 15 | 12 | 11 | 11 | **11 à 12 / 15** : seuil atteint à la rép. 1 seulement | 12 / 15 (×3) |
| 2 — Information absente (5) | 5 / 5 | 5 | 5 | 5 | **5 / 5** : atteint | 5 / 5 (×3) |
| 3 — Reformulations (5) | 4 / 5 | 4 | 4 | 4 | **4 / 5** : atteint | 3 / 5 (×3) |
| Global, questions avec réponse (20) | 16 / 20 | 16 | 15 | 15 | **15 à 16 / 20** | 15 / 20 (×3) |

## Détail des questions qui changent ou qui échouent

| Nº | Type | Réponse obtenue | Correction | Rang du document attendu | Par rapport au 2026-12-04 |
|---|---|---|---|---|---|
| 03 | Normal | `notes-api_notes-data` | ✘ (attendu : `notes-data`) | 1 | Même erreur |
| 04 | Normal | `/data/notes.json` | ✔ | 1 | **Corrigée** (avant : le volume) |
| 06 | Normal | `lab5_cgne_essais`, `essai-artiste-1` et `essai-artiste-2` | ✘ (ajoute le nom de la base comme troisième identifiant) | 1 | Toujours incorrecte |
| 09 | Normal | `importer-json.ps1` | ✔ à la rép. 1 ; ✘ aux rép. 2 et 3 : réponse juste, mais **aucune source citée** | 1 | **Nouvelle erreur** (oubli de la source) |
| 13 | Normal | « `./server` » avec la source « [3] » | ✘ : **réponse inventée**, source non valide | **Absent des 4 passages** (19, 16, 18, 16) | **Nouvelle erreur** (avant : rang 4, réponse juste) |
| 16 | Reformulation | `notes-api_notes-data` | ✘ (attendu : `notes-data`) | 1 | Toujours incorrecte, mais nomme maintenant un volume |
| 19 | Reformulation | Les ajouts disparaissent ; rép. 1 : le fichier JSON est relu ; rép. 2 et 3 : ils étaient seulement en mémoire | ✔ (l’élément principal, la disparition, est juste) | 1 | Correcte |
| 20 | Reformulation | L’animation est désactivée automatiquement | ✔ | 1 | **Corrigée** (avant : « aucune information ») |

Toutes les autres questions avec réponse (01, 02, 05, 07, 08, 10, 11, 12, 14, 15, 17, 18) sont correctes et citées aux trois répétitions. Les cinq questions sans réponse (21 à 25) donnent « Information introuvable dans les documents. » sans source aux trois répétitions.

## Recherche des passages

- Le document attendu est au **rang 1 pour 19 questions sur 20**. Seule exception : la question 13, dont le document attendu (`28-rapport-api-artistes`) n’est plus dans les 4 passages. Des notes de cours (19, 16, 18) sur les serveurs et Node.js lui ressemblent davantage pour cette question.
- Les passages retrouvés sont **identiques aux trois répétitions** pour les 25 questions : la recherche est stable.
- Comparaison avec BM25 (même découpage 1000 / 200, 378 passages) : document attendu dans les 3 premiers pour **14 / 15** questions normales (BM25 : 15 / 15) et **5 / 5** reformulations (BM25 : 4 / 5). À confirmer quand le tableau commun sera fait : les deux outils ne coupent pas le texte exactement au même endroit (388 et 378 passages).

## Stabilité et temps de réponse

- 20 questions sur 25 ont reçu exactement le même texte aux trois répétitions. Les variations (03, 04, 09, 13, 19) touchent la formulation ; elles changent la correction seulement pour la question 09 (source oubliée aux rép. 2 et 3).
- Temps mesuré par le script, de l’envoi à la réception :

| | Rép. 1 | Rép. 2 | Rép. 3 | Ensemble |
|---|---|---|---|---|
| Moyenne | **7,7 s** | 5,0 s | 3,6 s | 5,4 s (médiane 6,1 s) |
| Minimum | 2,6 s | 0,8 s | 0,8 s | 0,8 s |
| Maximum | 12,0 s | 9,5 s | 7,8 s | 12,0 s |

Comme le 2026-12-04, les répétitions 2 et 3 sont plus rapides sur des questions déjà posées (Ollama réutilise une partie du calcul). La première répétition (7,7 s) est la plus représentative ; elle est proche de celle du 2026-12-04 (7,9 s) malgré 20 fois plus de passages.

## Ce que ces essais permettent de conclure

- Avec le corpus complet, la version B atteint les seuils des **tests 2 et 3** à chaque répétition, et celui du **test 1** à une répétition sur trois. L’objectif global de 16 / 20 est atteint une fois sur trois.
- Le refus de répondre quand l’information est absente reste fiable : **15 réponses sur 15** sans invention.
- La recherche par le sens résiste bien à l’ajout de 25 documents : le bon document reste en rang 1 pour 19 questions sur 20, et le temps de réponse ne change presque pas.

## Ce qu’ils ne permettent pas d’affirmer

- **La cause des changements** depuis le 2026-12-04 : trois conditions ont changé en même temps (29 documents au lieu de 4, chevauchement de 200 au lieu de 150, Ollama 0.40.21 au lieu de 0.40.19). On ne peut pas dire laquelle a corrigé les questions 04 et 20 ou causé l’échec de la question 13.
- **Un taux précis** : les écarts entre 15 et 16 / 20 tiennent à une seule question (09). Avec 20 questions, une question vaut 5 points de pourcentage.
- **La mémoire utilisée pendant les essais** : elle n’a pas été mesurée pendant les trois répétitions, mais le soir même, pendant la répétition de la démo, dans les mêmes conditions (voir ci-dessous).
- La question 13 montre un risque réel : quand le bon document n’est pas retrouvé, le modèle peut **inventer une réponse** au lieu de dire que l’information est introuvable. Le test 2 ne couvre pas ce cas, car ses questions n’ont de réponse dans aucun document.

## Ajout du 2026-12-08 : mesures pendant la répétition de la démo

Mêmes conditions (29 documents, découpage 1000 / 200, `llama3.2:3b`, Ollama 0.40.21, poste d’Abdoulaye), après un arrêt complet puis `n8n/preparer-demo.ps1`.

| Mesure | Valeur |
|---|---|
| Temps d’indexation des 29 documents (webhook `indexer-corpus`) | **122 s** |
| Mémoire, `llama3.2:3b` (`ollama ps`) | **2,6 Go**, 100 % CPU |
| Mémoire, `bge-m3` (`ollama ps`) | **1,2 Go**, 100 % CPU |
| Total pour les deux modèles | **3,8 Go** |
| Première réponse après chargement des modèles | 11,4 à 13,6 s |

- La mémoire est mesurée **une seule fois**, juste après une question ; elle ne compte pas la mémoire de n8n et de Docker.
- **Correction du nombre de passages :** l’historique des exécutions de n8n indique **388 passages** pour l’indexation du 2026-12-08 (avant les trois répétitions), comme pour celle de la répétition de la démo, le soir du même jour. Le nombre 380 noté d’abord était une erreur de lecture ; les résultats ci-dessus ne changent pas. En appliquant directement le découpage de n8n aux 29 fichiers, on obtient 386 morceaux : l’écart de 2 avec le résumé du workflow n’est pas expliqué.
