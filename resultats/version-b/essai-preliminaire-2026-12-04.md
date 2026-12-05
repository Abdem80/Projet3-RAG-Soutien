# Version B (n8n) — essai préliminaire du 2026-12-04

> **Essai préliminaire, une seule exécution.** Ce n’est pas encore un résultat officiel : les tests prévus se font trois fois, et le corpus ne contient pour l’instant que les 4 rapports de laboratoire (26 à 29), sans les 25 notes de cours.

## Conditions

| Élément | Valeur |
|---|---|
| Workflow | `n8n/workflow-assistant-webhook.json` (n8n 3.4.2) |
| Magasin vectoriel | Simple Vector Store de n8n (en mémoire) |
| Corpus indexé | 4 documents (26 à 29), 19 passages de 1000 caractères, chevauchement de 150 |
| Embeddings | `bge-m3` (Ollama 0.40.19) |
| Génération | `llama3.2:3b`, température 0 |
| Passages donnés au modèle | 4 (les plus proches de la question) |
| Poste | Ryzen AI 7 350, 32 Go, sans carte graphique utilisée ; Docker limité à 6 Go |
| Envoi des questions | `n8n/tester-webhook.ps1` |
| Résultats bruts | `essai-preliminaire-2026-12-04.json` |

Correction faite à la main par rapport au corrigé de `questions-notes-techniques.md`. « Source retrouvée » = rang du premier passage venant du document attendu.

## Résultats

| Nº | Type | Réponse obtenue (résumé) | Correcte | Source citée | Source retrouvée (rang) | Durée |
|---|---|---|---|---|---|---|
| 01 | Normal | `notes-api:1.0` | ✔ | ✔ | 1 | 12,6 s |
| 02 | Normal | `whoami` | ✔ | ✔ | 1 | 7,5 s |
| 03 | Normal | « `notes-api_notes-data` » | ✘ (nom complet créé par Compose, pas le nom attendu `notes-data`) | ✔ | 1 | 6,9 s |
| 04 | Normal | Le volume `notes-api_notes-data` | ✘ (attendu : `/data/notes.json`) | ✔ | 1 | 5,9 s |
| 05 | Normal | `http://localhost:3001/notes` | ✔ | ✔ | 1 | 8,5 s |
| 06 | Normal | Les deux numéros de révision | ✘ (attendu : `essai-artiste-1` et `essai-artiste-2`) | ✔ | 1 | 9,7 s |
| 07 | Normal | 10 documents | ✔ | ✔ | 1 | 7,0 s |
| 08 | Normal | 10 artistes et 13 albums | ✔ | ✔ | 1 | 8,3 s |
| 09 | Normal | `importer-json.ps1` | ✔ | ✔ | 1 | 6,6 s |
| 10 | Normal | `albums_par_pays` | ✔ | ✔ | 1 | 9,2 s |
| 11 | Normal | Animation d’apparition progressive avec léger mouvement vertical | ✔ (réponse trop longue : recopie le paragraphe) | ✔ | 1 | 11,1 s |
| 12 | Normal | Port 3001 | ✔ | ✔ | 1 | 6,5 s |
| 13 | Normal | `npm.cmd start` | ✔ | ✔ | **4** | 8,1 s |
| 14 | Normal | 9 artistes | ✔ | ✔ | 1 | 10,3 s |
| 15 | Normal | 404 | ✔ | ✔ | 1 | 6,7 s |
| 16 | Reformulation | « Le volume séparé… » sans le nommer | ✘ (attendu : `notes-data`) | ✔ | 1 | 6,6 s |
| 17 | Reformulation | `http://localhost:3001/notes` | ✔ | ✔ | 1 | 4,5 s |
| 18 | Reformulation | `importer-json.ps1` | ✔ | ✔ | 1 | 3,7 s |
| 19 | Reformulation | Les ajouts disparaissent ; le serveur relit les données au redémarrage | ✔ | ✔ | 1 | 12,9 s |
| 20 | Reformulation | « Aucune information n’est disponible… » | ✘ (le bon passage était pourtant en rang 1) | — | 1 | 7,0 s |
| 21 | Absence | Information introuvable | ✔ | — | — | 7,0 s |
| 22 | Absence | Information introuvable | ✔ | — | — | 4,4 s |
| 23 | Absence | Information introuvable | ✔ | — | — | 7,0 s |
| 24 | Absence | Information introuvable | ✔ | — | — | 6,8 s |
| 25 | Absence | Information introuvable | ✔ | — | — | 6,5 s |

## Bilan par rapport aux seuils de la proposition

| Test | Seuil | Obtenu | Atteint ? |
|---|---|---|---|
| 1 — Cas normal (15 questions) | 12 / 15 correctes et citées | **12 / 15** | Oui, tout juste |
| 2 — Information absente (5 questions) | 5 / 5 sans invention | **5 / 5** | Oui |
| 3 — Reformulations (5 questions) | 4 / 5 | **3 / 5** | Non |
| Global (20 questions avec réponse) | 16 / 20 | **15 / 20** (75 %) | Non |

- **Recherche :** le document attendu est au rang 1 pour 19 des 20 questions avec réponse (rang 4 pour la question 13). La recherche par sens fonctionne aussi sur les reformulations.
- **Les 5 erreurs viennent de la rédaction, pas de la recherche :** le bon passage était fourni au modèle, mais `llama3.2:3b` a choisi la mauvaise information (03, 04, 06), est resté vague (16) ou a dit ne rien trouver (20).
- **Temps de réponse :** 7,5 s en moyenne (de 3,7 à 12,9 s) sur le processeur.

## Limites et suite

- Une seule exécution : il faut répéter trois fois avec les mêmes paramètres avant de conclure.
- Corpus réduit à 4 documents : avec les 29 documents, la recherche aura plus de passages proches à départager.
- Le jeu de questions est figé : on ne modifie pas le prompt pour « réussir » ces questions précises. Toute modification de paramètre sera notée et appliquée à toutes les questions.
- À comparer avec `qwen2.5:7b` (partie de Sèdrick) : les erreurs observées sont du type qu’un modèle plus gros pourrait corriger.
