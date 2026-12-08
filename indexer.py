"""Indexer le corpus local dans ChromaDB (serveur) avec les embeddings bge-m3 d'Ollama.

Exemple : python indexer.py corpus/texte
Relançable : la collection est supprimée puis recréée. Le découpage est celui de BM25 (1000 / 200).
"""
import argparse
from pathlib import Path

import chromadb
import ollama

from recherche_bm25 import charger_passages

COLLECTION = 'corpus_etudes'
MODELE_EMBEDDING = 'bge-m3'


def client_chroma(hote='localhost', port=8000):
    return chromadb.HttpClient(host=hote, port=port)


def embeddings(textes):
    return ollama.embed(model=MODELE_EMBEDDING, input=textes)['embeddings']


def main():
    parser = argparse.ArgumentParser(description='Indexer le corpus dans ChromaDB.')
    parser.add_argument('corpus', type=Path, help='Dossier des textes locaux')
    parser.add_argument('--taille', type=int, default=1000)
    parser.add_argument('--chevauchement', type=int, default=200)
    parser.add_argument('--collection', default=COLLECTION)
    args = parser.parse_args()
    if not args.corpus.is_dir():
        parser.error('Le dossier du corpus est introuvable.')
    passages = charger_passages(args.corpus, args.taille, args.chevauchement)
    if not passages:
        parser.error('Aucun passage trouvé dans les fichiers .txt ou .md.')
    client = client_chroma()
    try:
        client.delete_collection(args.collection)
    except Exception:  # la collection n'existe pas encore
        pass
    # cosine : distance adaptée aux embeddings de bge-m3
    collection = client.create_collection(args.collection, metadata={'hnsw:space': 'cosine'})
    for i in range(0, len(passages), 16):
        lot = passages[i:i + 16]
        collection.add(
            ids=[f'{p.document}#{p.numero}' for p in lot],
            documents=[p.texte for p in lot],
            embeddings=embeddings([p.texte for p in lot]),
            metadatas=[{'document': p.document, 'passage': p.numero} for p in lot],
        )
    print(f'{len(passages)} passages indexés dans « {args.collection} » '
          f'(taille {args.taille}, chevauchement {args.chevauchement}).')


if __name__ == '__main__':
    main()
