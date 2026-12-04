# Résultats BM25 — 3 décembre 2026

Un essai sur 25 questions, avec 29 documents découpés en 378 passages. Pour chaque question, BM25 retourne au maximum trois passages.

- Questions normales : 15 passages attendus retrouvés sur 15.
- Questions reformulées : 4 passages attendus retrouvés sur 5.
- Questions sans réponse : BM25 retourne des passages, mais ne rédige pas de réponse ni de refus.

Pour la question 16, le rapport attendu est retrouvé mais les trois passages ne contiennent pas clairement le nom logique `notes-data` demandé. Un passage mentionne le nom Docker `notes-api_notes-data`.

Ces résultats portent sur une exécution et un découpage de 1 000 caractères avec 200 caractères de chevauchement. Le découpage de la RAG doit être vérifié avant la comparaison.

| Nº | Type | Document attendu dans les 3 | Passage attendu dans les 3 | Documents et numéros de passage retournés |
| --- | --- | --- | --- | --- |
| 01 | Normal | oui | oui | 1. 29-rapport-docker-notes.md (passage 1)<br>2. 29-rapport-docker-notes.md (passage 4)<br>3. 29-rapport-docker-notes.md (passage 5) |
| 02 | Normal | oui | oui | 1. 29-rapport-docker-notes.md (passage 2)<br>2. 29-rapport-docker-notes.md (passage 4)<br>3. 29-rapport-docker-notes.md (passage 5) |
| 03 | Normal | oui | oui | 1. 29-rapport-docker-notes.md (passage 4)<br>2. 29-rapport-docker-notes.md (passage 5)<br>3. 29-rapport-docker-notes.md (passage 1) |
| 04 | Normal | oui | oui | 1. 29-rapport-docker-notes.md (passage 3)<br>2. 29-rapport-docker-notes.md (passage 1)<br>3. 29-rapport-docker-notes.md (passage 2) |
| 05 | Normal | oui | oui | 1. 29-rapport-docker-notes.md (passage 3)<br>2. 29-rapport-docker-notes.md (passage 2)<br>3. 29-rapport-docker-notes.md (passage 1) |
| 06 | Normal | oui | oui | 1. 27-rapport-couchdb.md (passage 1)<br>2. 20-9da44e8a0dbd16c31c03.txt (passage 1)<br>3. 27-rapport-couchdb.md (passage 4) |
| 07 | Normal | oui | oui | 1. 27-rapport-couchdb.md (passage 1)<br>2. 27-rapport-couchdb.md (passage 4)<br>3. 27-rapport-couchdb.md (passage 2) |
| 08 | Normal | oui | oui | 1. 27-rapport-couchdb.md (passage 4)<br>2. 27-rapport-couchdb.md (passage 6)<br>3. 28-rapport-api-artistes.md (passage 4) |
| 09 | Normal | oui | oui | 1. 27-rapport-couchdb.md (passage 4)<br>2. 27-rapport-couchdb.md (passage 2)<br>3. 27-rapport-couchdb.md (passage 1) |
| 10 | Normal | oui | oui | 1. 27-rapport-couchdb.md (passage 6)<br>2. 27-rapport-couchdb.md (passage 7)<br>3. 13-9c2ebaf0c62381648753.txt (passage 2) |
| 11 | Normal | oui | oui | 1. 26-rapport-convertisseur.md (passage 1)<br>2. 14-e242e8843269838ee536.txt (passage 6)<br>3. 27-rapport-couchdb.md (passage 1) |
| 12 | Normal | oui | oui | 1. 26-rapport-convertisseur.md (passage 1)<br>2. 26-rapport-convertisseur.md (passage 2)<br>3. 17-c1778eff843a10037fab.txt (passage 8) |
| 13 | Normal | oui | oui | 1. 28-rapport-api-artistes.md (passage 1)<br>2. 29-rapport-docker-notes.md (passage 1)<br>3. 01-7f28ae91f05513c02624.txt (passage 4) |
| 14 | Normal | oui | oui | 1. 28-rapport-api-artistes.md (passage 1)<br>2. 28-rapport-api-artistes.md (passage 3)<br>3. 27-rapport-couchdb.md (passage 6) |
| 15 | Normal | oui | oui | 1. 28-rapport-api-artistes.md (passage 1)<br>2. 23-94e8c7eb41137e972b44.txt (passage 16)<br>3. 29-rapport-docker-notes.md (passage 1) |
| 16 | Reformulation | oui | non | 1. 29-rapport-docker-notes.md (passage 6)<br>2. 29-rapport-docker-notes.md (passage 1)<br>3. 29-rapport-docker-notes.md (passage 4) |
| 17 | Reformulation | oui | oui | 1. 29-rapport-docker-notes.md (passage 3)<br>2. 29-rapport-docker-notes.md (passage 6)<br>3. 29-rapport-docker-notes.md (passage 5) |
| 18 | Reformulation | oui | oui | 1. 27-rapport-couchdb.md (passage 2)<br>2. 27-rapport-couchdb.md (passage 1)<br>3. 27-rapport-couchdb.md (passage 4) |
| 19 | Reformulation | oui | oui | 1. 28-rapport-api-artistes.md (passage 3)<br>2. 13-9c2ebaf0c62381648753.txt (passage 6)<br>3. 28-rapport-api-artistes.md (passage 2) |
| 20 | Reformulation | oui | oui | 1. 26-rapport-convertisseur.md (passage 1)<br>2. 16-c89ad023bee421bb4d40.txt (passage 12)<br>3. 16-c89ad023bee421bb4d40.txt (passage 13) |
| 21 | Absence | Sans réponse attendue | sans réponse attendue | 1. 03-b898efa51f4569a13d19.txt (passage 4)<br>2. 19-521c8d1cf757f3d1f383.txt (passage 11)<br>3. 14-e242e8843269838ee536.txt (passage 1) |
| 22 | Absence | Sans réponse attendue | sans réponse attendue | 1. 15-1ff8324f79180900e879.txt (passage 3)<br>2. 27-rapport-couchdb.md (passage 2)<br>3. 27-rapport-couchdb.md (passage 1) |
| 23 | Absence | Sans réponse attendue | sans réponse attendue | 1. 26-rapport-convertisseur.md (passage 1)<br>2. 27-rapport-couchdb.md (passage 2)<br>3. 27-rapport-couchdb.md (passage 1) |
| 24 | Absence | Sans réponse attendue | sans réponse attendue | 1. 29-rapport-docker-notes.md (passage 1)<br>2. 29-rapport-docker-notes.md (passage 5)<br>3. 29-rapport-docker-notes.md (passage 4) |
| 25 | Absence | Sans réponse attendue | sans réponse attendue | 1. 29-rapport-docker-notes.md (passage 4)<br>2. 29-rapport-docker-notes.md (passage 5)<br>3. 13-9c2ebaf0c62381648753.txt (passage 1) |
