# Comparaison de la version A (Python) et de la version B (n8n)

**Date : 8 décembre 2026** — rédigée par Abdoulaye (section prévue dans la proposition).

On compare les deux façons d’intégrer le même assistant : un script Python (version A, Sèdrick) et un workflow n8n (version B, Abdoulaye). La comparaison porte sur le modèle commun aux deux versions, `llama3.2:3b`, avec les 25 mêmes questions et les 29 mêmes documents.

Sources : [bilan de la version A](resultats/version-a/bilan-version-a.md), [réponses de la version A](resultats/version-a/comparaison-reponses.md) et CSV `resultats/version-a/llama-{1,2,3}.csv` ; [répétitions de la version B](resultats/version-b/repetitions-2026-12-08.md) et JSON `resultats/version-b/repetition-{1,2,3}-2026-12-08.json`.

## Conditions des essais

| Élément | Version A | Version B | Identique ? |
|---|---|---|---|
| Orchestration | Script Python (`repondre.py`) | Workflow n8n 3.4.2 (Docker) | Non : c’est ce qu’on compare |
| Magasin vectoriel | ChromaDB 1.5.9 (serveur, persistant) | Simple Vector Store de n8n (en mémoire) | Non |
| Découpage | 1000 / 200, coupe fixe (fonction de BM25) : **378 passages** | 1000 / 200, découpage récursif de n8n : **388 passages** | Presque |
| Embeddings | `bge-m3` | `bge-m3` | Oui |
| Passages donnés au modèle | **3** | **4** | Non |
| Modèle, température | `llama3.2:3b`, 0 | `llama3.2:3b`, 0 | Oui |
| Prompt | Répondre avec les passages, sinon « Information introuvable dans les documents. », « N’invente rien » | Même consigne, plus : **une ou deux phrases** et **terminer par « Source : »** | Non |
| Ollama | 0.40.21 | 0.40.21 | Oui |
| Matériel | Poste de Sèdrick, **carte graphique** (100 % GPU) | Poste d’Abdoulaye, **processeur seulement** | Non |
| Répétitions | 3 | 3 | Oui |

**Attention à la correction de la source.** Dans la version A, le modèle ne cite pas de source : la source est jugée correcte si le bon document fait partie des 3 passages retrouvés. Dans la version B, le modèle doit **écrire** la source ; une réponse juste sans source est comptée fausse (question 09, répétitions 2 et 3). Le critère de la version B est donc plus exigeant.

## Taux de réussite (`llama3.2:3b`, calcul strict)

| Test | Seuil | Version A (rép. 1 / 2 / 3) | Version B (rép. 1 / 2 / 3) |
|---|---|---|---|
| 1 — 15 questions normales | ≥ 12 | 9 / 9 / 9 | 12 / 11 / 11 |
| 2 — 5 questions sans réponse | 5 | 4 / 4 / 4 | 5 / 5 / 5 |
| 3 — 5 questions reformulées | ≥ 4 | 3 / 3 / 3 | 4 / 4 / 4 |
| Questions avec réponse (20) | 16 | 12 / 12 / 12 | 16 / 15 / 15 |

Avec `qwen2.5:7b`, la version A obtient 10/15, 5/5 et 3/5 : elle reste sous la version B avec le petit modèle aux tests 1 et 3. La version B n’a pas été essayée avec `qwen2.5:7b`.

## Question par question

| Nº | Type | Version A | Version B | Remarque |
|---|---|---|---|---|
| 01 | Normal | ✘ « introuvable » | ✔ | A refuse alors que les 3 passages viennent du bon rapport |
| 03 | Normal | ✘ `notes-api_notes-data` | ✘ `notes-api_notes-data` | Même erreur : nom réel du volume créé par Docker Compose |
| 04 | Normal | ✘ « introuvable » | ✔ | A refuse, bon rapport dans les passages |
| 06 | Normal | ✘ ajoute `lab5_cgne_essais` | ✘ ajoute `lab5_cgne_essais` | Même erreur |
| 07 | Normal | ✘ « introuvable » | ✔ | A refuse, bon rapport dans les passages |
| 09 | Normal | ✔ | ✔ / ✘ / ✘ | B oublie la source aux rép. 2 et 3 (réponse juste) |
| 13 | Normal | ✘ réponse inventée | ✘ réponse inventée | **Bon rapport absent des passages dans les deux versions** |
| 16 | Reformulation | ✘ | ✘ `notes-api_notes-data` | Même difficulté que la question 03 |
| 18 | Reformulation | ✘ « introuvable » | ✔ | A refuse, bon rapport dans les passages |
| 23 | Absence | ✘ invente (adresse GitHub) | ✔ « introuvable » | Seule invention de A sur une question sans réponse |

Toutes les autres questions (02, 05, 08, 10, 11, 12, 14, 15, 17, 19, 20, 21, 22, 24, 25) sont réussies par les deux versions.

## Ce que montre la comparaison

- **La recherche est équivalente.** Le bon document est retrouvé pour 19 questions sur 20 dans les deux versions, avec les mêmes embeddings. La seule exception est la même : la question 13, dont le rapport (`28-rapport-api-artistes.md`) est dépassé par des notes de cours sur les serveurs. La cause est donc la recherche par le sens avec `bge-m3`, **pas l’outil** (ChromaDB ou n8n). BM25, lui, retrouve ce document ([comparaison BM25 et n8n](comparaison-bm25-n8n.md)).
- **La différence vient de la génération.** Les erreurs propres à la version A sont des **refus à tort** (01, 04, 07, 18) : le bon rapport est dans les passages, mais le modèle répond « introuvable ». La version B répond juste à ces quatre questions.
- **Les deux versions font les mêmes erreurs de lecture** (03, 06, 16) : le petit modèle choisit une information voisine dans un bon passage.
- **Refus de répondre :** la version B ne s’est jamais trompée sur les 5 questions sans réponse (15 sur 15) ; la version A a inventé une fois sur 5 à chaque répétition (question 23).
- **Stabilité :** les deux versions donnent presque les mêmes résultats d’une répétition à l’autre (une réponse change dans A, la question 16 ; une dans B, la question 09).

## Pourquoi la version B réussit mieux : hypothèses à vérifier

On ne peut **pas** conclure que n8n est meilleur que Python : plusieurs réglages diffèrent en même temps.

1. **Un passage de plus (4 au lieu de 3).** Le modèle a plus de texte du bon rapport pour répondre. C’est l’hypothèse la plus probable pour les refus à tort.
2. **Un prompt plus directif.** Demander une réponse courte terminée par « Source : » pousse peut-être le modèle à chercher la réponse au lieu de refuser.
3. **Un découpage différent.** Le découpage récursif de n8n coupe plutôt entre les paragraphes ; la coupe fixe de la version A peut séparer une réponse en deux passages.

Pour trancher, il faudrait relancer la version A avec k = 4 (option `--k` de `repondre.py`), puis avec le prompt de la version B (à modifier dans `repondre.py`), sans réindexer. Ce réglage a été choisi **après** avoir vu les résultats ; il devrait donc être présenté comme un essai complémentaire, pas comme le résultat officiel.

## Temps de réponse et ressources

| | Version A | Version B |
|---|---|---|
| Temps moyen par question | 0,59 à 0,85 s | 7,7 s (rép. 1) ; 3,6 à 5,0 s (rép. 2 et 3) |
| Temps maximal | 4,3 s (chargement du modèle) | 12,0 s |
| Seuil du test 3 (30 s) | Respecté | Respecté |
| Mémoire (`ollama ps`) | 2,6 Go (`llama3.2:3b`) + 689 Mo (`bge-m3`), sur la carte graphique | 2,6 Go (`llama3.2:3b`) + 1,2 Go (`bge-m3`) = 3,8 Go, sur le processeur (mesuré le 2026-12-08) |

Les temps **ne sont pas comparables** : la version A tourne sur une carte graphique, la version B sur le processeur. L’écart (environ 10 fois) mesure surtout la différence de matériel, pas celle entre Python et n8n. Pour comparer, il faudrait lancer les deux versions sur le même poste.

La mémoire du modèle de génération est la même dans les deux versions (2,6 Go pour `llama3.2:3b`) : elle dépend du modèle, pas de l’outil. Seul `bge-m3` diffère (689 Mo sur la carte graphique, 1,2 Go sur le processeur). Avec 3,8 Go pour les deux modèles, la version B tient sur un ordinateur d’étudiant de 16 Go, sans carte graphique.

## Mise en place et utilisation

Constats tirés du [journal](journal.md) et des deux installations.

| Critère | Version A (Python) | Version B (n8n) |
|---|---|---|
| Installation | Python, environnement virtuel, `chromadb` et `ollama` ; serveur ChromaDB à laisser ouvert | Docker Desktop et un conteneur n8n ; importer trois workflows ; ChromaDB pas nécessaire (magasin intégré) |
| Code à écrire | Trois scripts courts (environ 180 lignes) | Aucun script pour l’assistant ; un petit bloc de code pour mettre en forme la réponse |
| Interface pour l’étudiant | Terminal | **Formulaire web** prêt à l’emploi, plus un webhook pour les tests |
| Ajouter des documents | Copier les fichiers puis relancer `indexer.py` | Copier les fichiers puis appeler le webhook d’indexation (ou `preparer-demo.ps1`) |
| Après un redémarrage | Collection **conservée** (ChromaDB persistant) | Magasin **vidé** : il faut réindexer (122 s pour les 29 documents) |
| Contrôle des réglages | Total (k, prompt, modèle en paramètre) | Par l’interface ; certains réglages sont dans les nœuds |
| Difficultés rencontrées | Conflits entre plusieurs versions de Python installées sur le poste ; un écran bleu (BSOD) pendant un des tests avec les modèles, lié à un problème de mémoire vive du poste ; le serveur ChromaDB doit rester ouvert dans une fenêtre à part | Formulaire et webhook impossibles dans le même workflow (n8n 3.4.2) ; navigateur intégré bloquant le formulaire ; accès à Ollama depuis le conteneur (`host.docker.internal`) ; ordinateur bloqué en installant tout en même temps |
| Partage de la base | Une collection ChromaDB peut servir à d’autres outils | Magasin propre à n8n ; brancher le nœud ChromaDB de n8n sur la collection de la version A **n’a pas été testé** |

## Conclusion provisoire

- **Sur ces 25 questions, la version B obtient de meilleurs résultats** (15 à 16/20 contre 12/20, et 5/5 contre 4/5 sur l’information absente). Mais la différence s’explique probablement par les réglages (nombre de passages, prompt) plutôt que par l’outil.
- **La recherche, qui est le cœur de la RAG, donne les mêmes résultats** dans les deux versions, et leur limite commune est la question 13.
- **Choix de l’outil :** la version B convient mieux à un étudiant qui veut un formulaire sans programmer ; la version A convient mieux pour garder la base entre deux sessions, régler finement l’assistant et la partager avec d’autres outils.

## Limites

- 25 questions seulement : une question vaut 5 points de pourcentage sur les 20 questions avec réponse.
- Quatre conditions diffèrent en plus de l’outil : nombre de passages, prompt, découpage, matériel.
- Les critères de source ne sont pas les mêmes (document retrouvé dans A, source écrite par le modèle dans B).
- La mémoire de la version B a été mesurée une seule fois (répétition de la démo du 2026-12-08) et non pendant les trois répétitions ; le temps d’indexation de la version A n’est pas connu.
- Les deux postes ont la même copie des 29 documents : les empreintes SHA-256 du poste de la version A correspondent à [`resultats/empreintes-corpus.sha256`](resultats/empreintes-corpus.sha256) (vérifié le 2026-12-08).
