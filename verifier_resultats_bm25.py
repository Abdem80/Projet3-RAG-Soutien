"""Vérifier les réponses attendues dans les passages retournés par BM25."""
import argparse
import csv, re, unicodedata
from pathlib import Path

parser = argparse.ArgumentParser(description='Vérifier les résultats locaux de BM25.')
parser.add_argument('dossier', type=Path, help='Dossier contenant les résultats et les passages')
d = parser.parse_args().dossier
def lire(nom):
    with (d/nom).open(encoding='utf-8-sig',newline='') as f: return list(csv.DictReader(f))
def normaliser(texte):
    return ''.join(c for c in unicodedata.normalize('NFKD',texte.casefold()) if not unicodedata.combining(c))

resume=lire('resultats-par-question.csv'); passages=lire('passages-retrouves.csv')
# Chaque liste contient les éléments devant apparaître ensemble dans un passage
# du document attendu. Les formulations sont vérifiées dans leur contexte.
criteres={
1:[r'notes-api:1\.0'], 2:[r'whoami',r'reseau'], 3:[r'(?<![\w-])notes-data(?![\w-])'],
4:[r'/data/notes\.json'], 5:[r'3001',r'3000'], 6:[r'essai-artiste-1',r'essai-artiste-2'],
7:[r'10 documents import'], 8:[r'10 artistes',r'13 albums'], 9:[r'importer-json\.ps1'],
10:[r'albums_par_pays'], 11:[r'animation d.apparition',r'mouvement vertical'],
12:[r'backend utilise le port\s*`?3001'], 13:[r'npm\.cmd start'],
14:[r'9 artistes',r'usa'], 15:[r'identifiant inconnu',r'404'],
16:[r'(?<![\w-])notes-data(?![\w-])',r'volume'], 17:[r'http://localhost:3001/notes'],
18:[r'importer-json\.ps1'], 19:[r'artistes\.json',r'ajouts disparaissent'],
20:[r'animation est desactivee',r'reduction des animations'],
}
for row in resume:
    numero=int(row['numero'])
    if numero>20:
        row['passage_attendu_top3']='sans réponse attendue'
        continue
    trouves=[]
    for passage in passages:
        if passage['numero']!=row['numero'] or Path(passage['document']).name!=row['source_attendue']:
            continue
        texte=normaliser(passage['texte'])
        if all(re.search(critere,texte) for critere in criteres[numero]):
            trouves.append(passage['rang'])
    row['passage_attendu_top3']='oui' if trouves else 'non'
    row['rang_passage_attendu']=', '.join(trouves)
for row in resume: row.setdefault('rang_passage_attendu','')
with (d/'resultats-par-question-verifies.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(resume[0]));w.writeheader();w.writerows(resume)
for groupe in ('Normal','Reformulation'):
    subset=[r for r in resume if r['categorie']==groupe]
    print(groupe, sum(r['passage_attendu_top3']=='oui' for r in subset),'/',len(subset))
for row in resume[:20]: print(row['numero'],row['passage_attendu_top3'],row['rang_passage_attendu'])
