# Démonstration — version B (n8n)

Durée visée : 3 minutes environ (la démo d’équipe dure 10 minutes au total ; l’échec réel est montré dans la partie de Sèdrick ; la partie 4 peut être retirée si le temps manque).
Présentée par Abdoulaye.

## Avant la démo (10 minutes avant)

1. Fermer les logiciels lourds (Visual Studio, onglets inutiles).
2. Vérifier que Docker Desktop et Ollama sont ouverts.
3. Dans PowerShell, depuis le dossier du projet :

   ```powershell
   powershell -ExecutionPolicy Bypass -File .\n8n\preparer-demo.ps1
   ```

   (Windows bloque `.\n8n\preparer-demo.ps1` lancé directement : l’option `-ExecutionPolicy Bypass` autorise ce script pour cette exécution seulement, sans changer les réglages du poste.)

   Le script démarre n8n si besoin, réindexe les 29 documents (environ 2 minutes : 122 s à la répétition du 2026-12-08) et charge les modèles en mémoire. Il doit afficher « 29 document(s), 388 passage(s) » puis finir par « Prêt ».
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

### 6. Un échec réel : pas dans cette partie

**Décision d’équipe (2026-12-08) :** l’échec montré pendant la démo est celui de la **question 07 de la version A** (refus à tort), présenté par Sèdrick (`demo-version-a.md`). La question 13 n’est pas montrée en direct : elle est documentée dans le rapport (sections 5 et 7) et dans `resultats/version-b/repetitions-2026-12-08.md`.

Si un enseignant pose une question sur la question 13 :
> Dans le laboratoire 6, quelle commande démarre le serveur depuis le dossier du projet ?

Attendu dans le corrigé : `npm.cmd start`. Obtenu : une commande inventée (`./server`) avec une source invalide (« [3] »).
Répondre : « Le bon rapport n’est pas dans les 4 passages retrouvés : des notes de cours sur les serveurs lui ressemblent davantage. Le petit modèle invente alors au lieu de dire qu’il ne sait pas. La version A échoue aussi à la recherche pour cette question : la cause est la recherche par le sens avec `bge-m3`, pas n8n. BM25, lui, retrouve ce document. »

### 7. Résultats mesurés (30 s)
- 29 documents (388 passages), 25 questions × 3 répétitions : **11 à 12/15** questions normales, **5/5** sans réponse, **4/5** reformulations, soit **15 à 16/20** (objectif : 16/20).
- Le bon document est en 1ʳᵉ position pour 19 questions sur 20 ; environ 8 s par réponse sur le processeur ; 3,8 Go de mémoire pour les deux modèles.
- Détail : `resultats/version-b/repetitions-2026-12-08.md` (essai sur 4 documents : `repetitions-2026-12-04.md`).
- Recommandation de l’équipe : **adoption sous conditions**, avec `bge-m3` et `llama3.2:3b` (la configuration de cette version), sur un poste d’au moins 16 Go de mémoire, en vérifiant toujours la source citée.

## Questions possibles et réponses

- **« Pourquoi pas seulement ChatGPT ? »** Il ne connaît pas nos documents et nos documents ne quittent pas l’ordinateur.
- **« Pourquoi n8n plutôt que Python ? »** Formulaire et webhook sans écrire de serveur ; mais moins de contrôle fin et des contraintes (formulaire et webhook dans deux workflows séparés). La comparaison A/B chiffrée sera dans le rapport.
- **« Que se passe-t-il si n8n redémarre ? »** La mémoire intégrée (Simple Vector Store) se vide : il faut réindexer (environ 2 minutes pour les 29 documents, lancées par `preparer-demo.ps1` grâce au webhook du workflow d’indexation). C’est la solution de repli prévue dans la proposition ; ChromaDB serait persistante et partagée avec la version A.
- **« Le modèle peut-il quand même se tromper ? »** Oui : 4 ou 5 erreurs sur 20. Le plus souvent, il choisit la mauvaise information dans un bon passage (03, 06, 16). Une fois (13), le bon document n’est pas retrouvé et il invente. Il n’a rien inventé sur les 5 questions sans réponse.
- **« Qu’est-ce que vos essais ne prouvent pas ? »** 25 questions, c’est peu (une question = 5 points de pourcentage) ; trois conditions ont changé entre les deux séries d’essais ; la mémoire a été mesurée une seule fois, après les essais (3,8 Go) ; la version B n’a pas été essayée avec un modèle plus gros (la version A l’a fait avec `qwen2.5:7b`).

## Remarque : apostrophes

Les questions du jeu utilisent l’apostrophe typographique (’). En tapant une apostrophe droite (') pour la question 24, le modèle a répondu « Il n’est pas possible de déterminer… » avec une source au lieu de « Information introuvable dans les documents. » : il n’invente pas, mais la formulation change. C’est pourquoi on copie-colle les questions de la démo. À noter dans les limites du rapport (sensibilité du petit modèle à de petites variations de la question).

## Plan B

- Si n8n ou Ollama ne répond pas : relancer `powershell -ExecutionPolicy Bypass -File .\n8n\preparer-demo.ps1`.
- Si rien ne fonctionne : montrer les captures de `resultats/version-b/captures/` et les résultats enregistrés de `resultats/version-b/`, en **annonçant que ce sont des résultats enregistrés** (exigé par l’énoncé).

Pas de vidéo de secours : décision du 2026-12-06, elle n’est pas exigée par l’énoncé et les preuves locales ci-dessus suffisent.
