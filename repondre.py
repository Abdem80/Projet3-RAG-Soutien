"""Répondre à une question avec les passages les plus proches (RAG, version A).

Exemple : python repondre.py "Quel volume garde les notes Docker ?" --modele llama3.2:3b
Importable : repondre(question, modele) renvoie un dict (reponse, sources, passages, duree_secondes).
"""
import argparse
import json
import time

import ollama

from indexer import COLLECTION, client_chroma, embeddings

K = 3
TEMPERATURE = 0
INTROUVABLE = 'Information introuvable dans les documents.'
PROMPT = (
    "Tu es un assistant d'études. Réponds à la question en français, en utilisant "
    "uniquement les passages ci-dessous. Si les passages ne contiennent pas la réponse, "
    f"réponds exactement : « {INTROUVABLE} » N'invente rien.\n\n"
    "Passages :\n{passages}\n\nQuestion : {question}"
)


def repondre(question, modele='llama3.2:3b', k=K, collection=COLLECTION):
    debut = time.monotonic()
    resultat = client_chroma().get_collection(collection).query(
        query_embeddings=embeddings([question]), n_results=k)
    textes, metas = resultat['documents'][0], resultat['metadatas'][0]
    contexte = '\n\n'.join(f"[{m['document']}, passage {m['passage']}]\n{t}" for t, m in zip(textes, metas))
    reponse = ollama.chat(
        model=modele,
        messages=[{'role': 'user', 'content': PROMPT.format(passages=contexte, question=question)}],
        options={'temperature': TEMPERATURE},
    )['message']['content'].strip()
    return {
        'question': question, 'modele': modele, 'reponse': reponse,
        'sources': [{'document': m['document'], 'passage': m['passage']} for m in metas],
        'passages': textes, 'duree_secondes': round(time.monotonic() - debut, 2),
    }


def main():
    parser = argparse.ArgumentParser(description='Poser une question à l’assistant (version A).')
    parser.add_argument('question')
    parser.add_argument('--modele', default='llama3.2:3b')
    parser.add_argument('--k', type=int, default=K)
    parser.add_argument('--json', action='store_true', help='Sortie JSON (pour le script de tests)')
    args = parser.parse_args()
    r = repondre(args.question, args.modele, args.k)
    if args.json:
        print(json.dumps(r, ensure_ascii=False))
        return
    print(r['reponse'])
    print('\nSources :')
    for s in r['sources']:
        print(f"- {s['document']} (passage {s['passage']})")
    print(f"\n({r['duree_secondes']} s, {r['modele']})")


if __name__ == '__main__':
    main()
