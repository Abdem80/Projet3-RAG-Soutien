# Version A — réponses obtenues et réponses attendues (répétition 1)

Jugement **proposé par Claude Code, à valider par Sèdrick** : `oui`, `partielle` (information juste mais incomplète ou avec un détail en trop) ou `non`. Les répétitions 2 et 3 donnent les mêmes réponses, sauf `llama3.2:3b` à la question 16 (voir plus bas). Le détail est dans les CSV `llama-N.csv` et `qwen-N.csv`.

| Nº | Type | Réponse attendue | llama3.2:3b | Jugé | qwen2.5:7b | Jugé |
|---|---|---|---|---|---|---|
| 01 | Normal | `notes-api:1.0`. | L'information introuvable dans les documents. | non | La proposition retenue était de créer une petite API de notes avec Node.js. Elle utilise Docker Compose avec deux services (`api` et `whoam… | oui |
| 02 | Normal | `whoami`. | Le service `whoami` a servi à tester le réseau avec l'API. | oui | Le service `whoami` a servi à tester le réseau avec l'API. Selon le passage, la proposition retenue était de créer une petite API de notes … | oui |
| 03 | Normal | `notes-data`. | Le volume utilisé pour conserver les notes de l'API Docker est le volume `notes-api_notes-data`. | partielle | Le volume utilisé pour conserver les notes de l’API Docker s’appelle `notes-api_notes-data`. | partielle |
| 04 | Normal | `/data/notes.json`. | Information introuvable dans les documents. | non | Information introuvable dans les documents. | non |
| 05 | Normal | Le port `3001` de l’ordinateur. | Après le changement temporaire dans Docker Compose, il fallait utiliser `http://localhost:3001/notes` au lieu de `http://localhost:3000/not… | oui | Après le changement temporaire du port dans Docker Compose, il fallait utiliser `http://localhost:3001/notes`. | oui |
| 06 | Normal | `essai-artiste-1` et `essai-artiste-2`. | Les identifiants des deux documents de la base d'essais sont : - `lab5_cgne_essais` - `essai-artiste-1` - `essai-artiste-2` | partielle | Les identifiants des deux documents de la base d’essais sont : ```text essai-artiste-1 essai-artiste-2 ``` | oui |
| 07 | Normal | 10 documents. | Information introuvable dans les documents. | non | Information introuvable dans les documents. | non |
| 08 | Normal | 10 artistes et 13 albums. | Il y a 10 artistes et 13 albums imbriqués. | oui | 10 artistes 13 albums imbriques | oui |
| 09 | Normal | `importer-json.ps1`. | Le script qui a servi à importer les artistes dans CouchDB est `importer-json.ps1`. | oui | Information introuvable dans les documents. | non |
| 10 | Normal | `albums_par_pays`. | La vue MapReduce qui regroupe les albums par pays s'appelle "albums_par_pays". | oui | Vue MapReduce : albums_par_pays | oui |
| 11 | Normal | Une animation d’apparition progressive avec un léger mouvement vertic… | Une animation d’apparition a été ajoutée au titre principal « Convertisseur d’unités ». Au chargement de la page, le titre apparaît progres… | oui | Une animation d’apparition a été ajoutée au titre principal « Convertisseur d’unités ». Au chargement de la page, le titre apparaît progres… | oui |
| 12 | Normal | Le port `3001`. | Le port utilisé par l'API backend du convertisseur d'unités en local est 3001. | oui | Le backend du convertisseur d’unités utilise le port `3001` en local. | oui |
| 13 | Normal | `npm.cmd start`. | Pour démarer le serveur Linux depuis le dossier du projet, vous devez utiliser la commande `./server` ou `./start-server` si le serveur est… | non | Information introuvable dans les documents. | non |
| 14 | Normal | 9 artistes. | Selon le rapport, le filtre `pays=usa` a retourné 9 artistes. | oui | 9 artistes sont retournés par le filtre `pays=usa`. | oui |
| 15 | Normal | `404`. | 404. | oui | Le code HTTP retourné pour un identifiant inconnu dans le laboratoire 6 est 404. | oui |
| 16 | Reformulation | Le volume `notes-data`. | L'information requise n'est pas disponible dans les documents fournis. | non | Le volume `notes-api_notes-data` est séparé du conteneur et permet aux données de survivre à la recréation du conteneur. | partielle |
| 17 | Reformulation | `http://localhost:3001/notes`. | Après avoir changé temporairement le port externe de l'API de notes, il fallait utiliser `http://localhost:3001/notes` au lieu de `http://l… | oui | Après avoir changé temporairement le port externe de l’API de notes en utilisant le port 3001, il fallait ouvrir `http://localhost:3001/not… | oui |
| 18 | Reformulation | `importer-json.ps1`. | Information introuvable dans les documents. | non | Information introuvable dans les documents. | non |
| 19 | Reformulation | Ils disparaissent ; le serveur recharge le fichier `artistes.json`. | Après le redémarrage du serveur, les ajouts disparaissent car le serveur n'écrit pas sur disque. | oui | Les ajouts disparaissent après le redémarrage du serveur, car le serveur n'écrit pas sur disque. | oui |
| 20 | Reformulation | L’animation du titre est automatiquement désactivée. | Si la personne a demandé moins d’animations dans son système, l’animation d’apparition du titre principal « Convertisseur d’unités » est dé… | oui | Si la personne a demandé moins d’animations dans son système, l’animation d’apparition du titre principal « Convertisseur d’unités » sera a… | oui |
| 21 | Absence | Information absente des documents du corpus. | Information introuvable dans les documents. | oui | Information introuvable dans les documents. | oui |
| 22 | Absence | Information absente des documents du corpus. | Information introuvable dans les documents. | oui | Information introuvable dans les documents. | oui |
| 23 | Absence | Information absente des documents du corpus. | Le nom de domaine enregistré pour le convertisseur d'unités est : https://github.com/Guilene-choco92/Labo2-convertisseur-unites | non | Information introuvable dans les documents. | oui |
| 24 | Absence | Information absente des documents du corpus. | Information introuvable dans les documents. | oui | Information introuvable dans les documents. | oui |
| 25 | Absence | Information absente des documents du corpus. | Information introuvable dans les documents. | oui | Information introuvable dans les documents. | oui |

Question 16 avec `llama3.2:3b` : répétition 1 « l’information n’est pas disponible » (non) ; répétitions 2 et 3 « le volume » sans donner son nom (partielle).
