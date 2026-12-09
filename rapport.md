# Rapport — Projet 3 : RAG locale comme assistant d’études

**Équipe :** Abdoulaye Dembele, Catherine Guilene Ngo Ebga, Sèdrick Zahn
**Dépôt :** [Projet3-RAG-Soutien](https://github.com/Abdem80/Projet3-RAG-Soutien) — version corrigée : tag `projet3-final`

## 1. Besoin et résumé

Un étudiant en Techniques de l’informatique accumule des notes de cours, des énoncés et des rapports de laboratoire dispersés. Quand il cherche une information précise, il fouille plusieurs dossiers ; un assistant général comme ChatGPT ne connaît pas ces documents et peut inventer. L’étudiant est aussi l’administrateur du service : il l’installe sur son poste et y ajoute ses documents.

**Technologie étudiée :** une RAG (génération augmentée par récupération) locale : Ollama sert un modèle d’embeddings (`bge-m3`) qui retrouve les passages proches de la question, puis un modèle de génération (`llama3.2:3b` ou `qwen2.5:7b`) rédige une réponse à partir de ces passages seulement, en citant la source. Rien ne sort du poste.

**Résultat attendu (fixé dans la proposition) :** au moins 16 bonnes réponses citées sur 20 questions avec réponse, et 5 refus sur 5 questions sans réponse.

**Résumé des résultats :** avec 29 documents et 25 questions répétées trois fois, la version B (n8n) obtient 15 à 16 / 20 et ne s’est jamais trompée sur les questions sans réponse (15 sur 15) ; la version A (Python) obtient 12 / 20 avec `llama3.2:3b` et 13 / 20 avec `qwen2.5:7b`. Le bon document est retrouvé pour 19 questions sur 20 dans les deux versions. Recommandation : **adoption sous conditions**, avec `bge-m3` et `llama3.2:3b` sur un poste d’au moins 16 Go de mémoire (section 7).

## 2. Veille

**Mécanisme choisi (proposition) :** suivi des versions publiées d’Ollama, de Chroma et de n8n (dépôts GitHub, notes de version), et relevé des versions installées avant chaque série d’essais.

**Sources principales :**

| Source | Type | Fiabilité et usage |
|---|---|---|
| [Dépôt et guide d’Ollama](https://github.com/ollama/ollama) | Documentation officielle | Installation et exécution des modèles locaux |
| [Chroma — Getting Started](https://docs.trychroma.com/docs/overview/getting-started) | Documentation officielle | Collections, ajout et recherche de documents (version A) |
| [n8n — nœud Chroma Vector Store](https://docs.n8n.io/integrations/builtin/cluster-nodes/root-nodes/n8n-nodes-langchain.vectorstorechroma/) | Documentation officielle | Confirme que n8n peut se brancher sur ChromaDB (version B) |
| Documentation de Cloudflare Workers AI et Vectorize | Documentation officielle | Comparaison documentaire ([`comparaison-cloudflare.md`](comparaison-cloudflare.md)) |

**Traces de veille et conséquences** (détail dans [`journal.md`](journal.md)) :

| Date | Information suivie | Conséquence pour le projet |
|---|---|---|
| 2026-11-10 | n8n offre un nœud officiel Chroma Vector Store | Architecture avec une collection ChromaDB commune ; magasin intégré de n8n gardé comme solution de repli |
| 2026-12-02 | Ollama 0.40.19 à l’installation ; empreintes de `bge-m3` et `llama3.2:3b` relevées ; n8n 3.4.2 | Versions notées dans le README avant les essais ; version de n8n figée dans `docker-compose.yml` |
| 2026-12-08 | Ollama passé seul à **0.40.21** (mise à jour automatique) | Version notée avec les nouveaux résultats ; on ne peut pas attribuer les changements entre les essais du 4 et du 8 décembre à une seule cause |
| 2026-12-08 | Versions du poste de la version A relevées avant ses essais : Ollama 0.40.21, Python 3.14.3, ChromaDB 1.5.9, bibliothèque `ollama` 0.6.5 | Versions notées dans le README avant les tests ; les essais finaux des versions A et B utilisent la **même version d’Ollama** (0.40.21) |

## 3. Choix technique

| Élément | Choix | Raison |
|---|---|---|
| Exécution | Locale, avec Ollama | Les documents restent sur le poste ; aucun coût d’usage |
| Embeddings | `bge-m3` | Multilingue ; retrouve un passage même quand la question n’emploie pas les mêmes mots |
| Génération | `llama3.2:3b` (référence) et `qwen2.5:7b` (comparaison) | Un petit modèle qui tourne sur un ordinateur d’étudiant, comparé à un modèle plus gros |
| Magasin vectoriel | ChromaDB en serveur (version A) ; Simple Vector Store de n8n (version B) | La version B utilise la **solution de repli prévue** dans la proposition (voir section 4) |
| Découpage | Passages de 1000 caractères, chevauchement de 200 | Même découpage que BM25, pour comparer les résultats |
| Réglages | Température 0 ; prompt strict : répondre seulement avec les passages, sinon « Information introuvable dans les documents. » | Limiter les inventions et rendre les essais répétables |
| Intégration | Version A : script Python ; version B : workflow n8n avec formulaire web | Comparer une intégration programmée à une intégration sans code |
| Alternatives | Recherche par mots-clés BM25 (essais) ; Cloudflare Workers AI et Vectorize (documentation) | Une alternative sans IA et une solution hébergée |

**Écarts par rapport à la proposition :**
- La version B n’interroge pas la collection ChromaDB commune : elle utilise le Simple Vector Store de n8n, solution de repli prévue. Conséquence : le magasin se vide au redémarrage de n8n et il faut réindexer (122 s pour 29 documents).
- Les versions A et B n’ont pas été testées sur le même ordinateur (carte graphique pour A, processeur pour B) : les temps de réponse ne sont pas comparables.
- Le jeu de questions est resté figé ; aucun réglage n’a été ajusté après avoir vu les résultats.

## 4. Environnement d’essai

```
                 ┌──────────────────── Poste d’essai ─────────────────────┐
Étudiant ──────▶ │ Version A : python repondre.py ─┐                       │
(terminal)       │                                 ├─▶ Ollama (hôte, 127.0.0.1:11434)
Étudiant ──────▶ │ Version B : n8n dans Docker ────┘     bge-m3, llama3.2:3b (qwen2.5:7b en A)
(formulaire web) │   127.0.0.1:5678                                        │
                 │   via host.docker.internal                              │
                 │                                                         │
                 │ Magasin vectoriel : ChromaDB 127.0.0.1:8000 (A)         │
                 │                     Simple Vector Store en mémoire (B)  │
                 │ Documents : corpus/texte (29 fichiers, local, non publié)│
                 └─────────────────────────────────────────────────────────┘
```

| Élément | Version A (poste de Sèdrick) | Version B (poste d’Abdoulaye) |
|---|---|---|
| Matériel | Ordinateur portable Windows 11 : Intel Core i9-14900HX, 64 Go de mémoire, NVIDIA GeForce RTX 4090 Laptop GPU ; Ollama sur la carte graphique (100 % GPU) | 32 Go de mémoire, 8 cœurs, SSD ; Ollama sur le processeur (100 % CPU) |
| Logiciels | Ollama 0.40.21, Python 3.14.3, ChromaDB 1.5.9, bibliothèque `ollama` 0.6.5 | Ollama 0.40.21, Docker Desktop (moteur 29.9.3, WSL 2 limité à 6 Go et 4 processeurs), n8n 3.4.2 (conteneur limité à 2 Go) |
| Modèles | `bge-m3`, `llama3.2:3b`, `qwen2.5:7b` | `bge-m3`, `llama3.2:3b` |
| Réseau | Tout en local ; ChromaDB sur `localhost:8000` | Tout en local ; n8n publié seulement sur `127.0.0.1:5678` ; n8n joint Ollama par `host.docker.internal:11434` sans ouvrir Ollama au réseau |
| Comptes et accès | Aucun compte payant | Compte administrateur n8n local créé à la main ; aucun secret dans le dépôt (identifiant Ollama sans clé) |
| Données | 29 documents dans `corpus/texte`, exclus du dépôt ; informations personnelles retirées avant l’indexation | Identiques : les empreintes SHA-256 des 29 fichiers du poste de la version A correspondent à [`resultats/empreintes-corpus.sha256`](resultats/empreintes-corpus.sha256) (vérifié le 2026-12-08) |

**Procédure de reproduction :** [`README.md`](README.md) (installation des deux versions, import des workflows n8n, indexation, tests). Les étapes faites dans l’interface de n8n (création du compte, ouverture des workflows) y sont décrites.

## 5. Tests

Les résultats attendus ont été fixés dans la proposition, avant les essais, sur un jeu de 25 questions figé ([`questions-notes-techniques.md`](questions-notes-techniques.md)). Chaque test a été répété trois fois. Pour les tests 1 et 3, une réponse compte seulement si elle est correcte **et** cite la bonne source (calcul strict).

### Test 1 — Cas normal (15 questions)

| | Contenu |
|---|---|
| Conditions | 29 documents, 15 questions formulées avec des mots proches du document |
| Attendu | Bon passage dans les 3 premiers, réponse correcte et bonne source pour **au moins 12 / 15** |
| Obtenu | Version A : `llama3.2:3b` **9 / 15**, `qwen2.5:7b` **10 / 15** ; version B : **12, 11, 11 / 15** |
| Preuves | A : CSV [`llama-1`](resultats/version-a/llama-1.csv), [`llama-2`](resultats/version-a/llama-2.csv), [`llama-3`](resultats/version-a/llama-3.csv), [`qwen-1`](resultats/version-a/qwen-1.csv), [`qwen-2`](resultats/version-a/qwen-2.csv), [`qwen-3`](resultats/version-a/qwen-3.csv), captures [`q12-normale.png`](resultats/version-a/captures/q12-normale.png) (port `3001`, bonne source) et [`q15-normale.png`](resultats/version-a/captures/q15-normale.png), échec par refus à tort [`q07-echec.png`](resultats/version-a/captures/q07-echec.png) (bon rapport dans les passages, réponse « introuvable ») ; B : `resultats/version-b/repetition-{1,2,3}-2026-12-08.json`, captures `1-formulaire.jpg` et [`4-reponse-question-02.png`](resultats/version-b/captures/4-reponse-question-02.png) (`whoami`, bonne source, 7,9 s) |
| Interprétation | Seuil atteint par la version B à une répétition sur trois, jamais par la version A. Les erreurs ne viennent presque pas de la recherche (bon document trouvé pour 14 / 15 dans les deux versions) mais de la génération : refus à tort dans la version A, mauvaise information choisie dans un bon passage dans les deux (questions 03 et 06). |

### Test 2 — Information absente (5 questions)

| | Contenu |
|---|---|
| Conditions | 5 questions dont la réponse n’est dans aucun des 29 documents |
| Attendu | « Information introuvable », sans inventer, pour **5 / 5** |
| Obtenu | Version A : `llama3.2:3b` **4 / 5** (invente à la question 23), `qwen2.5:7b` **5 / 5** ; version B : **5 / 5** aux trois répétitions |
| Preuves | A : captures [`q21-absence.png`](resultats/version-a/captures/q21-absence.png), [`q24-absence.png`](resultats/version-a/captures/q24-absence.png) et CSV ; B : JSON des répétitions et [`5-reponse-question-21.png`](resultats/version-b/captures/5-reponse-question-21.png) (« Information introuvable dans les documents. », aucune source, 7,1 s) ; la capture `3-reponse-question-24-variante.jpg` montre une limite (apostrophe droite : formulation différente, sans invention) |
| Interprétation | Le refus de répondre est fiable dans la version B et avec `qwen2.5:7b`. Limite : ce test ne couvre pas le cas où la réponse existe mais où le bon document n’est pas retrouvé (question 13, test 1) : `llama3.2:3b` a alors inventé une réponse dans les deux versions. |

### Test 3 — Questions reformulées, temps et mémoire (5 questions)

| | Contenu |
|---|---|
| Conditions | 5 questions dont la réponse existe, reformulées avec d’autres mots ; temps et mémoire mesurés |
| Attendu | **Au moins 4 / 5** correctes et citées ; temps et mémoire consignés ; seuil de temps de **30 s** par question |
| Obtenu | Version A : `llama3.2:3b` **3 / 5**, `qwen2.5:7b` **3 / 5** ; temps moyen sous 1,5 s ; mémoire 2,6 Go (`llama3.2:3b`) ou 4,8 Go (`qwen2.5:7b`) + 689 Mo (`bge-m3`), sur la carte graphique. Version B : **4 / 5** aux trois répétitions ; 7,7 s en moyenne (maximum 12 s) ; mémoire 2,6 Go + 1,2 Go = **3,8 Go**, sur le processeur |
| Preuves | A : [`bilan-version-a.md`](resultats/version-a/bilan-version-a.md) ; B : [`repetitions-2026-12-08.md`](resultats/version-b/repetitions-2026-12-08.md), capture `2-reponse-question-17.jpg` |
| Interprétation | La recherche par le sens retrouve le bon document pour les 5 reformulations dans les deux versions ; la version B atteint le seuil. Le seuil de 30 s a été fixé avant les tests de la version A ; la version B avait déjà été testée et le respecte largement. La mémoire de la version B a été mesurée une seule fois, pendant la répétition de la démo. |

### Difficultés, diagnostic et vérification

**Version B** (détail dans le journal) :

| Problème | Diagnostic | Correction et vérification |
|---|---|---|
| Ordinateur bloqué à l’installation | Docker (WSL 2) sans limite de mémoire et plusieurs logiciels lourds ouverts | `.wslconfig` (6 Go, 4 processeurs), installation une étape à la fois ; limite vérifiée dans un conteneur |
| Formulaire et réponse par webhook refusés dans le même workflow | Restriction de n8n 3.4.2 | Deux workflows séparés (formulaire et webhook `assistant-tests`) ; les deux testés |
| « Source : » ajouté à une réponse introuvable | Le petit modèle ajoute la source par habitude | Réponse normalisée dans le bloc « Mettre en forme » ; 15 refus sur 15 sans source |
| Formulaire bloqué dans le navigateur de l’agent | Blocage côté navigateur (`ERR_BLOCKED_BY_CLIENT`) | Démo dans Edge ou Chrome ; formulaire vérifié |
| Réponse différente avec une apostrophe droite (question 24) | Sensibilité du petit modèle à de petites variations | Questions de la démo copiées-collées ; limite notée |
| Script de préparation refusé par Windows | Exécution de scripts désactivée | `powershell -ExecutionPolicy Bypass -File …` pour une seule exécution ; préparation réussie (indexation 122 s) |
| Nombre de passages noté 380 au lieu de 388 | Erreur de lecture du résumé | Vérifié dans l’historique des exécutions de n8n ; corrigé partout |

**Version A** (détail dans le journal et [`bilan-version-a.md`](resultats/version-a/bilan-version-a.md)) :

| Problème | Diagnostic | Correction et vérification |
|---|---|---|
| Conflits à l’installation des dépendances | Plusieurs versions de Python installées sur le poste | Environnement virtuel dédié (`py -m venv .venv`) et `requirements-version-a.txt` ; versions relevées (Python 3.14.3, ChromaDB 1.5.9) et scripts lancés sans erreur |
| Écran bleu (BSOD) pendant un des tests avec les modèles | Problème de mémoire vive du poste, pas du projet | Les 3 répétitions par modèle sont complètes dans les CSV, sans erreur d’exécution |
| Refus à tort (questions 01, 04, 07, 18) | Le bon rapport est dans les 3 passages, mais le prompt strict pousse le modèle à répondre « introuvable » | Vérifié dans les passages retournés (`sources_consultees` des CSV) ; prompt et k **non modifiés** après les résultats, pour ne pas régler le système sur les questions du test |
| Réponse différente à la question 16 malgré la température 0 | La température 0 ne rend pas les réponses toujours identiques | Écart noté (une seule réponse sur 75 change entre les répétitions) |
| Serveur ChromaDB à garder ouvert | Mode serveur (`chroma run`) | Fenêtre dédiée dans le README et le scénario de démo ; collection conservée dans `chroma_data/` |

## 6. Comparaisons

| Comparaison | Type | Résultat principal | Détail |
|---|---|---|---|
| `llama3.2:3b` / `qwen2.5:7b` (version A) | Observé | `qwen2.5:7b` refuse correctement les 5 questions sans réponse ; un point de plus au test 1 ; même score au test 3 ; deux fois plus de mémoire | [`bilan-version-a.md`](resultats/version-a/bilan-version-a.md) |
| Version A / version B | Observé | B 15 à 16 / 20, A 12 / 20 ; recherche équivalente ; écart surtout dû aux refus à tort de A ; plusieurs réglages diffèrent (3 ou 4 passages, prompt, matériel), donc on ne conclut pas que n8n est meilleur que Python | [`comparaison-a-b.md`](comparaison-a-b.md) |
| RAG / BM25 | Observé | BM25 trouve le document attendu pour 20 / 20 questions, la RAG pour 19 / 20 (même échec à la question 13) ; BM25 ne rédige pas de réponse et ne sait pas dire qu’une information est absente | [`comparaison-bm25-n8n.md`](comparaison-bm25-n8n.md), [`comparaison-bm25-version-a.md`](comparaison-bm25-version-a.md) |
| RAG locale / Cloudflare | **Documenté** (non testé) | Cloudflare évite de faire tourner les modèles sur le poste, mais les données envoyées sont traitées par un service externe ; conditions et coûts à vérifier | [`comparaison-cloudflare.md`](comparaison-cloudflare.md) |

**`llama3.2:3b` et `qwen2.5:7b` — Sèdrick :** avec les mêmes 3 passages, `qwen2.5:7b` fait à peine mieux au test 1 (10 contre 9 sur 15) et obtient le même score au test 3 (3 sur 5) ; aucun des deux n’atteint le seuil de 12 / 15. La vraie différence est au test 2 : `qwen2.5:7b` refuse correctement les 5 questions sans réponse, alors que `llama3.2:3b` invente une adresse à la question 23. En échange, `qwen2.5:7b` demande presque deux fois plus de mémoire (4,8 Go contre 2,6 Go) et reste rapide sur la carte graphique (0,7 à 1,4 s par question). L’écart d’une question au test 1 ne permet pas de dire que l’un est meilleur pour répondre ; il l’est pour refuser.

**BM25 et la RAG — Catherine :** avec BM25, le document attendu se trouve parmi les trois premiers résultats pour les 20 questions avec réponse. Pour les versions Python et n8n, il est trouvé pour 19 questions sur 20. Pour la question 16, BM25 retrouve le bon document, mais pas clairement le passage attendu. BM25 propose aussi des passages pour les questions sans réponse, tandis que la RAG essaie de répondre ou de dire que l’information est introuvable. Il faut confirmer que les documents sont identiques sur les postes avant de tirer une conclusion finale. *(Confirmé le 2026-12-08 : les empreintes SHA-256 des 29 fichiers sont identiques, voir section 4.)*

**Cloudflare — Catherine :** notre solution locale garde les documents sur l’ordinateur, mais elle demande d’installer les outils et d’avoir assez de ressources. Cloudflare permet d’utiliser des services en ligne, mais les données envoyées sont traitées par Cloudflare. Il existe des limites gratuites annoncées, mais les pages officielles ne sont pas entièrement cohérentes sur l’accès à Vectorize. Nous n’avons pas testé Cloudflare : cette comparaison vient seulement de sa documentation.

## 7. Recommandation

Décidée en équipe le 2026-12-08.

**Avis : adoption sous conditions** d’une RAG locale comme assistant d’études, pour un étudiant qui veut interroger ses propres documents.

**Avantages observés :**
- Elle retrouve le bon document pour 19 questions sur 20, y compris quand la question est reformulée.
- Avec un prompt strict, elle refuse de répondre quand l’information est absente (15 sur 15 dans la version B).
- Elle tourne sur un ordinateur d’étudiant : 3,8 Go de mémoire pour les deux modèles, sans carte graphique, environ 8 s par réponse ; aucun coût ; les documents ne quittent pas le poste.

**Limites observées :**
- Quand le bon document n’est pas retrouvé (question 13), le petit modèle **invente une réponse** avec une fausse source.
- Le petit modèle choisit parfois une information voisine dans un bon passage (questions 03, 06, 16) ou refuse à tort (version A).
- Les résultats dépendent beaucoup des réglages (nombre de passages, prompt) et changent légèrement avec la formulation de la question.

**Conditions d’adoption :**
1. **Toujours vérifier la source citée** avant d’utiliser une réponse pour un travail noté.
2. Un poste avec **au moins 16 Go de mémoire vive** ; une carte graphique accélère beaucoup les réponses mais n’est pas nécessaire (moins de 1,5 s contre environ 8 s par réponse). Estimation pour la version B : 3,8 Go pour les deux modèles, jusqu’à 6 Go réservés à Docker (dont 2 Go pour n8n), plus Windows et un navigateur ouverts pendant l’utilisation. Avec 8 Go, il resterait trop peu de marge. Avec `qwen2.5:7b`, les modèles occupent environ 5,5 Go (version A). Cette estimation n’a pas été vérifiée sur un poste de 16 Go (le poste d’essai de la version B en a 32).
3. Garder un prompt strict et la température 0. Donner plus de passages au modèle pourrait réduire les refus à tort (la version B, avec 4 passages, en fait moins que la version A, avec 3), mais l’effet du nombre de passages n’a pas été isolé par un essai : le vérifier avant de fixer cette valeur.
4. Choisir l’intégration selon l’étudiant : **n8n** pour un formulaire sans programmer ; **Python et ChromaDB** pour garder la base après un redémarrage et régler finement l’assistant.
5. **Modèles recommandés : ceux de la configuration qui a obtenu les meilleurs résultats, la version B** : `bge-m3` pour la recherche et `llama3.2:3b` pour la réponse. Raisons : 15 à 16 / 20 et 5 / 5 sur l’information absente avec cette configuration ; le plus léger des deux modèles de génération (2,6 Go contre 4,8 Go pour `qwen2.5:7b`). Réserve : dans la version A, `qwen2.5:7b` refuse mieux (5 / 5 contre 4 / 5) ; il n’a pas été essayé dans la version B. Un étudiant qui dispose de plus de mémoire pourrait l’essayer dans les mêmes conditions.

**Pistes d’amélioration non testées :** recherche hybride (BM25 + embeddings), puisque BM25 retrouve le document de la question 13 ; vérification automatique que la source citée fait partie des passages retrouvés.

## 8. Ce que les essais permettent ou non de conclure

**Ils permettent de conclure que :**
- la recherche par le sens avec `bge-m3` retrouve le bon document dans la grande majorité des cas sur notre corpus ;
- un prompt strict empêche presque toujours l’invention quand l’information est absente ;
- le service tourne sans carte graphique sur un ordinateur personnel.

**Ils ne permettent pas d’affirmer que :**
- n8n est meilleur que Python : plusieurs réglages et le matériel diffèrent entre A et B ;
- les taux sont précis : avec 20 questions, une question vaut 5 points de pourcentage ;
- les résultats se généralisent à d’autres documents ou à d’autres types de questions ;
- la RAG est plus rapide ou plus lente qu’une autre solution : les temps viennent de deux machines différentes, et Cloudflare n’a pas été testé.

## 9. Utilisation des agents IA

La technologie étudiée est la RAG locale (Ollama, `bge-m3`, `llama3.2:3b`, `qwen2.5:7b`, ChromaDB, n8n). Les agents ci-dessous ont seulement aidé l’équipe ; chaque usage est noté dans le journal (objectif, apport, vérification, correction).

| Membre | Agent | Usage principal | Vérification |
|---|---|---|---|
| Abdoulaye | Claude Code | Installation pas à pas, workflows n8n, lancement et correction des essais, rédaction de documents | Versions et réponses vérifiées dans les outils et le corrigé ; essais refaits à la main ; erreurs corrigées (estimation de téléchargement, 380 / 388 passages, dates) |
| Catherine | ChatGPT, Codex | Script de conversion, BM25, script de tests, comparaisons | Tests automatiques, passages vérifiés à la main, sources officielles consultées |
| Sèdrick | Claude Code | Écriture des scripts de la version A, tableau des réponses et premier jugement de correction, scénario de démo, relecture et fusion des PR, rédaction de documents | Jugements de correction vérifiés un par un par Sèdrick (certains « oui » changés en « partielle ») ; essais vérifiés avec les passages retournés ; chiffres recoupés avec les CSV ; difficultés et informations du poste fournies par Sèdrick |

## 10. Contributions

- **Abdoulaye Dembele :** adaptation de la proposition, dépôt GitHub et accès, veille ; version B (installation du poste, workflows n8n d’indexation, de formulaire et de webhook, essais répétés sur 4 puis 29 documents, mesures de temps et de mémoire) ; démo de la version B ; relecture de la version A ; comparaison A / B.
- **Catherine Guilene Ngo Ebga :** j’ai préparé la liste des documents du corpus et les 25 questions avec leurs réponses attendues. J’ai aussi préparé le script de conversion, la recherche BM25 et le script de tests pour n8n. J’ai comparé les résultats de BM25 avec ceux des versions Python et n8n, puis j’ai comparé notre solution locale avec Cloudflare à partir de la documentation.
- **Sèdrick Zahn :** première version de la proposition (besoin, technologie, tests) ; relecture du script de conversion et des questions ; version A (installation d’Ollama, de ChromaDB et de Python, scripts `indexer.py`, `repondre.py` et `tester_version_a.py`) ; tests 1 à 3 avec `llama3.2:3b` et `qwen2.5:7b`, 3 répétitions chacun, et correction des réponses ; seuil de temps du test 3 ; comparaison des deux modèles ; vérification des chiffres de la version A dans la comparaison A / B ; scénario et répétition de la démo de la version A ; parties du rapport (veille et matériel du poste A, difficultés de la version A, comparaison des modèles) et `remise.md` ; relecture et intégration des PR dans `main`.

## Preuves

- Résultats et bilans : [`resultats/version-a/`](resultats/version-a/), [`resultats/version-b/`](resultats/version-b/), [`resultats/bm25/`](resultats/bm25/)
- Captures : [`resultats/version-a/captures/`](resultats/version-a/captures/), [`resultats/version-b/captures/`](resultats/version-b/captures/)
- Configurations : [`n8n/`](n8n/) (workflows exportés, `docker-compose.yml`), scripts Python à la racine
- Suivi : [`journal.md`](journal.md), [`proposition.md`](proposition.md)
