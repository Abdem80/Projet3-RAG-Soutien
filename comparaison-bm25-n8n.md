# Comparaison de BM25 avec la version n8n

**Date : 8 décembre 2026**

Dans cette partie, je compare mon essai BM25 avec les essais faits par Abdoulaye sur sa version n8n. Nous avons utilisé les mêmes 25 questions et chacun indique avoir utilisé les 29 documents du corpus.

## Recherche des documents

J’ai regardé si le document attendu se trouvait parmi les trois premiers résultats. C’est la même chose que j’ai vérifiée pour les deux recherches : ici, je compare le **document**, pas encore le passage exact.

| Questions | BM25 | Version n8n |
| --- | --- | --- |
| 15 questions normales | 15 documents attendus sur 15 | 14 documents attendus sur 15 |
| 5 questions reformulées | 5 documents attendus sur 5 | 5 documents attendus sur 5 |
| Total | **20 sur 20** | **19 sur 20** |

Pour la question 13, BM25 a retrouvé le document attendu dans les trois premiers résultats, tandis que la version n8n ne l’a pas retrouvé parmi les quatre passages envoyés au modèle. Ces résultats proviennent d’un essai BM25 et de trois répétitions n8n. Pour la recherche des documents, les trois répétitions n8n ont donné les mêmes résultats.

## Bon document ou bon passage ?

Trouver le bon document ne veut pas toujours dire que le bon passage est retrouvé. Par exemple, pour la question 16, BM25 a retrouvé le bon rapport, mais pas le passage qui indique clairement le nom `notes-data` attendu. Si je regarde le passage attendu plutôt que le document, BM25 obtient **15 sur 15** pour les questions normales et **4 sur 5** pour les questions reformulées.

Les résultats n8n consultés indiquent le nom et le rang des documents, mais ne permettent pas ici de vérifier de la même façon le passage exact pour chaque question. Il faut faire cette vérification avant de comparer les deux méthodes sur ce critère.

## Réponses et questions sans réponse

BM25 sert à retrouver des passages : il ne rédige pas de réponse. La version n8n utilise les passages trouvés pour produire une réponse avec un modèle.

Dans les trois répétitions d’Abdoulaye, la version n8n a donné une réponse correcte et la bonne source pour **15 ou 16 questions sur 20**, selon la répétition. Pour les **5 questions sans réponse**, elle a indiqué que l’information était introuvable à chaque répétition. BM25, lui, a quand même proposé des passages : il ne formule pas de refus.

À la question 13, le bon document n’a pas été retrouvé et le modèle a donné une réponse incorrecte. Cela montre qu’il faut vérifier les sources et les réponses de l’assistant.

## Limites de la comparaison

Les deux essais utilisent des passages de 1 000 caractères avec un chevauchement de 200 caractères, mais les outils ne les découpent pas exactement de la même façon : BM25 compte **378 passages** et n8n en compte **380**. Nous devons aussi confirmer que les copies des 29 documents sont identiques. La comparaison reste donc provisoire.

Ces résultats ne suffisent pas à dire qu’une méthode est toujours meilleure : les questions sont peu nombreuses, et BM25 ne fait pas la même chose que l’assistant qui rédige une réponse.

Sources : [bilan BM25](https://github.com/Abdem80/Projet3-RAG-Soutien/blob/main/resultats/bm25/bilan-bm25.md) et [essais n8n du 8 décembre](https://github.com/Abdem80/Projet3-RAG-Soutien/blob/version-b-29-documents/resultats/version-b/repetitions-2026-12-08.md).
