"""Envoyer les questions au webhook de la version n8n et préparer un tableau local.

Exemple : python tester_assistant.py corpus/tests-n8n.csv
Avant de lancer le test, démarrer n8n et indexer le corpus prévu pour les essais.
Les réponses et les passages consultés peuvent contenir des données du corpus.
"""
import argparse
import csv
import json
from pathlib import Path
import sys
import time
import urllib.error
import urllib.request

from essais_bm25 import lire_questions

URL_N8N = 'http://127.0.0.1:5678/webhook/assistant-tests'
COLONNES = [
    'numero', 'categorie', 'question', 'reponse_attendue', 'source_attendue',
    'reponse_obtenue', 'passages', 'sources_consultees', 'duree_secondes',
    'etat', 'reponse_correcte', 'source_correcte', 'commentaire',
]


def interroger(question, url=URL_N8N, timeout=300):
    donnees = json.dumps({'question': question}, ensure_ascii=False).encode('utf-8')
    requete = urllib.request.Request(
        url, data=donnees,
        headers={'Content-Type': 'application/json; charset=utf-8'}, method='POST',
    )
    debut = time.monotonic()
    with urllib.request.urlopen(requete, timeout=timeout) as reponse:
        contenu = json.loads(reponse.read().decode('utf-8-sig'))
    if not isinstance(contenu, dict) or not isinstance(contenu.get('reponse'), str):
        raise ValueError('La réponse du webhook ne contient pas de texte dans le champ reponse.')
    return contenu, round(time.monotonic() - debut, 2)


def tester(questions, url=URL_N8N, timeout=300):
    resultats = []
    for q in questions:
        ligne = {nom: '' for nom in COLONNES}
        ligne.update({nom: q[nom] for nom in ('numero', 'categorie', 'question', 'reponse_attendue', 'source_attendue')})
        try:
            reponse, duree = interroger(q['question'], url=url, timeout=timeout)
            ligne.update({
                'reponse_obtenue': reponse['reponse'],
                'passages': json.dumps(reponse.get('passages', []), ensure_ascii=False),
                'sources_consultees': json.dumps(reponse.get('sources_consultees', []), ensure_ascii=False),
                'duree_secondes': duree,
                'etat': 'reçu',
            })
        except (OSError, ValueError, json.JSONDecodeError) as exc:
            ligne.update({'etat': 'erreur', 'commentaire': str(exc)})
        resultats.append(ligne)
        print(f"Question {q['numero']} : {ligne['etat']}")
    return resultats


def main():
    parser = argparse.ArgumentParser(description='Tester les questions avec le webhook n8n.')
    parser.add_argument('sortie', type=Path, help='Fichier CSV de résultats à enregistrer localement')
    parser.add_argument('--questions', type=Path, default=Path(__file__).with_name('questions-notes-techniques.md'))
    parser.add_argument('--url', default=URL_N8N, help='Adresse du webhook (par défaut : n8n local)')
    parser.add_argument('--timeout', type=float, default=300, help='Délai maximum en secondes pour chaque question')
    args = parser.parse_args()
    if args.timeout <= 0:
        parser.error('Le délai doit être positif.')
    if args.sortie.exists():
        parser.error('Le fichier de sortie existe déjà ; choisir un autre nom.')
    try:
        questions = lire_questions(args.questions)
    except (OSError, ValueError) as exc:
        parser.exit(1, f'Impossible de lire les questions : {exc}\n')
    resultats = tester(questions, url=args.url, timeout=args.timeout)
    args.sortie.parent.mkdir(parents=True, exist_ok=True)
    with args.sortie.open('x', encoding='utf-8-sig', newline='') as fichier:
        writer = csv.DictWriter(fichier, fieldnames=COLONNES)
        writer.writeheader()
        writer.writerows(resultats)
    erreurs = sum(ligne['etat'] == 'erreur' for ligne in resultats)
    print(f"Résultats enregistrés : {args.sortie} ({erreurs} erreur(s)).")
    print('Les colonnes de correction sont à remplir après vérification des réponses et des sources.')
    return 1 if erreurs else 0


if __name__ == '__main__':
    sys.exit(main())
