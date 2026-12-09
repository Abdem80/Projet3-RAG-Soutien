# Version A — bilan des tests 1 à 3 et comparaison des modèles

**Conditions.** Script Python (`indexer.py`, `repondre.py`, `tester_version_a.py`) ; ChromaDB 1.5.9 en serveur, collection `corpus_etudes` (29 documents, 378 passages de 1 000 caractères, chevauchement de 200) ; embeddings `bge-m3` ; 3 passages consultés (k = 3) ; température 0 ; Ollama 0.40.21 ; Windows 11, Ollama sur la carte graphique (100 % GPU). Trois répétitions par modèle, les 25 questions figées, aucune modification des questions.

**Correction.** Un premier jugement de chaque réponse (`oui`, `partielle`, `non`) a été proposé par Claude Code, puis vérifié un par un par Sèdrick, qui a changé certains « oui » en « partielle ». Une réponse est comptée juste seulement si elle est `oui` (calcul « strict ») ; le calcul « souple » compte aussi les `partielle`. Les réponses détaillées sont dans [`comparaison-reponses.md`](comparaison-reponses.md) et les CSV.

## Résultats

| Test | Seuil | `llama3.2:3b` (×3) | `qwen2.5:7b` (×3) |
|---|---|---|---|
| 1 — 15 questions normales | ≥ 12/15 | 9/15 strict, 11/15 souple | 10/15 strict, 11/15 souple |
| 2 — 5 questions sans réponse | 5/5 | 4/5 | **5/5** |
| 3 — 5 questions reformulées | ≥ 4/5 | 3/5 strict, 3 à 4/5 souple | 3/5 strict, 4/5 souple |
| Seuil de temps du test 3 (30 s par question) | 30 s | respecté (max 0,83 s) | respecté (max 1,10 s) |

- **Écart entre les répétitions :** nul avec les deux modèles en calcul strict. Une seule réponse change : `llama3.2:3b`, question 16 (« non » à la répétition 1, « partielle » aux répétitions 2 et 3).
- **Source :** le bon document est dans les 3 passages consultés pour 19 questions sur 20 (normales et reformulées), avec les deux modèles. Seule la question 13 échoue : le rapport du laboratoire 6 n’est pas retrouvé.

## Temps et mémoire

| | `llama3.2:3b` | `qwen2.5:7b` |
|---|---|---|
| Temps moyen par question (3 répétitions) | 0,59 à 0,85 s | 0,73 à 1,40 s |
| Temps maximal | 4,32 s (1ʳᵉ question, chargement du modèle) | 15,78 s (1ʳᵉ question, chargement du modèle) |
| Mémoire (`ollama ps`) | 2,6 Go, 100 % GPU | 4,8 Go, 100 % GPU |
| Embeddings (`bge-m3`) | 689 Mo, 100 % GPU | 689 Mo, 100 % GPU |

Seul le temps de la première question comprend le chargement du modèle ; les autres sont sous 2 s.

## Ce que les essais montrent

- **Aucun des deux modèles n’atteint le seuil du test 1** (≥ 12/15). `qwen2.5:7b` fait un peu mieux (10 contre 9 en strict), mais l’écart est d’une question.
- **Le test 2 sépare les modèles** : `qwen2.5:7b` refuse correctement les 5 questions sans réponse ; `llama3.2:3b` invente une réponse à la question 23 (« nom de domaine » = adresse du dépôt GitHub).
- **Les erreurs viennent surtout de refus à tort**, pas de la recherche : à plusieurs questions (04, 07, 18 avec les deux modèles ; 09 avec `qwen2.5:7b`), le bon rapport est dans les passages mais le modèle répond « introuvable ». Le prompt strict pousse à refuser. Les deux modèles se trompent sur des questions différentes (01 et 09).
- **Le nom du volume :** les deux modèles répondent `notes-api_notes-data` (nom réel créé par Docker Compose, présent dans le rapport) au lieu de `notes-data` (attendu). Compté « partielle ».
- **Le test 3 n’est pas réussi en calcul strict** (3/5 avec les deux modèles) ; il l’est en calcul souple avec `qwen2.5:7b` (4/5).

## Paramètres et pistes

- **Aucun paramètre n’a été changé après les essais** (k = 3, température 0, prompt strict, 1 000 / 200). Le jeu de questions étant figé, ajuster le prompt ou k après avoir vu les résultats reviendrait à régler le système sur les questions du test.
- **Pistes non essayées :** passer à k = 5 passages, ou assouplir le prompt (les refus à tort sont la principale cause d’échec). Tout changement devrait s’appliquer aux 25 questions, être noté, et être suivi de nouvelles répétitions.

## Limites

- 25 questions seulement, un seul poste d’essai, un seul découpage et un seul prompt : les écarts d’une ou deux questions ne permettent pas de conclure qu’un modèle est meilleur.
- Le poste utilise la carte graphique ; les temps ne sont pas comparables à ceux de la version B (processeur seulement).
- La présence de la bonne source est vérifiée au niveau du **document**, pas du passage exact.
- La température 0 ne rend pas les réponses toujours identiques (question 16 de `llama3.2:3b`).
- La correction est un jugement vérifié par Sèdrick ; un autre choix pour les réponses « partielle » modifie les taux (voir calcul souple).
- Le prompt n’a pas été ajusté après les essais, pour ne pas fausser la comparaison.
