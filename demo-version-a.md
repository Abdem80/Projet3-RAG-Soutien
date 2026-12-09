# Démonstration — version A (script Python)

Durée visée : 3 à 4 minutes (la démo d’équipe dure 10 minutes au total ; la partie 5 est l’échec réel montré pour toute l’équipe, décision du 2026-12-08 : à garder).
Présentée par Sèdrick.

## Avant la démo (10 minutes avant)

1. Fermer les logiciels lourds (navigateur, éditeur, etc.) : la mémoire du poste est limitée.
2. Vérifier qu’Ollama est ouvert (`ollama list` doit afficher `bge-m3`, `llama3.2:3b` et `qwen2.5:7b`).
3. **Fenêtre 1** — démarrer le serveur ChromaDB et le laisser ouvert pendant toute la démo :

   ```powershell
   chroma run --path ./chroma_data --port 8000
   ```

   Les données sont dans `chroma_data/` : la collection `corpus_etudes` est conservée entre deux lancements, donc pas besoin de réindexer.
4. **Fenêtre 2** — environnement Python activé, dans le dossier du projet. Vérifier la collection :

   ```powershell
   python -c "from indexer import client_chroma; print(client_chroma().get_collection('corpus_etudes').count())"
   ```

   Doit afficher **378** (29 documents). Si la collection est vide ou absente : `python indexer.py corpus/texte` (il faut le dossier `corpus/texte`, local seulement).
5. Poser une première question pour **charger les modèles en mémoire** (la première réponse prend plus de temps : 4,3 s mesurées avec `llama3.2:3b`, 15,8 s avec `qwen2.5:7b`). Les modèles se déchargent après environ 5 minutes sans question.
6. Garder ce fichier ouvert pour **copier-coller** les questions (voir la remarque sur les apostrophes plus bas).

## Déroulement

### 1. Le problème et l’idée (30 s)
« Un étudiant a ses notes et ses rapports de labo dispersés. ChatGPT ne les connaît pas et peut inventer. Notre assistant répond **seulement à partir de nos documents**, cite **les sources**, et dit quand l’information **n’existe pas**. Tout tourne sur mon ordinateur, sur la carte graphique : rien ne sort sur Internet. »

### 2. Comment ça marche (45 s) — fenêtre 1 et code
Montrer `repondre.py` (62 lignes) et dire, dans l’ordre :
- la question est transformée en vecteur par `bge-m3` ;
- ChromaDB renvoie les **3 passages** les plus proches par le **sens** (`K = 3`) ;
- le **prompt strict** demande de répondre seulement avec ces passages, sinon d’écrire « Information introuvable dans les documents. » ;
- le modèle (`llama3.2:3b`, température 0) rédige la réponse ; le script affiche les **sources** (document et passage).

Dire : « Le découpage est de 1 000 caractères avec 200 de chevauchement : 29 documents, 378 passages. La version B d’Abdoulaye fait la même chose dans n8n, sans code. »

### 3. Question normale (30 s) — fenêtre 2
Copier-coller :

```powershell
python repondre.py "Quel port utilise le backend du convertisseur d’unités en local ?"
```

Attendu : le port `3001`, source `26-rapport-convertisseur.md`, moins de 1 s.

Variante au besoin : « Dans le laboratoire 6, quel code HTTP est retourné pour un identifiant inconnu ? » → `404`, source `28-rapport-api-artistes.md`.

### 4. Question sans réponse (30 s)
```powershell
python repondre.py "Quel était le budget prévu pour le serveur Azure du projet 1 ?"
```

Attendu : « Information introuvable dans les documents. »
Dire : « C’est le plus important pour un étudiant : une date ou une consigne inventée peut coûter des points. »

### 5. Un échec réel (45 s)
```powershell
python repondre.py "Dans le laboratoire CouchDB, combien de documents ont été importés dans la base musicale ?"
```

Attendu dans le corrigé : 10 documents (`27-rapport-couchdb.md`). Obtenu avec les deux modèles : « Information introuvable dans les documents. » alors que le bon rapport est dans les 3 passages retrouvés.
Dire : « Le prompt strict pousse le modèle à refuser. Ce sont des refus à tort, pas des réponses inventées : c’est la cause principale de nos erreurs. »

### 6. Résultats mesurés (30 s)
3 répétitions, 25 questions, 29 documents, `k = 3`, Ollama 0.40.21 :

| Test | Seuil | `llama3.2:3b` | `qwen2.5:7b` |
|---|---|---|---|
| 1 — 15 questions normales | ≥ 12 | 9 | 10 |
| 2 — 5 questions sans réponse | 5 | 4 | **5** |
| 3 — 5 questions reformulées | ≥ 4 | 3 | 3 |

- Aucun modèle n’atteint le seuil du test 1 ; seul `qwen2.5:7b` réussit le test 2 (`llama3.2:3b` invente une adresse à la question 23).
- Le bon document est dans les 3 passages pour 19 questions sur 20 (seule exception : la question 13).
- Temps moyen de 0,6 à 0,9 s par question avec `llama3.2:3b` ; mémoire de 2,6 Go (`llama3.2:3b`) ou 4,8 Go (`qwen2.5:7b`), plus 689 Mo pour `bge-m3`, sur la carte graphique.
- Détail : `resultats/version-a/bilan-version-a.md`.

## Questions possibles et réponses

- **« Pourquoi Python plutôt que n8n ? »** Contrôle total (nombre de passages, prompt, modèle en paramètre) et la collection ChromaDB persiste. Mais il faut écrire du code et il n’y a pas d’interface : on utilise le terminal. La comparaison chiffrée A / B est dans `comparaison-a-b.md`.
- **« Pourquoi la version B réussit-elle mieux ? »** On ne le sait pas : elle utilise 4 passages au lieu de 3, un prompt différent, un autre découpage et un autre poste. Un essai de la version A avec `k = 4` est prévu pour tester la première hypothèse ; il sera présenté comme un essai complémentaire, pas comme le résultat officiel.
- **« Le modèle peut-il se tromper ? »** Oui : refus à tort (01, 04, 07, 18), choix d’une information voisine dans un bon passage (03, 06, 16), une réponse inventée avec `llama3.2:3b` (23) et la question 13, où le bon document n’est pas retrouvé.
- **« Qu’est-ce que vos essais ne prouvent pas ? »** 25 questions, c’est peu (une question = 5 points de pourcentage) ; la source n’est vérifiée qu’au niveau du document, pas du passage exact ; un seul poste, un seul découpage, un seul prompt ; le prompt n’a pas été ajusté après les essais, pour ne pas fausser la comparaison.
- **« Avez-vous eu des problèmes ? »** Des conflits entre versions de Python installées sur le poste, et un écran bleu (BSOD) lié à un problème de mémoire vive du poste pendant un des tests avec les modèles.
- **« La base peut-elle servir à n8n ? »** Elle est servie sur `localhost:8000`. Depuis Docker il faudrait lancer le serveur avec `--host 0.0.0.0` ; la compatibilité avec le nœud ChromaDB de n8n n’a **pas** été testée.

## Remarque : apostrophes

Les questions du jeu utilisent l’apostrophe typographique (’). Il vaut mieux **copier-coller** les commandes ci-dessus plutôt que les retaper : une autre apostrophe peut changer la recherche.

## Plan B

- Si ChromaDB ou Ollama ne répond pas : relancer la fenêtre 1 (`chroma run ...`) et vérifier `ollama list`.
- Si rien ne fonctionne : montrer les captures de `resultats/version-a/captures/` (`q12-normale.png`, `q15-normale.png`, `q21-absence.png`, `q24-absence.png`, `q07-echec.png`) et les résultats enregistrés de `resultats/version-a/`, en **annonçant que ce sont des résultats enregistrés** (exigé par l’énoncé).
