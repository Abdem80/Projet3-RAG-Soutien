# Journal — Projet 3 : Évaluation d’une RAG locale comme assistant d’études en Techniques de l’informatique

Équipe : Sèdrick Zahn, Abdoulaye Dembele, Catherine Guilene Ngo Ebga

Dépôt : [Projet3-RAG-Soutien](https://github.com/Abdem80/Projet3-RAG-Soutien)

## Tâches et responsables

| Tâche | Responsable | État |
|---|---|---|
| Proposition remise dans Léa | Toute l’équipe | Fait |
| Dépôt GitHub créé, invitation envoyée à l’enseignant | Abdoulaye | Fait (enseignant, Catherine et Sèdrick ont accès) |
| Faire approuver le sujet révisé | Toute l’équipe | Fait (approuvé le 2026-11-25, notes de cours autorisées) |
| Fournir ses documents d’études pour le corpus | Toute l’équipe | Fait (29 documents, voir `corpus.md`) |
| Corpus, jeu de 25 questions figé | Catherine | Fait (2026-12-01) |
| Recherche BM25 sur les 25 questions | Catherine | Fait (2026-12-03, PR n° 4) |
| Version B (n8n, formulaire, webhook) | Abdoulaye | Fait : 29 documents (388 passages), 3 répétitions (PR n° 8) ; Simple Vector Store (solution de repli), nœud ChromaDB de n8n non testé |
| Démo de la version B | Abdoulaye | Scénario et script prêts ; répétition complète le 2026-12-08 (indexation 122 s, mémoire 3,8 Go) ; pas de vidéo de secours |
| Démo de la version A | Sèdrick | Scénario écrit (`demo-version-a.md`) et répété sur le poste (2026-12-08) |
| Version A (script Python, Ollama, ChromaDB) | Sèdrick | Fait (PR n° 10, fusionnée le 2026-12-08) ; collection `corpus_etudes` sur le poste de Sèdrick |
| Comparaison `llama3.2:3b` / `qwen2.5:7b` | Sèdrick | Fait (`resultats/version-a/bilan-version-a.md`, PR n° 10) |
| Script de tests commun aux versions A et B | Catherine | Fait pour la version B (`tester_assistant.py`, PR n° 6) ; la version A a son propre script (`tester_version_a.py`) |
| Comparaison documentaire avec Cloudflare | Catherine | Fait (`comparaison-cloudflare.md`, PR n° 7) |
| Comparaison RAG / BM25 | Catherine | Fait (`comparaison-bm25-n8n.md`, PR n° 9 et 13) |
| Comparaison A / B | Abdoulaye | Fait (`comparaison-a-b.md`, PR n° 12) |
| Rapport, `remise.md`, tag `projet3-final` | Toute l’équipe | Rapport complété et `remise.md` créé (2026-12-08) ; tag `projet3-final` à poser après la fusion de la branche `remise` dans `main` |
| Veille (releases Ollama, Chroma, n8n) | Abdoulaye | En cours (versions d’Ollama et de n8n notées) |

## Entrées

### 2026-11-10 — Choix du sujet (toute l’équipe)
- **Résultat :** sujet retenu : évaluation d’une RAG locale (Ollama + ChromaDB) pour le soutien informatique, avec deux versions (Python et n8n) et comparaison avec BM25.
- **Décision :** équipe de trois ; ajout de la version n8n et de la comparaison de deux modèles pour adapter l’ampleur au nombre de participants.
- **Prochaine étape :** remettre la proposition au cours 11 et créer le dépôt.

### 2026-11-10 — Veille (Abdoulaye)
- **Outil :** documentation officielle de n8n.
- **Information :** n8n offre un nœud officiel Chroma Vector Store (insertion et récupération de documents, branchement à une chaîne question-réponse).
  Source : https://docs.n8n.io/integrations/builtin/cluster-nodes/root-nodes/n8n-nodes-langchain.vectorstorechroma/
- **Conséquence :** la version B peut interroger la même collection ChromaDB que la version A. ChromaDB sera donc exécuté en mode serveur. Le magasin intégré de n8n (non persistant) reste la solution de repli.

### 2026-11-10 — Utilisation d’un agent IA (Abdoulaye)
- **Objectif :** adapter la proposition au modèle de l’enseignant et répartir le travail à trois.
- **Apport retenu :** structure de la répartition des tâches, ajout de la version n8n et de la comparaison de modèles.
- **Vérification :** existence du nœud Chroma de n8n vérifiée dans la documentation officielle ; proposition relue par l’équipe.
- **Correction :** aucune.

### 2026-11-10 — Révision de la proposition (Catherine)
- **Résultat :** en-tête complété (noms, lien du dépôt, date), sections réorganisées, preuve d’utilité précisée (16 sur 20 et 5 sur 5), matériel du poste d’essai précisé, dates de consultation des sources ajoutées.
- **Décision :** toute modification majeure du sujet ou du travail prévu sera soumise à l’enseignant.

### 2026-11-11 — Dépôt GitHub et accès (Abdoulaye)
- **Résultat :** dépôt privé créé (https://github.com/Abdem80/Projet3-RAG-Soutien) avec la proposition, le journal, l’énoncé, un README et un `.gitignore` (environnements virtuels, secrets, données locales de ChromaDB et de n8n exclus).
- **Accès :** Catherine (Guilene-choco92) a accepté l’invitation ; invitations envoyées à Sèdrick (5edrickk) et à l’enseignant (nicolas.payre@cegepsherbrooke.qc.ca), en attente d’acceptation.
- **Décision :** une branche et une pull request relue par un autre membre pour chaque tâche (voir README).
- **Prochaine étape :** confirmer l’acceptation des invitations ; commencer les travaux du cours 12.

### 2026-11-11 — Utilisation d’un agent IA (Abdoulaye)
- **Objectif :** initialiser le dépôt Git, le publier sur GitHub et gérer les invitations.
- **Apport retenu :** `.gitignore`, README de départ, création du dépôt privé, invitation de Catherine, suivi de l’état du dépôt.
- **Vérification :** invitations et collaborateurs vérifiés dans GitHub ; l’invitation de l’enseignant a été envoyée par Abdoulaye depuis l’interface web.
- **Correction :** aucune.

### 2026-11-25 — Révision du sujet après la rencontre avec l’enseignant (toute l’équipe)
- **Décision :** à la demande de l’enseignant, le corpus devient **nos propres documents d’études** (notes, énoncés, procédures, README et journaux de nos projets) au lieu d’une documentation fictive ou publique. Une RAG n’a d’intérêt que sur des documents que le modèle ne connaît pas.
- **Conséquences :** l’utilisateur devient un étudiant en Techniques de l’informatique ; le test 3 porte maintenant sur des questions reformulées (au lieu de questions en français sur des documents en anglais) ; les documents restent en local (`corpus/` exclu du dépôt) et les informations personnelles sont retirées avant l’indexation. Architecture, comparaisons et répartition inchangées.
- **Prochaine étape :** faire approuver la proposition révisée ; rassembler les documents ; suivre le `planning.md`.

### 2026-11-25 — Suivi des accès et mise à jour du journal (Abdoulaye)
- **Résultat :** collaborateurs vérifiés dans GitHub : l’enseignant (Nic365) et Catherine (Guilene-choco92) ont accepté l’invitation ; celle de Sèdrick (5edrickk), envoyée le 2026-11-10, est toujours en attente. Proposition confirmée comme remise dans Léa. Nom complet de Catherine corrigé dans le README.
- **Prochaine étape :** relancer Sèdrick pour qu’il accepte l’invitation ; ajouter une trace de veille issue des notes de version (Ollama, Chroma, n8n).

### 2026-11-25 — Utilisation d’un agent IA (Abdoulaye)
- **Objectif :** relever les incohérences du dépôt et les corriger.
- **Apport retenu :** liste des champs incomplets du README et du journal, vérification des collaborateurs et invitations par l’API GitHub.
- **Vérification :** statuts (remise Léa, relecture, identité du compte de l’enseignant) confirmés par l’équipe avant modification.
- **Correction :** aucune.

### 2026-11-25 — Approbation du sujet révisé (toute l’équipe)
- **Résultat :** l’enseignant a approuvé la révision du sujet. Il autorise l’utilisation de nos notes de cours dans le corpus.
- **Conséquence :** la mention « autorisation à confirmer » est retirée de la proposition ; les documents restent tout de même en local et sont nettoyés de toute information personnelle avant l’indexation.
- **Prochaine étape :** fournir les documents d’ici le 27 novembre ; suivre le `planning.md`.

### 2026-12-01 — Corpus et questions (Catherine)
- **Résultat :** sélection de 25 notes de cours et de 4 rapports de laboratoires, préparation de la liste du corpus et de 25 questions avec leurs réponses et leurs sources.
- **Vérification :** les réponses attendues ont été comparées aux rapports ; une recherche dans les 29 documents actuels n’a pas trouvé les réponses aux cinq questions sans réponse. Le corpus et les questions seront revérifiés si les documents changent.
- **Relecture :** Sèdrick a proposé des corrections au script, aux questions et à la présentation du corpus. Le script a été corrigé et testé avec des tableaux et des groupes PowerPoint ainsi que sur une deuxième exécution.
- **Suite :** faire relire la pull request et préparer la comparaison BM25.

### 2026-12-01 — Utilisation de ChatGPT et de Codex (Catherine)
- **Objectif :** préparer le corpus, les questions et le script de conversion.
- **Aide utilisée :** ChatGPT m’a aidée à écrire le script de conversion. Codex m’a aidée à vérifier et à corriger le script après les commentaires de Sèdrick. Les outils m’ont aussi aidée à préparer la liste des documents et les questions.
- **Vérification :** le script a été essayé avec des fichiers PDF, Word et PowerPoint. Nous avons aussi testé la lecture des tableaux et des groupes PowerPoint ainsi que le deuxième lancement du script. Les réponses ont été comparées aux rapports.
- **Corrections :** les problèmes relevés par Sèdrick ont été corrigés. Les questions générales ont été remplacées par des questions sur nos travaux et la provenance des documents a été précisée.

### 2026-12-02 — Installation progressive du poste d’essai de la version B (Abdoulaye)
- **Problème :** une première tentative d’installer Ollama, Docker et n8n en même temps a fait bloquer l’ordinateur.
- **Diagnostic :** le poste suffit (32 Go de mémoire, 8 cœurs, SSD), mais Docker (WSL 2) n’avait aucune limite et pouvait prendre la moitié de la mémoire ; plusieurs logiciels lourds étaient ouverts en même temps.
- **Résultat :** fichier `.wslconfig` créé (Docker limité à 6 Go et 4 processeurs, vérifié dans un conteneur) ; Ollama 0.40.19 installé ; `bge-m3` et `llama3.2:3b` téléchargés un à la fois et testés. Avec un passage du rapport Docker, `llama3.2:3b` répond correctement à la question 03 en 5 s environ et répond « information introuvable » à la question 24. Les deux modèles chargés utilisent environ 3,8 Go. Procédure et versions ajoutées au README.
- **Limite :** test manuel sur deux questions avec un passage fourni à la main ; ce n’est pas encore la recherche dans les documents ni un résultat des tests officiels.
- **Décision :** installer une étape à la fois et vérifier la mémoire entre chaque étape. `qwen2.5:7b` n’est pas installé sur ce poste (partie de Sèdrick).
- **Prochaine étape :** lancer n8n dans Docker avec un volume, le connecter à Ollama, puis faire un premier workflow.

### 2026-12-02 — Veille (Abdoulaye)
- **Outil :** version affichée par Ollama à l’installation (`ollama --version`, API `/api/version`).
- **Information :** Ollama 0.40.19 ; empreintes des modèles `bge-m3` (790764642607) et `llama3.2:3b` (a80c4f17acd5).
- **Conséquence :** ces versions sont notées dans le README avant les tests ; si une mise à jour d’Ollama ou des modèles survient avant les essais, elle sera notée ici et les tests seront faits avec une seule version.

### 2026-12-02 — Utilisation d’un agent IA (Abdoulaye)
- **Objectif :** analyser l’état du dépôt, comprendre pourquoi l’ordinateur bloquait et installer les outils sans risque.
- **Aide utilisée :** Claude Code a vérifié le matériel, proposé la limite de mémoire de Docker, créé le fichier `.wslconfig`, téléchargé et testé les modèles, puis rédigé la procédure du README et cette entrée.
- **Vérification :** limites vérifiées dans un conteneur ; versions vérifiées avec `ollama list` et l’API ; réponses des modèles comparées au jeu de questions. L’installateur d’Ollama a été téléchargé et lancé par Abdoulaye depuis le site officiel.
- **Correction :** l’agent avait d’abord estimé le téléchargement de `llama3.2:3b` « presque fini » à partir de la taille d’un fichier réservé d’avance ; l’estimation a été corrigée.

### 2026-12-02 — n8n installé dans Docker (Abdoulaye)
- **Résultat :** n8n 3.4.2 lancé avec `n8n/docker-compose.yml` (version figée, port seulement sur `127.0.0.1`, volume pour les données, limite de 2 Go, télémétrie désactivée). Compte administrateur local créé par Abdoulaye. Depuis le conteneur, n8n joint Ollama par `http://host.docker.internal:11434` et voit `bge-m3` et `llama3.2:3b`.
- **Vérification :** `/healthz` répond ; environ 430 Mo utilisés au démarrage ; la connexion à Ollama a fonctionné sans ouvrir Ollama au réseau.
- **Veille :** version de n8n relevée à l’installation (3.4.2) et notée dans le README ; l’avis de nouvelle version de n8n reste activé pour la suite.
- **Aide d’un agent IA :** Claude Code a écrit le fichier `docker-compose.yml`, lancé le conteneur et fait les vérifications ; Abdoulaye a créé le compte lui-même (aucun mot de passe saisi par l’agent ni enregistré dans le dépôt).
- **Prochaine étape :** premier workflow dans n8n (question → recherche → réponse avec la source), d’abord avec le magasin intégré sur quelques rapports, puis avec ChromaDB.

### 2026-12-03 — Workflows RAG de la version B (Abdoulaye)
- **Résultat :** trois workflows construits, importés et activés dans n8n, et exportés dans `n8n/` : indexation du corpus (Simple Vector Store, `bge-m3`, passages de 1000 caractères avec chevauchement de 150, nom du fichier gardé comme source), assistant par formulaire et webhook JSON pour le script de tests. Réponse avec `llama3.2:3b` (température 0) et un prompt strict (réponse seulement à partir des passages, source citée, sinon « Information introuvable dans les documents. »).
- **Vérification :** le formulaire s’affiche ; avec un corpus vide, la chaîne complète répond « Information introuvable dans les documents. » en 11 s environ.
- **Problèmes rencontrés :** n8n 3.4.2 refuse un nœud *Respond to Webhook* dans le même workflow qu’un formulaire → formulaire et webhook séparés en deux workflows ; même adresse pour le formulaire et le webhook → webhook renommé `assistant-tests` ; le modèle ajoutait « Source : » à une réponse introuvable → réponse normalisée.
- **Limite :** pas encore testé avec les documents (le corpus n’est pas encore sur ce poste) ; le Simple Vector Store se vide au redémarrage de n8n.
- **Aide d’un agent IA :** Claude Code a lu les paramètres des nœuds dans n8n 3.4.2, écrit les workflows en JSON, les a importés et testés.
- **Prochaine étape :** récupérer les rapports de laboratoire auprès de Catherine, indexer et tester les questions du jeu ; ensuite, brancher le workflow sur ChromaDB.

### 2026-12-04 — Premier essai de la version B avec les documents (Abdoulaye)
- **Préparation :** les 4 rapports de laboratoire (26 à 29) ont été relus avant l’indexation : aucun matricule, courriel ou note ; seulement un nom d’utilisateur GitHub dans un lien et des initiales dans des noms de bases. Indexation : 4 documents, 19 passages, 12 s.
- **Résultat (une exécution) :** test 1 = 12/15 (seuil atteint tout juste), test 2 = 5/5, test 3 = 3/5 (seuil de 4/5 non atteint) ; global 15/20 (75 %, objectif 80 %). Environ 7,5 s par réponse. Détail dans `resultats/version-b/essai-preliminaire-2026-12-04.md`.
- **Analyse :** le document attendu est retrouvé au rang 1 pour 19 questions sur 20 ; les 5 erreurs viennent de `llama3.2:3b`, qui choisit la mauvaise information dans un bon passage ou reste vague. Aucune invention sur les 5 questions sans réponse.
- **Limites :** une seule exécution ; corpus réduit à 4 documents sur 29 ; correction faite à la main.
- **Décision :** ne pas ajuster le prompt pour réussir ces questions précises (le jeu est figé) ; toute modification de paramètre sera notée et appliquée à tout le jeu.
- **Aide d’un agent IA :** Claude Code a lancé l’indexation, envoyé les questions par le webhook, proposé une correction de chaque réponse et rédigé le tableau ; corrections vérifiées par rapport au corrigé.
- **Prochaine étape :** répéter l’essai trois fois ; indexer les 29 documents dès que les textes convertis sont disponibles ; brancher le workflow sur la collection ChromaDB de Sèdrick.

### 2026-12-04 — Trois répétitions des tests sur la version B (Abdoulaye)
- **Résultat :** mêmes paramètres, corpus réindexé, 25 questions × 3. Test 1 = 12/15, test 2 = 5/5, test 3 = 3/5 à chaque répétition ; global 15/20 (75 %), écart nul entre répétitions. Temps moyen 6,7 s (7,9 s à la première répétition). Détail dans `resultats/version-b/repetitions-2026-12-04.md`.
- **Observation :** 22 réponses sur 25 identiques mot pour mot (température 0) ; les variations des questions 06, 15 et 19 ne changent pas la correction. Les répétitions 2 et 3 ont des temps très courts sur certaines questions, probablement parce qu’Ollama réutilise un calcul déjà fait : la première répétition est la plus représentative.
- **Conclusion provisoire :** les erreurs sont stables, donc liées au modèle `llama3.2:3b` et non au hasard ; à comparer avec `qwen2.5:7b` et avec les 29 documents.
- **Aide d’un agent IA :** Claude Code a lancé les répétitions, comparé les réponses et calculé les temps ; corrections vérifiées par rapport au corrigé.

### 2026-12-04 — Préparation de la démo de la version B (Abdoulaye)
- **Résultat :** scénario de 3 minutes dans `n8n/demo.md` (workflow, question normale, reformulée, sans réponse, résultats), script `n8n/preparer-demo.ps1` (démarre n8n, vérifie Ollama, réindexe, charge les modèles) et trois captures dans `resultats/version-b/captures/`.
- **Vérification :** les trois questions choisies ont été posées par le formulaire : `whoami` avec la bonne source (5,7 s), `http://localhost:3001/notes` avec la bonne source (8,8 s), « Information introuvable dans les documents. » pour le budget Azure (6,9 s). Le script de préparation a été exécuté avec succès.
- **Problèmes rencontrés :** le navigateur intégré de l’agent bloque l’envoi du formulaire (`ERR_BLOCKED_BY_CLIENT`, aucune requête reçue par n8n) → la démo se fait dans Edge ou Chrome. En tapant la question 24 avec une apostrophe droite au lieu de l’apostrophe typographique, le modèle a répondu « Il n’est pas possible de déterminer… » avec une source, au lieu de « Information introuvable » : pas d’invention, mais une formulation instable → questions de la démo copiées-collées, limite à noter dans le rapport.
- **Aide d’un agent IA :** Claude Code a testé le formulaire, écrit le scénario et le script de préparation, et pris les captures.
- **Prochaine étape :** enregistrer la vidéo de secours (Abdoulaye) ; répéter la démo une fois en conditions réelles.

### 2026-12-03 — Premiers essais BM25 (Catherine)
- **Objectif :** préparer une recherche par mots-clés pour la comparer à la RAG.
- **Travail réalisé :** création du script de recherche et essais sur trois questions du corpus local.
- **Résultat :** pour ces trois questions, un passage contenant la réponse attendue apparaît dans les trois premiers résultats. Ces essais ne représentent pas encore les résultats des 25 questions.
- **Aide et vérification :** Codex a aidé à écrire et tester le script. Des tests ont vérifié le classement, les accents et le découpage des documents ; les trois essais ont été vérifiés dans les passages retournés.
- **Suite :** coordonner le découpage avec la version RAG et effectuer les essais sur les 25 questions.

### 2026-12-03 — Essai BM25 sur les 25 questions (Catherine)
- **Travail réalisé :** exécution des 25 questions sur les 29 documents locaux et vérification des passages retournés.
- **Résultat :** le passage attendu se trouve dans les trois premiers résultats pour 15 questions normales sur 15 et pour 4 questions reformulées sur 5. Pour la question reformulée restante, le rapport attendu est retrouvé mais pas le passage qui indique clairement le nom logique du volume.
- **Questions sans réponse :** BM25 a retourné des passages pour les cinq questions ; il ne produit pas de réponse ni de refus.
- **Conditions :** un essai avec des passages de 1 000 caractères et 200 caractères de chevauchement. Il faudra coordonner le découpage avec la version RAG avant de comparer les résultats.

### 2026-12-06 — État du projet (Abdoulaye)
- **Fusions :** Sèdrick a fusionné le 2026-12-05 la PR n° 4 (BM25, Catherine) puis la PR n° 3 (version B, Abdoulaye), après avoir intégré `main` dans la branche `version-b-n8n`. Les fichiers de la version B sont intacts dans `main`. Aucune approbation n’est enregistrée sur GitHub pour les PR n° 1 à 4.
- **Fait :** corpus de 29 documents et 25 questions figées (Catherine) ; BM25 sur les 25 questions (Catherine) ; version B fonctionnelle avec formulaire et webhook, 3 répétitions et démo prête (Abdoulaye).
- **Premiers résultats (pas encore comparables) :**
  - BM25, 29 documents (378 passages) : passage attendu dans les 3 premiers pour 15/15 questions normales et 4/5 reformulées ; aucune réponse rédigée ni refus pour les 5 questions sans réponse.
  - Version B, 4 documents (19 passages) : document attendu au rang 1 pour 19/20 questions ; réponse correcte pour 15/20 ; « Information introuvable » pour 5/5 questions sans réponse.
- **Points à régler avant les comparaisons :**
  - même corpus : la version B n’a indexé que les 4 rapports ; il faut les 29 textes convertis (déjà utilisés pour BM25) ;
  - même découpage : 1000 caractères avec 150 de chevauchement pour la version B, 200 pour BM25 ; choisir une seule valeur ;
  - version A et collection ChromaDB commune : rien dans le dépôt pour l’instant ; la suite de la version B (ChromaDB) et la comparaison A / B en dépendent.
- **Prochaines étapes :** récupérer les 29 textes et aligner le découpage (Abdoulaye et Catherine) ; refaire les 3 répétitions de la version B sur les 29 documents (Abdoulaye) ; faire le point sur la version A (Sèdrick) ; faire approuver les prochaines PR par un autre membre avant la fusion.
- **Aide d’un agent IA :** Claude Code a relevé l’état des branches, des PR et des résultats dans le dépôt et rédigé cette entrée ; l’état a été vérifié dans GitHub.

### 2026-12-06 — Reproduction manuelle de la version B (Abdoulaye)
- **Objectif :** vérifier que la version B se remet en marche et se teste sans l’agent, en suivant la procédure du README.
- **Travail réalisé :** arrêt complet (n8n, Ollama, Docker Desktop), puis redémarrage à la main dans l’ordre Docker → Ollama → n8n avec une vérification pour chacun. Question Q05 posée avant l’indexation, puis indexation (4 documents, 19 passages) et même question : « 3001 » avec la bonne source. Questions des trois tests posées dans le formulaire, puis les 25 questions envoyées par `n8n/tester-webhook.ps1`.
- **Résultat :** identique aux trois répétitions du 2026-12-04 : 15/20 réponses correctes, 5/5 « Information introuvable » sans source, document attendu au rang 1 pour 19/20 questions (rang 4 pour Q13, réponse quand même correcte grâce aux 4 passages fournis au modèle). Échecs Q03, Q04, Q06, Q16, Q20 ; Q24 tapée avec une apostrophe droite : pas d’invention, mais formulation différente. Résultats bruts : `resultats/version-b/essai-manuel-2026-12-06.json`.
- **Décision :** pas de vidéo de secours (non exigée par l’énoncé) ; les captures, les résultats JSON et `preparer-demo.ps1` servent de preuves locales.
- **Aide d’un agent IA :** Claude Code a expliqué chaque étape et les résultats attendus ; les commandes et les tests ont été exécutés et corrigés par Abdoulaye.

### 2026-12-08 — Installation et premiers scripts de la version A (Sèdrick)
- **Travail réalisé :** installation d’Ollama (0.40.21), des trois modèles, de Python 3.14.3 et de ChromaDB 1.5.9 ; scripts `indexer.py` (29 documents, 378 passages de 1 000 caractères avec 200 de chevauchement, collection `corpus_etudes`), `repondre.py` (3 passages, température 0, sources affichées) et `tester_version_a.py` (25 questions, tableau CSV).
- **Essais :** une question normale (question 03 : bon document source, mais le modèle écrit `notes-api_notes-data` au lieu de `notes-data`) et une question sans réponse (« Information introuvable »). Ce ne sont pas encore les tests officiels.
- **Remarque :** Ollama utilise la carte graphique sur ce poste ; les temps ne seront pas directement comparables à ceux de la version B.
- **Aide d’un agent IA :** objectif : écrire les scripts de la version A ; apport retenu : Claude Code a aidé à écrire `indexer.py`, `repondre.py` et `tester_version_a.py` ; vérification : les essais ci-dessus ont été vérifiés avec les passages retournés ; correction : aucune sur les scripts.
- **Suite :** tests 1 à 3 avec `llama3.2:3b` puis `qwen2.5:7b` (3 répétitions chacun).

### 2026-12-08 — Seuil de temps du test 3 (Sèdrick)
- **Décision :** avant de lancer les tests de la version A, le temps de réponse maximal accepté pour le test 3 est fixé à **30 secondes par question**, pour `llama3.2:3b` comme pour `qwen2.5:7b`.
- **Pourquoi :** le seuil est choisi avant d’avoir vu les résultats, pour ne pas l’ajuster ensuite. Il sera comparé au temps mesuré pour chaque question reformulée.

### 2026-12-08 — Tests 1 à 3 de la version A (Sèdrick)
- **Travail réalisé :** les 25 questions posées 3 fois avec `llama3.2:3b` puis 3 fois avec `qwen2.5:7b` (29 documents, 3 passages, température 0). Aucune erreur d’exécution.
- **Résultats (calcul strict) :** `llama3.2:3b` 9/15, 4/5 et 3/5 ; `qwen2.5:7b` 10/15, 5/5 et 3/5. Résultats identiques d’une répétition à l’autre (une seule réponse change, question 16 de `llama3.2:3b`). Aucun modèle n’atteint le seuil du test 1 (≥ 12/15).
- **Temps et mémoire :** temps moyen entre 0,6 et 1,4 s par question (maximum 15,8 s au chargement de `qwen2.5:7b`), seuil de 30 s respecté ; 2,6 Go (`llama3.2:3b`) et 4,8 Go (`qwen2.5:7b`), sur la carte graphique.
- **Problèmes :** le modèle répond « introuvable » alors que le bon rapport est dans les passages (questions 04, 07, 18) ; `llama3.2:3b` invente une réponse à la question 23.
- **Aide d’un agent IA :** objectif : préparer le tableau des réponses et un premier jugement de correction ; apport retenu : le tableau et les jugements (`oui`, `partielle`, `non`) ; vérification : chaque jugement relu un par un par Sèdrick ; correction : certains jugements « oui » proposés par l’agent ont été changés en « partielle ».
- **Détail :** `resultats/version-a/bilan-version-a.md`.

### 2026-12-07 — Préparation du script de tests (Catherine)
- **Travail réalisé :** préparation d’un script qui envoie les 25 questions au webhook de la version n8n et crée un tableau local avec les réponses, les sources et les temps.
- **Vérification :** j’ai essayé le script avec un faux webhook qui renvoie des réponses simulées aux 25 questions. J’ai aussi vérifié ce qui se passe en cas d’erreur de connexion et quand le fichier de résultats existe déjà. Le script n’a pas encore été essayé avec la vraie version n8n.
- **Suite :** essayer le script avec la version n8n et ajouter le fonctionnement de la version Python quand il sera confirmé avec Sèdrick. Corriger les résultats en vérifiant les réponses et les sources.
- **Aide utilisée :** Codex m’a aidée à préparer et à tester le script.

### 2026-12-07 — Comparaison documentaire avec Cloudflare (Catherine)
- **Travail réalisé :** comparaison de notre RAG locale avec Workers AI et Vectorize à partir de la documentation officielle.
- **Résultat :** j’ai comparé le fonctionnement, la confidentialité, les ressources, la facilité de mise en place et le coût. Cloudflare n’a pas été testé avec nos documents.
- **Point à vérifier :** deux pages de Cloudflare donnent des indications différentes sur l’accès gratuit à Vectorize ; je l’ai indiqué dans la comparaison.
- **Aide utilisée :** Codex m’a aidée à trouver les pages officielles et à préparer la comparaison. Les liens et la limite de cette comparaison sont indiqués dans le document.

### 2026-12-08 — Corpus complet et découpage aligné sur BM25 (Abdoulaye)
- **Corpus :** les 29 textes convertis reçus de Catherine sont placés dans `corpus/texte` (gardé en local) ; doublons retirés après comparaison du contenu (empreinte SHA-256).
- **Décision :** la version B passe à un chevauchement de 200 caractères (au lieu de 150), comme BM25, pour comparer les résultats avec le même découpage (1000 caractères). Modifié dans `n8n/workflow-indexation.json` et le README.
- **Vérification :** workflow réimporté et publié dans n8n ; la configuration exportée de n8n indique bien 1000 caractères et un chevauchement de 200.
- **Veille :** au redémarrage, Ollama est en version 0.40.21 (0.40.19 lors des essais du 2026-12-04) : mise à jour automatique. Conséquence : noter cette version avec les nouveaux résultats, puisque les deux séries d’essais n’ont pas exactement le même logiciel.
- **Prochaine étape :** réindexer les 29 documents, puis refaire les 3 répétitions des 25 questions. Les résultats du 2026-12-04 (4 documents, chevauchement de 150) restent comme essai préliminaire.
- **Aide d’un agent IA :** Claude Code a rangé le corpus, vérifié les doublons et modifié le workflow.

### 2026-12-08 — Trois répétitions de la version B sur les 29 documents (Abdoulaye)
- **Travail réalisé :** indexation des 29 documents (388 passages — 380 noté d’abord par erreur, corrigé le 2026-12-08 ; découpage 1000 / 200) puis 3 répétitions des 25 questions avec `n8n/tester-webhook.ps1`, lancées par Abdoulaye. Détail dans `resultats/version-b/repetitions-2026-12-08.md`.
- **Résultat :** test 1 = 12, 11, 11 / 15 ; test 2 = 5 / 5 ; test 3 = 4 / 5 à chaque répétition ; global 16, 15, 15 / 20. Document attendu au rang 1 pour 19 / 20 questions. Temps moyen 7,7 s à la première répétition.
- **Changements depuis le 2026-12-04 :** questions 04 et 20 maintenant correctes ; question 13 en échec (document attendu absent des 4 passages, réponse inventée) ; question 09 juste mais sans source aux répétitions 2 et 3. Trois conditions ont changé en même temps (corpus, chevauchement, version d’Ollama) : on ne peut pas attribuer ces changements à une seule cause.
- **Conséquence :** le test 2 ne couvre pas le cas de la question 13 (bon document non retrouvé) ; à signaler dans les limites du rapport.
- **Aide d’un agent IA :** Claude Code a proposé la correction des 75 réponses et calculé les temps ; Abdoulaye a lancé les essais.

### 2026-12-08 — Comparaison de BM25 avec n8n (Catherine)
- **Travail réalisé :** j’ai comparé les documents retrouvés par BM25 et par la version n8n avec les mêmes 25 questions.
- **Résultat :** le document attendu est dans les trois premiers résultats pour 20 questions sur 20 avec BM25 et 19 sur 20 avec n8n. Le bon document ne contient pas toujours le passage attendu.
- **Limite :** les deux outils donnent un nombre différent de passages ; il reste aussi à confirmer que les copies des 29 documents sont identiques.
- **Aide utilisée :** Codex m’a aidée à vérifier les tableaux et à préparer la comparaison.

### 2026-12-08 — Relecture de la version A et comparaison A / B (Abdoulaye)
- **Relecture :** PR n° 10 de Sèdrick relue et approuvée (code, bilan et CSV vérifiés), puis fusionnée.
- **Travail réalisé :** `comparaison-a-b.md` (PR n° 12) : versions A et B comparées avec `llama3.2:3b` sur les 25 questions et les 29 documents, question par question, à partir des CSV de la version A et des JSON de la version B.
- **Résultat :** version A 9/15, 4/5, 3/5 ; version B 11 à 12/15, 5/5, 4/5. La recherche est équivalente (bon document pour 19 questions sur 20 dans les deux versions ; la question 13 échoue dans les deux, donc la cause est `bge-m3`, pas l’outil). Les erreurs propres à la version A sont des refus à tort (01, 04, 07, 18).
- **Limite :** on ne conclut pas que n8n est meilleur que Python : nombre de passages (3 / 4), prompt, découpage, matériel (carte graphique / processeur) et critère de source diffèrent aussi.
- **Piste :** relancer la version A avec 4 passages pour vérifier l’hypothèse principale, en le présentant comme un essai complémentaire.
- **Copies du corpus :** les empreintes SHA-256 des 29 fichiers du poste d’Abdoulaye sont dans `resultats/empreintes-corpus.sha256`, pour vérifier que les trois postes ont les mêmes documents (les empreintes ne révèlent pas le contenu).
- **Aide d’un agent IA :** Claude Code a relu la PR, extrait les résultats par question et rédigé la comparaison à la demande d’Abdoulaye ; les chiffres de la version A restent à confirmer par Sèdrick.

### 2026-12-08 — Répétition complète de la démo de la version B (Abdoulaye)
- **Travail réalisé :** arrêt complet (n8n, Ollama, Docker Desktop), puis préparation comme le jour de la démo avec `n8n/preparer-demo.ps1`, et déroulement du scénario de `n8n/demo.md` dans le navigateur.
- **Problème :** Windows a refusé de lancer `.\n8n\preparer-demo.ps1` (exécution de scripts désactivée). **Solution :** `powershell -ExecutionPolicy Bypass -File .\n8n\preparer-demo.ps1`, qui autorise ce script pour une seule exécution sans changer les réglages du poste. Commande notée dans `demo.md`.
- **Mesures :** indexation des 29 documents en **122 s** ; mémoire (`ollama ps`) **2,6 Go** pour `llama3.2:3b` et **1,2 Go** pour `bge-m3`, soit **3,8 Go**, 100 % CPU ; première réponse en 11 à 14 s après le chargement des modèles. Ces mesures complètent le test 3 (`resultats/version-b/repetitions-2026-12-08.md`).
- **Correction :** l’historique des exécutions de n8n indique **388 passages** pour l’indexation du 2026-12-08, pas 380 (erreur de lecture). Corrigé dans le bilan, `demo.md` et ce journal ; les résultats ne changent pas.
- **Compréhension :** l’indexation n’a pas besoin d’être lancée à la main dans n8n : le script appelle le webhook `indexer-corpus` du workflow d’indexation (visible dans l’onglet *Executions* du workflow).
- **Aide d’un agent IA :** Claude Code a guidé la répétition, retrouvé le nombre de passages dans l’historique de n8n et mis à jour les documents ; la répétition a été faite par Abdoulaye.

### 2026-12-08 — Comparaison de BM25 avec la version Python (Catherine)
- **Travail réalisé :** j’ai comparé les documents retrouvés par BM25 avec les résultats de la version Python de Sèdrick, puis présenté les réponses obtenues par ses deux modèles.
- **Résultat :** le document attendu se trouve dans les trois premiers résultats pour 20 questions sur 20 avec BM25 et 19 sur 20 avec la version Python. J’ai distingué les documents retrouvés des passages exacts et des réponses rédigées.
- **Limite :** les deux outils utilisent la même fonction de découpage et le même nombre de passages, mais les copies des documents doivent encore être confirmées comme identiques.
- **Aide utilisée :** Codex m’a aidée à vérifier les tableaux et à préparer la comparaison.

### 2026-12-08 — Vérification du prix de Vectorize (Catherine)
- **Travail réalisé :** j’ai vérifié le guide de démarrage et les tarifs officiels de Vectorize, puis j’ai ajouté un petit exemple de calcul basé sur les 378 passages de notre essai BM25.
- **Résultat :** le guide et les tarifs de Vectorize indiquent des limites pour le forfait gratuit. Une page générale de Workers donne toutefois une indication contradictoire sur l’accès au service. L’estimation ne comprend pas les autres services et aucun essai Cloudflare n’a été effectué.
- **Aide utilisée :** Codex m’a aidée à trouver les pages et à vérifier le calcul.

### 2026-12-08 — Partie de Catherine dans le rapport (Catherine)
- **Travail réalisé :** j’ai résumé les comparaisons avec BM25 et Cloudflare et ajouté ma contribution au rapport.
- **Vérification :** j’ai repris les résultats des tableaux et indiqué les limites des comparaisons. Cloudflare n’a pas été testé.
- **Aide utilisée :** Codex m’a aidée à préparer le texte à partir des documents du projet.
- **Suite :** faire relire ma partie ; les autres membres complèteront leurs sections et nous discuterons de la recommandation en équipe.

### 2026-12-08 — Recommandation et démo : décisions d’équipe
- **Recommandation :** adoption sous conditions d’une RAG locale ; modèles recommandés : ceux de la version B, qui a obtenu les meilleurs résultats (`bge-m3` et `llama3.2:3b`) ; poste d’au moins **16 Go** de mémoire vive (estimation : 3,8 Go pour les modèles, Docker et n8n, Windows et un navigateur ; non vérifiée sur un poste de 16 Go). Inscrit dans la section 7 du rapport.
- **Réserve notée :** `qwen2.5:7b` refuse mieux dans la version A (5 / 5) mais n’a pas été essayé dans la version B.
- **Démo :** l’échec montré en direct est celui de la **question 07 de la version A** (refus à tort, présenté par Sèdrick). La question 13 (réponse inventée dans la version B) n’est pas montrée : elle est documentée dans le rapport et les résultats, et préparée en réponse si un enseignant la demande (`n8n/demo.md`).
- **Pourquoi :** tenir dans les 10 minutes de la démo d’équipe avec un seul échec réel.
- **Aide d’un agent IA :** Claude Code a reporté les décisions dans le rapport, `demo.md` et ce journal, et proposé la justification de la mémoire minimale.

### 2026-12-08 — Scénario de démo de la version A et vérification de la comparaison A / B (Sèdrick)
- **Travail réalisé :** écriture de `demo-version-a.md` (préparation, déroulement de 3 à 4 minutes, résultats, questions possibles, plan B avec les captures de `resultats/version-a/captures/`) ; vérification des chiffres de la version A dans `comparaison-a-b.md` (9/9/9, 4/4/4, 3/3/3, temps de 0,59 à 0,85 s, questions ratées) avec les CSV `llama-1.csv` à `llama-3.csv`.
- **Problèmes rencontrés pendant la version A :** conflits entre plusieurs versions de Python installées sur le poste ; un écran bleu (BSOD) pendant un des tests avec les modèles, lié à un problème de mémoire vive du poste. Ajoutés à `comparaison-a-b.md` (ils n’y figuraient pas).
- **Décision :** l’essai complémentaire de la version A avec k = 4 sera fait s’il reste du temps ; il sera présenté comme un essai fait après les résultats, pas comme le résultat officiel, et ne change pas le bilan du 2026-12-08.
- **À faire :** répéter la démo sur le poste (serveur ChromaDB, modèles chargés) — fait ; ouvrir la pull request de la branche `version-a` — fait (PR n° 21, fusionnée).
- **Aide d’un agent IA :** Claude Code a rédigé le scénario et recoupé les chiffres avec les CSV ; les réponses sur le poste (Python, mémoire, carte graphique) viennent de Sèdrick.

### 2026-12-08 — Rapport complété et `remise.md` (Sèdrick)
- **Travail réalisé :** dans `rapport.md`, parties de Sèdrick remplies (veille du poste de la version A, matériel, difficultés de la version A, résumé de la comparaison des modèles, usage de Claude Code, contributions) ; bandeau « Brouillon » retiré. Création de `remise.md` (équipe, lien du dépôt, tag `projet3-final`, accès de l’enseignant). Le README mentionne le tag et liste `rapport.md` et `remise.md`.
- **Décisions de l’équipe (recommandation) :** adoption sous conditions validée ; poste d’au moins 16 Go de mémoire ; `bge-m3` et `llama3.2:3b` (configuration de la version B) ; `qwen2.5:7b` pourrait être essayé sur un poste qui a plus de mémoire, mais il n’a pas été testé dans la version B (section 7 du rapport).
- **Vérification :** les empreintes SHA-256 des 29 fichiers de `corpus/texte` du poste de Sèdrick sont identiques à `resultats/empreintes-corpus.sha256` : les deux postes ont la même copie du corpus. Enseignant (`Nic365`) confirmé comme collaborateur du dépôt.
- **Aide d’un agent IA :** Claude Code a rédigé les passages et relevé le matériel du poste ; décisions et informations sur les difficultés fournies par Sèdrick.

### 2026-12-08 — Vérification de la remise selon l’énoncé (Sèdrick)
- **Travail réalisé :** relecture du rapport, du README, du journal, de `remise.md` et des résultats de la version A par rapport à la section « Remise finale » de l’énoncé.
- **Corrections :** deux tableaux du rapport réparés (veille et comparaisons) ; preuves de la version A rendues cliquables ; dates du 9 décembre ramenées au 8 (dates des commits) ; traces d’agent IA de la version A complétées (objectif, correction) ; condition 3 de la recommandation nuancée (l’effet du nombre de passages n’a pas été isolé par un essai) ; prérequis ajoutés au README ; mentions périmées retirées du README et du journal.
- **Vérification :** scores de la version A recalculés à partir des 6 CSV (`llama3.2:3b` 9/15, 4/5, 3/5 ; `qwen2.5:7b` 10/15, 5/5, 3/5 ; bon document pour 19/20 ; temps maximal au test 3 de 0,83 s et 1,10 s) : identiques au bilan et au rapport.
- **Aide d’un agent IA :** objectif : comparer le dépôt aux attentes de l’énoncé ; apport retenu : liste des écarts et corrections ci-dessus ; vérification : chiffres recalculés à partir des CSV ; dates, répétition de la démo et corrections des jugements confirmées par Sèdrick.
- **Prochaine étape :** fusionner la branche `remise` dans `main` (PR relue par un autre membre), puis poser le tag `projet3-final`.

## Contributions par membre

- **Sèdrick Zahn :** première version de la proposition (besoin, technologie, tests) ; relecture du script de conversion et des questions ; intégration des PR n° 3, 4, 12, 14, 15, 16, 20 et 21 dans `main` ; version A : installation (Ollama, ChromaDB, Python), scripts `indexer.py`, `repondre.py` et `tester_version_a.py`, tests 1 à 3 avec `llama3.2:3b` et `qwen2.5:7b` (3 répétitions chacun), correction des réponses, comparaison des deux modèles (`resultats/version-a/bilan-version-a.md`), seuil de temps du test 3, vérification des chiffres de la version A dans la comparaison A / B, scénario et répétition de la démo (`demo-version-a.md`) ; parties du rapport (veille et matériel du poste A, difficultés de la version A, comparaison des modèles) et `remise.md` ; vérification de la remise selon l’énoncé.
- **Abdoulaye Dembele :** adaptation de la proposition pour trois membres, version n8n, veille, création du dépôt GitHub et gestion des accès ; version B : installation du poste d’essai (limite de Docker, Ollama, `bge-m3`, `llama3.2:3b`, n8n), workflows d’indexation, de formulaire et de webhook, essais sur les 25 questions (3 répétitions sur 4 puis sur 29 documents), mesures de temps et de mémoire, préparation et répétition de la démo ; relecture de la version A et comparaison A / B.
- **Catherine Guilene Ngo Ebga :** révision de la proposition ; préparation du corpus, des questions et du script de conversion ; recherche BM25 et essais sur les 25 questions ; script de tests de la version B (`tester_assistant.py`) ; comparaisons de BM25 avec n8n et avec la version Python ; comparaison documentaire avec Cloudflare et vérification du prix de Vectorize ; résumés des comparaisons et contribution dans le rapport.
