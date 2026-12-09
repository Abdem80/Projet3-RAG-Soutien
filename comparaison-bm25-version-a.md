# Comparaison de BM25 avec la version Python

**Date : 8 décembre 2026**

J’ai comparé mon essai BM25 avec les résultats obtenus par Sèdrick pour la version Python de notre assistant. Nous avons utilisé les 25 questions et chacun indique avoir utilisé les 29 documents du corpus.

## Recherche des documents

Pour cette partie, j’ai vérifié si le **document attendu** se trouvait parmi les trois premiers passages. Je compare ici les documents retrouvés ; cela ne veut pas forcément dire que le passage exact contient la réponse.

| Questions | BM25 | Version Python |
| --- | --- | --- |
| 15 questions normales | 15 documents sur 15 | 14 documents sur 15 |
| 5 questions reformulées | 5 documents sur 5 | 5 documents sur 5 |
| Total | **20 sur 20** | **19 sur 20** |

Pour la question 13, BM25 a retrouvé le document attendu parmi les trois premiers résultats, mais la version Python ne l’a pas retrouvé. Les résultats de recherche de la version Python sont les mêmes dans les six tableaux consultés : trois répétitions avec chaque modèle.

Trouver le bon document ne garantit pas que le bon passage est retrouvé. Pour la question 16, BM25 a trouvé le rapport attendu, mais pas un passage qui donne clairement le nom `notes-data`. Si je compte les **passages attendus** pour BM25, le résultat est de 15 sur 15 pour les questions normales et de 4 sur 5 pour les questions reformulées. La version Python a été évaluée au niveau des documents, donc je ne peux pas comparer les deux résultats pour les passages exacts.

## Réponses de la version Python

BM25 retrouve des passages, mais ne rédige pas de réponse. La version Python utilise les passages retrouvés pour répondre avec un modèle. Sèdrick a vérifié les réponses selon les critères de son bilan. Voici ses résultats en comptant uniquement les réponses jugées complètement correctes :

| Test | `llama3.2:3b` | `qwen2.5:7b` |
| --- | --- | --- |
| 15 questions normales | 9 sur 15 | 10 sur 15 |
| 5 questions sans réponse | 4 sur 5 | 5 sur 5 |
| 5 questions reformulées | 3 sur 5 | 3 sur 5 |

Les mêmes résultats ont été obtenus aux trois répétitions en calcul strict. Une réponse partielle n’est pas comptée comme complètement correcte dans ce tableau.

Pour la question 23, qui ne possède pas de réponse dans le corpus, `llama3.2:3b` a donné une réponse incorrecte. `qwen2.5:7b` a plutôt indiqué que l’information était introuvable. BM25, de son côté, propose des passages pour les questions sans réponse : il ne rédige pas de refus.

## Limites

La version Python utilise la même fonction de découpage que BM25 : des passages de 1 000 caractères avec un chevauchement de 200 caractères. Les deux bilans indiquent 29 documents et 378 passages. Il reste toutefois à confirmer que les copies des documents utilisées sur les deux ordinateurs sont identiques.

BM25 a été exécuté une fois et la version Python trois fois par modèle. Les questions sont aussi peu nombreuses. Ces résultats ne permettent donc pas de dire qu’une méthode est toujours meilleure. La version Python fait plus que rechercher : elle doit aussi rédiger une réponse à partir des passages.

Sources : [résultats BM25](resultats/bm25/bilan-bm25.md) et [bilan des essais de la version Python](resultats/version-a/bilan-version-a.md).
