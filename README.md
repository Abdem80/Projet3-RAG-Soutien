# Projet 3 — Évaluation d’une RAG locale comme assistant d’études en Techniques de l’informatique

Équipe : Sèdrick Zahn, Abdoulaye Dembele, Catherine Guilene Ngo Ebga

Assistant d’études local (Ollama + ChromaDB) qui répond aux questions d’un étudiant à partir de ses propres documents (notes, énoncés, procédures et README de projets) en citant ses sources, construit de deux façons (script Python et workflow n8n) et comparé à une recherche BM25 sans IA.

> Les documents du corpus restent en local (dossier `corpus/`, exclu par le `.gitignore`). Le dépôt contient seulement leur liste, le jeu de questions et les résultats.

**Version finale :** le travail à corriger est identifié par le tag Git `projet3-final`. Le rapport est dans [`rapport.md`](rapport.md).

## Contenu du dépôt

| Fichier | Rôle |
|---|---|
| `rapport.md` | Rapport final : veille, choix technique, environnement, tests, comparaisons, recommandation, contributions |
| `remise.md` | Fichier de remise déposé dans Léa (équipe et lien du dépôt) |
| `proposition.md` | Proposition de l’équipe |
| `proposition-modele.md` | Modèle fourni par l’enseignant |
| `projet3.pdf` | Énoncé du projet |
| `journal.md` | Journal d’équipe (tâches, veille, usage d’agents IA) |
| `planning.md` | Planning de réalisation après la révision du sujet |
| `corpus.md` | Liste et provenance des documents du corpus |
| `questions-notes-techniques.md` | Questions, réponses et sources pour les tests |
| `convertir_documents.py` | Script de conversion des documents en texte |
| `requirements-conversion.txt` | Bibliothèques nécessaires à la conversion |
| `n8n/docker-compose.yml` | Lancement de n8n (version B) dans Docker |
| `n8n/workflow-*.json` | Workflows n8n : indexation, assistant par formulaire, webhook pour les tests |
| `n8n/credential-ollama.json` | Adresse d’Ollama pour n8n (aucun secret) |
| `n8n/tester-webhook.ps1` | Envoi des 25 questions au webhook de la version B |
| `n8n/preparer-demo.ps1` | Préparation de la version B avant la démo (n8n, Ollama, indexation, réchauffement) |
| `n8n/demo.md` | Scénario de la démo de la version B |
| `resultats/version-b/` | Résultats des essais de la version B |
| `indexer.py` | Version A : indexation du corpus dans ChromaDB (collection `corpus_etudes`) |
| `repondre.py` | Version A : réponse à une question avec les sources |
| `tester_version_a.py` | Version A : envoi des 25 questions et production d’un tableau à corriger |
| `requirements-version-a.txt` | Dépendances Python de la version A |
| `resultats/version-a/` | Résultats, bilan et captures de la version A |
| `demo-version-a.md` | Scénario de la démo de la version A |
| `tests/test_conversion.py` | Test de la conversion PowerPoint et des relances |
| `recherche_bm25.py` | Recherche locale par mots-clés avec BM25 |
| `essais_bm25.py` | Exécution des 25 questions et production des tableaux locaux |
| `verifier_resultats_bm25.py` | Vérification des éléments attendus dans les passages retrouvés |
| `tests/test_bm25.py` | Tests de la recherche BM25 |
| `tester_assistant.py` | Envoi des questions au webhook n8n et création d’un tableau local |
| `tests/test_tester_assistant.py` | Tests du script de questions pour n8n |
| `resultats/bm25/` | Bilan et tableau des résultats de l’essai BM25 |
| `comparaison-cloudflare.md` | Comparaison documentaire avec Cloudflare |
| `comparaison-bm25-n8n.md` | Première comparaison des résultats BM25 et n8n |
| `comparaison-bm25-version-a.md` | Comparaison des résultats BM25 et de la version Python |
| `comparaison-a-b.md` | Comparaison des versions A (Python) et B (n8n) |

## Façon de travailler

- Une branche par membre ou par tâche (ex. `version-a`, `version-b-n8n`, `corpus-tests`).
- Pull request vers `main`, relue par un autre membre avant la fusion.
- Aucun secret (`.env`, mots de passe, clés) dans le dépôt.

## Prérequis

| | Version A (Python) | Version B (n8n) |
|---|---|---|
| Système | Windows 11 (poste d’essai) | Windows 11 (poste d’essai) |
| Logiciels | Python 3 (3.14.3 utilisé), Ollama | Docker Desktop (WSL 2), Ollama |
| Modèles | `bge-m3`, `llama3.2:3b`, `qwen2.5:7b` : environ 8 Go d’espace disque | `bge-m3`, `llama3.2:3b` : environ 3,2 Go d’espace disque |
| Mémoire | Au moins 16 Go recommandés (voir la recommandation du [rapport](rapport.md)) ; une carte graphique accélère les réponses mais n’est pas nécessaire | Idem ; Docker limité à 6 Go (étape 1) |
| Données | Les 29 textes dans `corpus/texte/` (local, non publié) | Idem |
| Comptes | Aucun | Compte administrateur n8n local, créé à la première ouverture (aucun mot de passe dans le dépôt) |

## Versions utilisées

| Logiciel / modèle | Version |
|---|---|
| Ollama | 0.40.21 sur les deux postes : Sèdrick (version A) et Abdoulaye (version B, mis à jour automatiquement ; 0.40.19 à l’installation du 2026-12-02 et pour les essais du 2026-12-04) |
| Docker Desktop (moteur) | 29.9.3 (poste d’Abdoulaye) |
| ChromaDB | 1.5.9 (poste de Sèdrick, version A) |
| Bibliothèque Python `ollama` | 0.6.5 (poste de Sèdrick, version A) |
| n8n | 3.4.2 (image `docker.n8n.io/n8nio/n8n:3.4.2`, poste d’Abdoulaye) |
| Python | 3.14.3 (poste de Sèdrick, version A) |
| `bge-m3` | `790764642607` (1,2 Go) |
| `llama3.2:3b` | `a80c4f17acd5` (2,0 Go) |
| `qwen2.5:7b` | `845dbda0ea48` (4,7 Go) |

## Installation

### Version A — poste d’essai de Sèdrick

Poste : Windows 11, Intel Core i9-14900HX, 64 Go de mémoire, NVIDIA GeForce RTX 4090 Laptop GPU ; Ollama utilise la carte graphique (`ollama ps` : 100 % GPU), contrairement au poste d’Abdoulaye (processeur). Les temps de réponse des deux versions ne sont donc pas directement comparables.

1. Installer Ollama (ollama.com/download), puis `ollama pull bge-m3`, `ollama pull llama3.2:3b`, `ollama pull qwen2.5:7b` et vérifier avec `ollama list`.
2. Créer l’environnement Python et installer les dépendances :

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-version-a.txt
```

3. Lancer ChromaDB en serveur (laisser la fenêtre ouverte) :

```powershell
chroma run --path ./chroma_data --port 8000
```

4. Placer les 29 textes dans `corpus/texte/` (dossier local, non publié), puis indexer dans la collection `corpus_etudes` (passages de 1 000 caractères, chevauchement de 200, embeddings `bge-m3`) :

```powershell
python indexer.py corpus/texte
```

5. Poser une question (3 passages consultés, température 0) :

```powershell
python repondre.py "Quel volume a été utilisé pour conserver les notes de l’API Docker ?" --modele llama3.2:3b
```

6. Tester les 25 questions et enregistrer un tableau à corriger :

```powershell
python tester_version_a.py resultats/version-a/llama-1.csv --modele llama3.2:3b
```

### Version B — poste d’essai d’Abdoulaye

Poste : Windows 11, AMD Ryzen AI 7 350 (8 cœurs), 32 Go de mémoire, SSD. Les modèles tournent sur le processeur (la carte graphique intégrée n’est pas utilisée par Ollama).

**Étape 1 — Limiter la mémoire de Docker (fait le 2026-12-02).** Une première installation de tous les outils en même temps a fait bloquer l’ordinateur : sans limite, Docker (WSL 2) peut prendre la moitié de la mémoire. On crée le fichier `%USERPROFILE%\.wslconfig` :

```ini
[wsl2]
memory=6GB
processors=4
swap=4GB
```

Puis on redémarre WSL avec `wsl --shutdown` (Docker Desktop relance son moteur). Vérification : un conteneur voit 4 processeurs et environ 6 Go de mémoire.

**Étape 2 — Ollama et les modèles (fait le 2026-12-02).** Installer Ollama pour Windows depuis le site officiel (ollama.com/download), puis télécharger un seul modèle à la fois :

```powershell
ollama pull bge-m3
ollama pull llama3.2:3b
ollama list
```

Vérifications :
- l’API répond sur `http://localhost:11434/api/version` ;
- `bge-m3` produit des vecteurs de dimension 1024 et rapproche bien une question de la phrase qui y répond (similarité 0,62 contre 0,39 pour une phrase hors sujet) ;
- `llama3.2:3b`, avec un passage du rapport Docker, répond correctement à la question 03 (`notes-data`, en 5 s environ) et répond « Information introuvable dans les documents » à la question 24 ;
- les deux modèles chargés ensemble utilisent environ 3,8 Go de mémoire.

**Étape 3 — n8n dans Docker (fait le 2026-12-02).** La configuration est dans [`n8n/docker-compose.yml`](n8n/docker-compose.yml) :
- version de n8n figée (3.4.2) pour que les tests se fassent toujours avec la même ;
- port publié seulement sur `127.0.0.1` (n8n n’est pas accessible depuis le réseau) ;
- volume `n8n_data` qui garde le compte et les workflows après un redémarrage ;
- mémoire limitée à 2 Go ; télémétrie désactivée.

```powershell
docker compose -f n8n/docker-compose.yml up -d     # démarrer
docker compose -f n8n/docker-compose.yml down      # arrêter (les données restent dans le volume)
```

Ouvrir `http://localhost:5678` et créer le compte administrateur local (le mot de passe n’est jamais mis dans le dépôt).

Vérifications :
- `http://localhost:5678/healthz` répond ; n8n utilise environ 430 Mo au démarrage ;
- depuis le conteneur, `http://host.docker.internal:11434` répond (Ollama 0.40.19) et liste `bge-m3` et `llama3.2:3b`. Ollama reste à l’écoute sur `127.0.0.1` seulement : il n’a pas fallu l’ouvrir au réseau.

Dans n8n, l’identifiant (*credential*) Ollama utilise l’adresse `http://host.docker.internal:11434` (et non `localhost`, qui désigne le conteneur lui-même).

**Étape 4 — workflows RAG (construits le 2026-12-03 ; testés avec les documents à l’étape 5).** Magasin vectoriel intégré de n8n (*Simple Vector Store*), solution de repli prévue dans la proposition ; le branchement sur la collection ChromaDB commune n’a pas été fait.

| Fichier | Workflow | Lancement |
|---|---|---|
| `n8n/workflow-indexation.json` | Lit `corpus/texte` (`.txt` et `.md`), découpe en passages (1000 caractères, chevauchement de 200, comme BM25 ; 150 jusqu’au 2026-12-08), calcule les vecteurs avec `bge-m3` et garde le nom du fichier comme `source` | Bouton dans n8n ou `http://localhost:5678/webhook/indexer-corpus` |
| `n8n/workflow-assistant.json` | Formulaire : question → 4 passages les plus proches → `llama3.2:3b` (température 0) → réponse avec la source et les passages consultés | `http://localhost:5678/form/assistant` |
| `n8n/workflow-assistant-webhook.json` | Même chaîne, réponse en JSON (`reponse`, `passages`, `sources_consultees`, `duree_s`) pour le script de tests | `POST http://localhost:5678/webhook/assistant-tests` avec `{"question": "..."}` |

Le prompt demande de répondre seulement à partir des passages, de citer la source, et sinon de répondre exactement « Information introuvable dans les documents. ».

Importer dans n8n (le conteneur doit être démarré) :

```powershell
foreach ($f in 'credential-ollama.json','workflow-indexation.json','workflow-assistant.json','workflow-assistant-webhook.json') { docker cp "n8n/$f" "n8n:/tmp/$f" }
docker exec n8n n8n import:credentials --input=/tmp/credential-ollama.json
docker exec n8n n8n import:workflow --input=/tmp/workflow-indexation.json
docker exec n8n n8n import:workflow --input=/tmp/workflow-assistant.json
docker exec n8n n8n import:workflow --input=/tmp/workflow-assistant-webhook.json
docker exec n8n n8n publish:workflow --id=p3IndexCorpus001
docker exec n8n n8n publish:workflow --id=p3AssistantRag01
docker exec n8n n8n publish:workflow --id=p3AssistantHook1
```

Points à connaître :
- le dossier `corpus/texte` est monté **en lecture seule** et n8n ne peut lire aucun autre dossier (`N8N_RESTRICT_FILE_ACCESS_TO`) ;
- le Simple Vector Store est en mémoire : **il se vide quand n8n redémarre**, il faut relancer l’indexation ;
- le formulaire et le webhook sont dans deux workflows distincts, car n8n 3.4.2 refuse un nœud *Respond to Webhook* derrière un déclencheur *Form*.

Vérifié sans documents : le formulaire s’affiche ; la chaîne complète répond « Information introuvable dans les documents. » en 11 s environ quand le corpus est vide.

**Étape 5 — premier essai avec les documents (2026-12-04).** Copier les textes dans `corpus/texte`, lancer l’indexation, puis envoyer les 25 questions :

```powershell
Invoke-RestMethod http://localhost:5678/webhook/indexer-corpus
.\n8n\tester-webhook.ps1 -Repo . -Out resultats\version-b\essai.json
```

Essai préliminaire (une exécution, 4 rapports indexés) : 12/15 au test 1, 5/5 au test 2, 3/5 au test 3, environ 7,5 s par réponse. Détail et analyse : [`resultats/version-b/essai-preliminaire-2026-12-04.md`](resultats/version-b/essai-preliminaire-2026-12-04.md).

Trois répétitions (mêmes paramètres) : résultats identiques à chaque fois (15/20, écart nul), temps moyen 6,7 s. Détail : [`resultats/version-b/repetitions-2026-12-04.md`](resultats/version-b/repetitions-2026-12-04.md).

**Collection ChromaDB commune.** La collection `corpus_etudes` est stockée dans `chroma_data/` (local, non publié) : le dépôt contient le script, pas les données. Pour s’y brancher, chaque poste lance son propre serveur ChromaDB et exécute `python indexer.py corpus/texte` (il faut Ollama avec `bge-m3` et les 29 textes). Caractéristiques : distance cosinus ; identifiant `<document>#<passage>` ; métadonnées `document` et `passage` ; texte du passage dans le champ document ; vecteurs `bge-m3` (1 024 dimensions). Le serveur écoute sur `localhost:8000` seulement ; depuis un conteneur Docker, il faudrait le lancer avec `--host 0.0.0.0`. La compatibilité avec le nœud ChromaDB de n8n n’a pas été testée.

### Résultats de la version A

Trois répétitions par modèle (29 documents, 3 passages, température 0). `llama3.2:3b` : test 1 9/15, test 2 4/5, test 3 3/5. `qwen2.5:7b` : test 1 10/15, test 2 5/5, test 3 3/5 (calcul strict). Temps moyen sous 1,5 s par question, seuil de 30 s respecté ; mémoire 2,6 Go et 4,8 Go. Détail et limites : [`resultats/version-a/bilan-version-a.md`](resultats/version-a/bilan-version-a.md).

### Conversion des documents

Installer les bibliothèques nécessaires :

```bash
python -m pip install -r requirements-conversion.txt
```

Placer les documents à convertir dans `corpus/originaux/`, puis lancer :

```bash
python convertir_documents.py corpus/originaux corpus/texte
```

Les textes sont enregistrés dans `corpus/texte/`. Le dossier `corpus/` est exclu de Git. Les fichiers déjà convertis sont conservés ; pour refaire une conversion, il faut d’abord déplacer ou supprimer le fichier texte correspondant. La conversion ne retire pas automatiquement les renseignements personnels.

### Recherche BM25

Pour rechercher dans les fichiers `.txt` et `.md` du corpus local :

```bash
python recherche_bm25.py corpus/texte "Quel volume conserve les notes de l’API Docker ?"
```

Le script découpe les textes en passages de 1 000 caractères avec un chevauchement de 200 caractères, puis affiche les trois passages les mieux classés. Il utilise les paramètres BM25 `k1 = 1,2` et `b = 0,75`. Les versions A et B utilisent le même découpage (1 000 caractères, chevauchement de 200), pour que la comparaison porte sur les mêmes passages. La recherche reste locale et aucun résultat n’est publié automatiquement.

Pour exécuter les 25 questions et enregistrer les résultats dans un nouveau dossier local :

```bash
python essais_bm25.py corpus/texte corpus/resultats-bm25
```

Le tableau indique si le document attendu est retrouvé ; la présence du passage attendu doit ensuite être vérifiée dans les passages enregistrés. Les fichiers de résultats incluent le texte des passages et restent dans `corpus/`.

Pour retrouver le tableau vérifié, utiliser ensuite :

```bash
python verifier_resultats_bm25.py corpus/resultats-bm25
```

Cette vérification cherche des éléments précis des réponses dans les passages ; elle doit être complétée par une lecture du contexte.

### Tester la version n8n

Quand n8n est démarré, que le webhook est publié et que le corpus prévu est indexé, on peut envoyer les 25 questions avec :

```bash
python tester_assistant.py corpus/resultats-n8n-1.csv
```

Le tableau contient les réponses, les passages, les sources consultées et les temps de réponse. Les colonnes de correction sont à remplir après lecture des réponses et vérification des sources. Les résultats restent dans `corpus/` et ne sont pas envoyés dans Git. Pour une autre répétition, choisir un nouveau nom de fichier.

Ce script utilise le webhook local de la version n8n. La version Python a son propre script, `tester_version_a.py` (voir l’installation de la version A, étape 6).
