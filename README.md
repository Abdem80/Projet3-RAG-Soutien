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
