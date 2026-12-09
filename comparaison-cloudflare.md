# Comparaison : notre RAG locale et Cloudflare

**Dates de consultation : 7 et 8 décembre 2026**

Dans notre projet, nous voulons aider un étudiant à retrouver des informations dans ses documents. Nous utilisons une RAG locale et nous la comparons ici à une solution hébergée avec Cloudflare Workers AI et Vectorize.

Cette comparaison de Cloudflare est basée sur la documentation officielle. Nous n’avons pas testé Cloudflare avec nos documents et nos questions. Les résultats de notre projet local et les informations documentées pour Cloudflare ne sont donc pas des résultats obtenus dans les mêmes conditions.

## Comment fonctionnent les solutions ?

Notre solution utilise Ollama pour les modèles et prévoit ChromaDB pour stocker et retrouver les passages. Nous construisons une version avec Python et une autre avec n8n. Lors des premiers essais de la version n8n, Abdoulaye a utilisé le magasin temporaire de n8n en attendant la base ChromaDB commune.

Avec Cloudflare, on peut utiliser **Workers AI** pour les modèles et **Vectorize** pour retrouver les informations à partir de vecteurs. La documentation présente aussi l’utilisation de Cloudflare Workers et de D1 dans un exemple de RAG. [Guide officiel : construire une RAG](https://developers.cloudflare.com/workers-ai/guides/tutorials/build-a-retrieval-augmented-generation-ai/)

## Comparaison

| Critère | Notre RAG locale | Cloudflare Workers AI et Vectorize |
| --- | --- | --- |
| Lieu de fonctionnement | Les modèles et les documents utilisés pour les essais sont sur le poste de l’équipe. | Les services fonctionnent sur le réseau de Cloudflare. Il faut un compte et une connexion pour les utiliser. |
| Recherche et réponses | L’assistant cherche des passages puis répond à partir des documents. La qualité est évaluée avec nos questions. | Vectorize permet de rechercher des vecteurs et Workers AI peut générer une réponse avec les passages trouvés. Nous ne l’avons pas essayé avec nos questions. |
| Sources et information absente | Notre assistant doit citer ses sources ou dire que l’information est introuvable. Ces points font partie de nos tests. | La documentation montre comment fournir des passages au modèle. Il faudrait construire et tester la façon de citer les sources et de répondre quand l’information manque. |
| Confidentialité | Pour les essais locaux, nos documents restent sur le poste. | Les données envoyées à Workers AI sont traitées par Cloudflare. Selon sa documentation, Cloudflare ne les utilise pas pour entraîner ses modèles ; certains services choisis, comme Vectorize, peuvent stocker des données. [Utilisation des données](https://developers.cloudflare.com/workers-ai/platform/data-usage/) |
| Installation et entretien | Il faut installer et maintenir Ollama, les modèles, la base et les autres outils sur le poste. | Il faut configurer les services et développer l’application, mais l’exécution des modèles est prise en charge par Cloudflare. [Workers AI](https://developers.cloudflare.com/workers-ai/) |
| Ressources du poste | Les modèles utilisent les ressources de notre ordinateur. Nous devons mesurer le temps et la mémoire pendant les essais. | Les modèles s’exécutent sur les serveurs de Cloudflare ; la vitesse dépend aussi de la connexion et du service. Nous n’avons pas mesuré son temps de réponse. |
| Coût | Notre objectif est de ne pas avoir de dépense supplémentaire en utilisant le matériel existant. | Workers AI comprend une allocation gratuite de 10 000 neurones par jour, mais certains modèles demandent un moyen de paiement et l’utilisation supplémentaire peut coûter de l’argent. [Tarifs Workers AI](https://developers.cloudflare.com/workers-ai/platform/pricing/) |

## Point à vérifier sur le prix de Vectorize

J’ai consulté à nouveau la documentation officielle. Le guide de démarrage de Vectorize indique que le service est accessible avec **Workers Free ou Workers Paid**. La page de tarifs de Vectorize présente les limites suivantes pour le forfait gratuit :

- 100 index par compte ;
- 5 millions de dimensions de vecteurs stockées ;
- 30 millions de dimensions de vecteurs interrogées par mois.

Les dimensions sont les nombres qui composent les vecteurs utilisés pour rechercher les passages. Par exemple, si nous avions 378 passages représentés chacun par un vecteur de 1 024 dimensions, cela ferait **387 072 dimensions stockées**, donc moins que la limite gratuite indiquée. C’est seulement une estimation : nous n’avons pas créé d’index Cloudflare et le total pourrait changer selon le modèle et les documents utilisés.

Pour 25 recherches avec ces mêmes hypothèses, l’exemple de calcul de Cloudflare donne **412 672 dimensions interrogées** : on additionne les 378 vecteurs insérés et les 25 vecteurs de recherche, puis on multiplie par 1 024. Cela reste sous la limite mensuelle indiquée. Cette estimation concerne seulement Vectorize ; elle ne comprend pas Workers AI ni les autres services.

Il reste une contradiction : la page générale des tarifs Workers dit que Vectorize est seulement offert avec le forfait payant, tout en affichant une colonne pour le forfait gratuit. Le guide et la page de tarifs propres à Vectorize indiquent tous les deux que le forfait gratuit permet de l’utiliser pour des essais. **Notre conclusion documentaire** est donc qu’un petit essai semble pouvoir entrer dans les limites gratuites annoncées, mais nous ne pouvons pas garantir l’accès ni un coût total de 0 $ sans vérifier les conditions dans un compte Cloudflare.

Sources : [introduction à Vectorize](https://developers.cloudflare.com/vectorize/get-started/intro/), [tarifs Vectorize](https://developers.cloudflare.com/vectorize/platform/pricing/) et [tarifs Workers](https://developers.cloudflare.com/workers/platform/pricing/).

## Ce que nous retenons

La solution locale correspond à notre besoin de garder les documents sur notre poste, mais elle demande une installation et des ressources suffisantes. Cloudflare pourrait éviter de faire tourner les modèles sur notre ordinateur, mais il faudrait étudier les conditions d’utilisation, la confidentialité et les coûts selon les services choisis.

Nous ne pouvons pas dire quelle solution répond le mieux ou le plus vite à nos 25 questions : Cloudflare n’a pas été testé dans ce projet. Notre recommandation finale pour la solution locale dépendra des résultats et des limites observés par l’équipe.
