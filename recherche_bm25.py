"""Recherche locale par mots-clés avec BM25.

Exemple : python recherche_bm25.py corpus/texte "Quel volume garde les notes Docker ?"
Les documents et les passages restent sur l'ordinateur.
"""
import argparse
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
import math
import re
import unicodedata


def mots(texte):
    texte = unicodedata.normalize('NFKD', texte.casefold())
    texte = ''.join(c for c in texte if not unicodedata.combining(c))
    return re.findall(r'[^\W_]+', texte, flags=re.UNICODE)


@dataclass(frozen=True)
class Passage:
    document: str
    numero: int
    texte: str


def charger_passages(dossier, taille=1000, chevauchement=200):
    if taille <= 0 or not 0 <= chevauchement < taille:
        raise ValueError('La taille doit être positive et le chevauchement plus petit que la taille.')
    passages = []
    for fichier in sorted(dossier.rglob('*')):
        if not fichier.is_file() or fichier.suffix.lower() not in {'.txt', '.md'}:
            continue
        texte = fichier.read_text(encoding='utf-8-sig').strip()
        debut, numero = 0, 1
        while debut < len(texte):
            fin = min(debut + taille, len(texte))
            contenu = texte[debut:fin]
            if mots(contenu):
                passages.append(Passage(fichier.relative_to(dossier).as_posix(), numero, contenu))
            if fin == len(texte):
                break
            debut += taille - chevauchement
            numero += 1
    return passages


class BM25:
    def __init__(self, passages, k1=1.2, b=0.75):
        if k1 <= 0 or not 0 <= b <= 1:
            raise ValueError('Paramètres BM25 invalides.')
        self.passages, self.k1, self.b = passages, k1, b
        self.frequences = [Counter(mots(p.texte)) for p in passages]
        self.longueurs = [sum(f.values()) for f in self.frequences]
        self.moyenne = sum(self.longueurs) / len(passages) if passages else 0
        self.documents_par_mot = Counter()
        for freq in self.frequences:
            self.documents_par_mot.update(freq.keys())

    def rechercher(self, question, limite=3):
        termes = set(mots(question))
        resultats = []
        for i, freq in enumerate(self.frequences):
            score = 0.0
            for terme in termes:
                tf = freq[terme]
                if not tf:
                    continue
                n = self.documents_par_mot[terme]
                idf = math.log(1 + (len(self.passages) - n + 0.5) / (n + 0.5))
                denom = tf + self.k1 * (1 - self.b + self.b * self.longueurs[i] / self.moyenne)
                score += idf * tf * (self.k1 + 1) / denom
            if score > 0:
                resultats.append((score, self.passages[i]))
        resultats.sort(key=lambda r: (-r[0], r[1].document, r[1].numero))
        return resultats[:limite]


def main():
    parser = argparse.ArgumentParser(description='Rechercher dans des textes locaux avec BM25.')
    parser.add_argument('corpus', type=Path, help='Dossier des documents texte locaux')
    parser.add_argument('question', help='Question à rechercher')
    parser.add_argument('--limite', type=int, default=3, help='Nombre de passages à afficher (défaut : 3)')
    args = parser.parse_args()
    if not args.corpus.is_dir():
        parser.error('Le dossier du corpus est introuvable.')
    if args.limite < 1:
        parser.error('La limite doit être positive.')
    try:
        passages = charger_passages(args.corpus)
    except (OSError, UnicodeError) as exc:
        parser.exit(1, f'Impossible de lire le corpus : {exc}\n')
    if not passages:
        parser.exit(1, 'Aucun passage trouvé dans les fichiers .txt ou .md.\n')
    resultats = BM25(passages).rechercher(args.question, args.limite)
    if not resultats:
        print('Aucun passage ne contient les mots recherchés.')
    for rang, (score, passage) in enumerate(resultats, 1):
        print(f'\n{rang}. {passage.document} — passage {passage.numero} — score {score:.3f}')
        print(passage.texte)


if __name__ == '__main__':
    main()
