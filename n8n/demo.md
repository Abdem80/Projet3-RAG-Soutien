# Démonstration — version B (n8n)

Durée visée : 3 minutes environ (la démo d’équipe dure 10 minutes au total).
Présentée par Abdoulaye.

## Avant la démo (5 minutes avant)

1. Fermer les logiciels lourds (Visual Studio, onglets inutiles).
2. Vérifier que Docker Desktop et Ollama sont ouverts.
3. Dans PowerShell, depuis le dossier du projet :

   ```powershell
   .\n8n\preparer-demo.ps1
   ```

   Le script démarre n8n si besoin, réindexe les documents et charge les modèles en mémoire. Il doit finir par « Prêt ».
4. Ouvrir dans **Edge ou Chrome** (pas dans un navigateur intégré, qui peut bloquer l’envoi du formulaire) :
   - onglet 1 : `http://localhost:5678` (connecté, workflow « Assistant d’études (formulaire) » ouvert) ;
   - onglet 2 : `http://localhost:5678/form/assistant`.
5. Garder ce fichier ouvert pour **copier-coller** les questions (voir la remarque sur les apostrophes plus bas).

Les modèles se déchargent après environ 5 minutes sans question : si l’attente est longue, relancer le script.

## Déroulement

### 1. Le problème et l’idée (30 s)
« Un étudiant a ses notes et ses rapports de labo dispersés. ChatGPT ne les connaît pas et peut inventer. Notre assistant répond **seulement à partir de nos documents**, cite **la source**, et dit quand l’information **n’existe pas**. Tout tourne sur mon ordinateur : rien ne sort sur Internet. »

### 2. Le workflow dans n8n (1 min) — onglet 1
Montrer le schéma de gauche à droite :
- **Formulaire** : la question de l’étudiant ;
- **Rechercher les passages** + **Embeddings bge-m3** : la question est transformée en vecteur et n8n prend les 4 passages les plus proches par le **sens**, pas par les mots ;
- **Rédiger la réponse** + **Ollama llama3.2:3b** : double-cliquer pour montrer le **prompt strict** (seulement les passages, citer la source, sinon « Information introuvable ») ;
- **Afficher la réponse**.

Dire : « La version A de Sèdrick fait la même chose en Python ; ici, c’est sans code, avec un formulaire prêt à l’emploi. »

### 3. Question normale (30 s) — onglet 2
Copier-coller :

> Dans le laboratoire Docker, quel service a servi à tester le réseau avec l’API ?

Attendu : `whoami`, source `29-rapport-docker-notes.md`, environ 6 s.

### 4. Question reformulée (30 s)
> Quelle adresse fallait-il ouvrir après avoir changé temporairement le port externe de l’API de notes ?

Attendu : `http://localhost:3001/notes`, source `29-rapport-docker-notes.md`.
Dire : « Le rapport ne dit pas “port externe”, il dit “changé temporairement le port”. La recherche par sens trouve quand même le bon passage. »

### 5. Question sans réponse (30 s)
> Quel était le budget prévu pour le serveur Azure du projet 1 ?

Attendu : « Information introuvable dans les documents. »
Dire : « C’est le plus important pour un étudiant : une date ou une consigne inventée peut coûter des points. »

### 6. Résultats mesurés (30 s)
- 25 questions × 3 répétitions par le webhook : **12/15** questions normales, **5/5** sans réponse, **3/5** reformulations, soit **15/20** (objectif : 16/20).
- Résultats identiques aux trois répétitions ; environ 8 s par réponse sur le processeur.
- La recherche trouve le bon document en 1ʳᵉ position pour 19 questions sur 20 : les erreurs viennent du petit modèle, à comparer avec `qwen2.5:7b`.
- Détail : `resultats/version-b/repetitions-2026-12-04.md`.

## Questions possibles et réponses

- **« Pourquoi pas seulement ChatGPT ? »** Il ne connaît pas nos documents et nos documents ne quittent pas l’ordinateur.
- **« Pourquoi n8n plutôt que Python ? »** Formulaire et webhook sans écrire de serveur ; mais moins de contrôle fin et des contraintes (formulaire et webhook dans deux workflows séparés). La comparaison A/B chiffrée sera dans le rapport.
- **« Que se passe-t-il si n8n redémarre ? »** La mémoire intégrée (Simple Vector Store) se vide : il faut réindexer (12 s). C’est pourquoi la suite prévue est ChromaDB, persistante et partagée avec la version A.
- **« Le modèle peut-il quand même se tromper ? »** Oui : 5 erreurs sur 20, toujours les mêmes, quand il choisit la mauvaise information dans un bon passage. Il n’a rien inventé sur les questions sans réponse.

## Remarque : apostrophes

Les questions du jeu utilisent l’apostrophe typographique (’). En tapant une apostrophe droite (') pour la question 24, le modèle a répondu « Il n’est pas possible de déterminer… » avec une source au lieu de « Information introuvable dans les documents. » : il n’invente pas, mais la formulation change. C’est pourquoi on copie-colle les questions de la démo. À noter dans les limites du rapport (sensibilité du petit modèle à de petites variations de la question).

## Plan B

- Si n8n ou Ollama ne répond pas : relancer `.\n8n\preparer-demo.ps1`.
- Si rien ne fonctionne : montrer la **vidéo de secours** et les captures de `resultats/version-b/captures/`.

## Vidéo de secours (à enregistrer par Abdoulaye)

Enregistrer les étapes 2 à 5 avec la Barre de jeux de Windows (**Win + Alt + R** pour démarrer et arrêter ; la vidéo va dans `Vidéos\Captures`) ou l’Outil Capture d’écran (mode vidéo). Garder la vidéo **hors du dépôt Git** (fichier lourd) et noter son emplacement dans le journal.
