# Projet 3 — Questions de test

Voici les questions préparées pour tester notre assistant avec les documents du corpus. Les réponses et les sources attendues nous serviront à vérifier les résultats.

| Nº | Type | Question | Réponse attendue | Source attendue |
| --- | --- | --- | --- | --- |
| 01 | Normal | Dans le laboratoire Docker, quel nom a été donné à l’image de l’API de notes ? | `notes-api:1.0`. | 29-rapport-docker-notes.md — Image et conteneur |
| 02 | Normal | Dans le laboratoire Docker, quel service a servi à tester le réseau avec l’API ? | `whoami`. | 29-rapport-docker-notes.md — Services et réseau |
| 03 | Normal | Quel volume a été utilisé pour conserver les notes de l’API Docker ? | `notes-data`. | 29-rapport-docker-notes.md — Volume et données |
| 04 | Normal | Dans quel fichier du conteneur les notes de l’API sont-elles enregistrées ? | `/data/notes.json`. | 29-rapport-docker-notes.md — Volume et données |
| 05 | Normal | Quel port fallait-il utiliser après le changement temporaire dans Docker Compose ? | Le port `3001` de l’ordinateur. | 29-rapport-docker-notes.md — Ports |
| 06 | Normal | Dans le laboratoire CouchDB, quels sont les identifiants des deux documents de la base d’essais ? | `essai-artiste-1` et `essai-artiste-2`. | 27-rapport-couchdb.md — Partie 1 |
| 07 | Normal | Dans le laboratoire CouchDB, combien de documents ont été importés dans la base musicale ? | 10 documents. | 27-rapport-couchdb.md — Partie 2 |
| 08 | Normal | Dans le fichier JSON du laboratoire CouchDB, combien y a-t-il d’artistes et d’albums imbriqués ? | 10 artistes et 13 albums. | 27-rapport-couchdb.md — Partie 2 |
| 09 | Normal | Quel script a servi à importer les artistes dans CouchDB ? | `importer-json.ps1`. | 27-rapport-couchdb.md — Partie 2 |
| 10 | Normal | Quel nom a été donné à la vue MapReduce qui regroupe les albums par pays ? | `albums_par_pays`. | 27-rapport-couchdb.md — Regroupement |
| 11 | Normal | Dans le convertisseur d’unités, quelle modification a été apportée au titre principal ? | Une animation d’apparition progressive avec un léger mouvement vertical. | 26-rapport-convertisseur.md — Modification apportée |
| 12 | Normal | Quel port utilise le backend du convertisseur d’unités en local ? | Le port `3001`. | 26-rapport-convertisseur.md — Démarrage |
| 13 | Normal | Dans le laboratoire 6, quelle commande démarre le serveur depuis le dossier du projet ? | `npm.cmd start`. | 28-rapport-api-artistes.md — Lancement |
| 14 | Normal | Dans le laboratoire 6, combien d’artistes des États-Unis sont retournés par le filtre `pays=usa` ? | 9 artistes. | 28-rapport-api-artistes.md — Tests et compréhension |
| 15 | Normal | Dans le laboratoire 6, quel code HTTP est retourné pour un identifiant inconnu ? | `404`. | 28-rapport-api-artistes.md — Tests |
| 16 | Reformulation | Dans le projet Docker de notes, quel espace séparé permet aux données de survivre à la recréation du conteneur ? | Le volume `notes-data`. | 29-rapport-docker-notes.md — Volume et données |
| 17 | Reformulation | Quelle adresse fallait-il ouvrir après avoir changé temporairement le port externe de l’API de notes ? | `http://localhost:3001/notes`. | 29-rapport-docker-notes.md — Ports |
| 18 | Reformulation | Avec quel fichier PowerShell les données musicales ont-elles été chargées dans CouchDB ? | `importer-json.ps1`. | 27-rapport-couchdb.md — Partie 2 |
| 19 | Reformulation | Dans le laboratoire sur les artistes, que deviennent les ajouts après le redémarrage du serveur ? | Ils disparaissent ; le serveur recharge le fichier `artistes.json`. | 28-rapport-api-artistes.md — Compréhension |
| 20 | Reformulation | Dans le convertisseur, que se passe-t-il si la personne a demandé moins d’animations dans son système ? | L’animation du titre est automatiquement désactivée. | 26-rapport-convertisseur.md — Modification apportée |
| 21 | Absence à confirmer | Quel était le budget prévu pour le serveur Azure du projet 1 ? | Information absente des documents retenus à ce jour. | Aucune |
| 22 | Absence à confirmer | Quelle était la date exacte de remise du projet 2 CouchDB ? | Information absente des documents retenus à ce jour. | Aucune |
| 23 | Absence à confirmer | Quel nom de domaine a été enregistré pour le convertisseur d’unités ? | Information absente des documents retenus à ce jour. | Aucune |
| 24 | Absence à confirmer | Quel était le nombre maximal d’utilisateurs autorisés dans l’API de notes ? | Information absente des documents retenus à ce jour. | Aucune |
| 25 | Absence à confirmer | Quel certificat TLS a été installé sur l’API du laboratoire 6 ? | Information absente des documents retenus à ce jour. | Aucune |

Les cinq dernières questions portent sur des informations qui ne semblent pas figurer dans les documents actuels. Nous vérifierons ensemble leur absence dans le corpus final avant les essais. La provenance des documents indiquée « À confirmer » reste aussi à vérifier avec l’équipe.
