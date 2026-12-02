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
| Ollama | 0.40.19 (poste d’Abdoulaye, installé le 2026-12-02) |
| Docker Desktop (moteur) | 29.9.3 (poste d’Abdoulaye) |
| ChromaDB | [à compléter] |
| n8n | [à compléter] |
| Python | [à compléter] |
| `bge-m3` | `790764642607` (1,2 Go) |
| `llama3.2:3b` | `a80c4f17acd5` (2,0 Go) |
| `qwen2.5:7b` | [à compléter] |

## Installation

[Version A et ChromaDB : à compléter par Sèdrick.]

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

**Étape 3 — n8n dans Docker :** à faire (conteneur unique avec un volume, connexion à Ollama par `http://host.docker.internal:11434`).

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
