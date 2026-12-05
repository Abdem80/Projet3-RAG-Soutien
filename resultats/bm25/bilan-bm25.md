# Résultats BM25 — 3 décembre 2026

J’ai testé BM25 avec les 25 questions de notre projet. J’ai utilisé les 29 documents du corpus, qui ont été découpés en 378 passages. Pour chaque question, j’ai regardé les trois premiers passages proposés par BM25.

- Pour les 15 questions normales, le passage attendu se trouve dans les trois premiers résultats chaque fois.
- Pour les 5 questions reformulées, le passage attendu se trouve dans les trois premiers résultats 4 fois sur 5.
- Pour les 5 questions sans réponse dans le corpus, BM25 a quand même proposé des passages. Il ne rédige pas de réponse et ne dit pas que l’information est absente.

Pour la question 16, BM25 a trouvé le bon rapport, mais les trois passages ne donnent pas clairement le nom `notes-data` attendu. Un des passages mentionne plutôt le nom Docker `notes-api_notes-data`.

J’ai fait un essai en découpant les documents en passages de 1 000 caractères, avec 200 caractères en commun entre deux passages. Avant de comparer ces résultats avec la RAG, nous devrons vérifier comment ses documents sont découpés.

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
