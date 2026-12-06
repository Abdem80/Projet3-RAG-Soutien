"""Exécuter les 25 questions du projet avec BM25 et enregistrer les résultats en local."""
import argparse
import csv
import hashlib
import json
from pathlib import Path

from recherche_bm25 import BM25, charger_passages


def lire_questions(fichier):
    questions = []
    for ligne in fichier.read_text(encoding='utf-8-sig').splitlines():
        colonnes = [c.strip() for c in ligne.strip().strip('|').split('|')]
        if len(colonnes) == 5 and colonnes[0].isdigit():
            numero, categorie, question, reponse, source = colonnes
            questions.append({'numero': numero, 'categorie': categorie, 'question': question,
                              'reponse_attendue': reponse, 'source_attendue': source.split(' — ')[0]})
    if len(questions) != 25 or [int(q['numero']) for q in questions] != list(range(1, 26)):
        raise ValueError('Le fichier doit contenir les 25 questions numérotées de 01 à 25.')
    return questions


def enregistrer_csv(chemin, colonnes, lignes):
    with chemin.open('w', encoding='utf-8-sig', newline='') as fichier:
        writer = csv.DictWriter(fichier, fieldnames=colonnes)
        writer.writeheader()
        writer.writerows(lignes)


def main():
    parser = argparse.ArgumentParser(description='Essayer les 25 questions avec BM25.')
    parser.add_argument('corpus', type=Path)
    parser.add_argument('sortie', type=Path)
    parser.add_argument('--questions', type=Path, default=Path(__file__).with_name('questions-notes-techniques.md'))
    args = parser.parse_args()
    source, sortie = args.corpus.resolve(), args.sortie.resolve()
    if not source.is_dir():
        parser.error('Le dossier du corpus est introuvable.')
    if source == sortie or source in sortie.parents or sortie in source.parents:
        parser.error('Les dossiers corpus et sortie doivent être séparés.')
    if sortie.exists() and any(sortie.iterdir()):
        parser.error('Le dossier de sortie doit être vide pour préserver les résultats précédents.')
    questions = lire_questions(args.questions)
    fichiers = sorted(p for p in source.rglob('*') if p.is_file() and p.suffix.lower() in {'.txt', '.md'})
    if len(fichiers) != 29:
        parser.error(f'Le jeu de questions est prévu pour 29 documents ; {len(fichiers)} trouvés.')
    passages = charger_passages(source)
    if not passages:
        parser.error('Aucun texte exploitable dans le corpus.')
    moteur = BM25(passages)
    resume, details = [], []
    for question in questions:
        resultats = moteur.rechercher(question['question'])
        sources = [p.document for _, p in resultats]
        attendu = question['source_attendue']
        source_presente = any(Path(s).name == attendu for s in sources) if attendu != 'Aucune' else None
        resume.append({**question, 'source_dans_top3': '' if source_presente is None else ('oui' if source_presente else 'non'),
                       'passage_attendu_top3': 'à vérifier' if source_presente is not None else 'sans réponse attendue',
                       'nb_resultats': len(resultats)})
        for rang, (score, passage) in enumerate(resultats, 1):
            details.append({'numero': question['numero'], 'rang': rang, 'document': passage.document,
                            'passage': passage.numero, 'score': f'{score:.6f}', 'texte': passage.texte})
    sortie.mkdir(parents=True, exist_ok=True)
    enregistrer_csv(sortie / 'resultats-par-question.csv', list(resume[0]), resume)
    enregistrer_csv(sortie / 'passages-retrouves.csv', ['numero', 'rang', 'document', 'passage', 'score', 'texte'], details)
    empreintes = {p.relative_to(source).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in fichiers}
    (sortie / 'configuration.json').write_text(json.dumps({'documents': len(fichiers), 'passages': len(passages),
        'taille_caracteres': 1000, 'chevauchement_caracteres': 200, 'k1': 1.2, 'b': 0.75,
        'sha256_questions': hashlib.sha256(args.questions.read_bytes()).hexdigest(), 'sha256_documents': empreintes},
        ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'{len(questions)} questions traitées ; {len(fichiers)} documents et {len(passages)} passages.')
    print('Les passages complets sont enregistrés localement pour vérification.')


if __name__ == '__main__':
    main()
