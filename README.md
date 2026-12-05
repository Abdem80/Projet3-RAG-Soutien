# Projet 3 — Évaluation d’une RAG locale comme assistant d’études en Techniques de l’informatique

Équipe : Sèdrick Zahn, Abdoulaye Dembele, Catherine Guilene Ngo Ebga

Assistant d’études local (Ollama + ChromaDB) qui répond aux questions d’un étudiant à partir de ses propres documents (notes, énoncés, procédures et README de projets) en citant ses sources, construit de deux façons (script Python et workflow n8n) et comparé à une recherche BM25 sans IA.

> Les documents du corpus restent en local (dossier `corpus/`, exclu par le `.gitignore`). Le dépôt contient seulement leur liste, le jeu de questions et les résultats.

## Contenu du dépôt

| Fichier | Rôle |
|---|---|
| `proposition.md` | Proposition de l’équipe |
| `proposition-modele.md` | Modèle fourni par l’enseignant |
| `projet3.pdf` | Énoncé du projet |
| `journal.md` | Journal d’équipe (tâches, veille, usage d’agents IA) |
| `planning.md` | Planning de réalisation après la révision du sujet |
| `corpus.md` | Liste et provenance des documents du corpus |
| `questions-notes-techniques.md` | Questions, réponses et sources pour les tests |
| `convertir_documents.py` | Script de conversion des documents en texte |
| `requirements-conversion.txt` | Bibliothèques nécessaires à la conversion |
| `tests/test_conversion.py` | Test de la conversion PowerPoint et des relances |
| `recherche_bm25.py` | Recherche locale par mots-clés avec BM25 |
| `essais_bm25.py` | Exécution des 25 questions et production des tableaux locaux |
| `verifier_resultats_bm25.py` | Vérification des éléments attendus dans les passages retrouvés |
| `tests/test_bm25.py` | Tests de la recherche BM25 |
| `resultats/bm25/` | Bilan et tableau des résultats de l’essai BM25 |

## Façon de travailler

- Une branche par membre ou par tâche (ex. `version-a`, `version-b-n8n`, `corpus-tests`).
- Pull request vers `main`, relue par un autre membre avant la fusion.
- Aucun secret (`.env`, mots de passe, clés) dans le dépôt.

## Versions utilisées

| Logiciel / modèle | Version |
|---|---|
| Ollama | [à compléter] |
| ChromaDB | [à compléter] |
| n8n | [à compléter] |
| Python | [à compléter] |
| `bge-m3`, `llama3.2:3b`, `qwen2.5:7b` | [à compléter] |

## Installation

[À compléter par chaque responsable.]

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

Le script découpe les textes en passages de 1 000 caractères avec un chevauchement de 200 caractères, puis affiche les trois passages les mieux classés. Il utilise les paramètres BM25 `k1 = 1,2` et `b = 0,75`. Pour que la comparaison porte sur les mêmes passages, le découpage devra être coordonné avec la version RAG. La recherche reste locale et aucun résultat n’est publié automatiquement.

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
