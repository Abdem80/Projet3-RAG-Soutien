# Version B (n8n) — trois répétitions du 2026-12-04

Mêmes conditions que l’[essai préliminaire](essai-preliminaire-2026-12-04.md) : n8n 3.4.2, Simple Vector Store, 4 rapports (26 à 29) indexés en 19 passages, `bge-m3`, `llama3.2:3b` à température 0, 4 passages donnés au modèle. Le corpus a été réindexé juste avant la première répétition. Les trois répétitions ont été lancées à la suite avec `n8n/tester-webhook.ps1`.

Résultats bruts : `repetition-1-2026-12-04.json`, `repetition-2-2026-12-04.json`, `repetition-3-2026-12-04.json`. Correction faite à la main par rapport au corrigé de `questions-notes-techniques.md`.

## Taux de réussite

| Test | Seuil | Rép. 1 | Rép. 2 | Rép. 3 | Moyenne | Écart |
|---|---|---|---|---|---|---|
| 1 — Cas normal (15) | 12 / 15 | 12 | 12 | 12 | **12 / 15 (80 %)** | 0 |
| 2 — Information absente (5) | 5 / 5 | 5 | 5 | 5 | **5 / 5 (100 %)** | 0 |
| 3 — Reformulations (5) | 4 / 5 | 3 | 3 | 3 | **3 / 5 (60 %)** | 0 |
| Global, questions avec réponse (20) | 16 / 20 | 15 | 15 | 15 | **15 / 20 (75 %)** | 0 |

Les mêmes questions échouent à chaque répétition : 03, 04, 06 (test 1), 16 et 20 (test 3). Le résultat est aussi identique à l’essai préliminaire.

## Stabilité des réponses

- 22 questions sur 25 ont reçu **exactement le même texte** aux trois répétitions (température 0).
- 3 questions ont varié, sans changer la correction :
  - **06** : la répétition 1 donne seulement les numéros de révision ; les répétitions 2 et 3 citent `essai-artiste-1` et `essai-artiste-2`, mais affirment à tort que leur `_id` est `lab5_cgne_essais` (nom de la base). Incorrecte dans les trois cas.
  - **15** et **19** : différence de ponctuation ou une fin de phrase en moins ; correctes dans les trois cas.

## Temps de réponse (mesuré par le script, de l’envoi à la réception)

| | Rép. 1 | Rép. 2 | Rép. 3 | Ensemble |
|---|---|---|---|---|
| Moyenne | 7,9 s | 6,6 s | 5,7 s | **6,7 s** (médiane 7,1 s) |
| Minimum | 4,7 s | 0,8 s | 0,7 s | 0,7 s |
| Maximum | 13,8 s | 12,5 s | 12,6 s | 13,8 s |

Les temps très courts (moins de 2 s) apparaissent aux répétitions 2 et 3 sur des questions déjà posées : Ollama réutilise probablement une partie du calcul déjà fait pour un prompt identique. Le temps de la **première répétition (7,9 s en moyenne)** est le plus représentatif d’une vraie question.

## Conclusion provisoire

- La version B atteint les seuils du test 1 (tout juste) et du test 2, mais pas celui du test 3 ni l’objectif global de 16 / 20.
- Les résultats sont stables : l’écart entre répétitions est nul. Les erreurs ne sont donc pas dues au hasard, mais à la capacité de `llama3.2:3b` à extraire la bonne information d’un passage pourtant bien retrouvé (document attendu au rang 1 pour 19 questions sur 20).
- À vérifier : le même essai avec `qwen2.5:7b` (comparaison de Sèdrick) et avec les 29 documents indexés.
