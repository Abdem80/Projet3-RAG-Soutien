"""Poser les 25 questions à la version A et enregistrer un tableau local à corriger.

Exemple : python tester_version_a.py resultats/version-a/llama-1.csv --modele llama3.2:3b
Prérequis : serveur ChromaDB lancé et corpus indexé (indexer.py).
"""
import argparse
import csv
from pathlib import Path
import sys

from essais_bm25 import lire_questions
from repondre import repondre

COLONNES = [
    'numero', 'categorie', 'question', 'reponse_attendue', 'source_attendue',
    'reponse_obtenue', 'sources_consultees', 'source_dans_top3', 'duree_secondes',
    'etat', 'reponse_correcte', 'source_correcte', 'commentaire',
]


def tester(questions, modele):
    lignes = []
    for q in questions:
        ligne = {c: '' for c in COLONNES}
        ligne.update({c: q[c] for c in ('numero', 'categorie', 'question', 'reponse_attendue', 'source_attendue')})
        try:
            r = repondre(q['question'], modele)
            sources = [s['document'] for s in r['sources']]
            ligne.update({
                'reponse_obtenue': r['reponse'], 'sources_consultees': ' | '.join(sources),
                'source_dans_top3': 'oui' if q['source_attendue'] in sources else 'non',
                'duree_secondes': r['duree_secondes'], 'etat': 'reçu',
            })
        except Exception as exc:  # une erreur sur une question ne doit pas arrêter les 24 autres
            ligne.update({'etat': 'erreur', 'commentaire': str(exc)})
        lignes.append(ligne)
        print(f"Question {q['numero']} : {ligne['etat']} ({ligne['duree_secondes']} s)")
    return lignes


def main():
    parser = argparse.ArgumentParser(description='Tester la version A avec les 25 questions.')
    parser.add_argument('sortie', type=Path, help='Fichier CSV à créer (ne remplace jamais un fichier existant)')
    parser.add_argument('--modele', default='llama3.2:3b')
    parser.add_argument('--questions', type=Path, default=Path(__file__).with_name('questions-notes-techniques.md'))
    args = parser.parse_args()
    if args.sortie.exists():
        parser.error('Le fichier de sortie existe déjà ; choisir un autre nom.')
    lignes = tester(lire_questions(args.questions), args.modele)
    args.sortie.parent.mkdir(parents=True, exist_ok=True)
    with args.sortie.open('x', encoding='utf-8-sig', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=COLONNES)
        writer.writeheader()
        writer.writerows(lignes)
    erreurs = sum(l['etat'] == 'erreur' for l in lignes)
    print(f'Résultats enregistrés : {args.sortie} ({erreurs} erreur(s)).')
    print('Remplir reponse_correcte et source_correcte après vérification.')
    return 1 if erreurs else 0


if __name__ == '__main__':
    sys.exit(main())
