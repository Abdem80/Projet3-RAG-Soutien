import tempfile
import unittest
from pathlib import Path

from recherche_bm25 import BM25, charger_passages, mots


class RechercheBM25Test(unittest.TestCase):
    def test_mots_accents_et_ponctuation(self):
        self.assertEqual(mots('Réseau, RÉSEAU !'), ['reseau', 'reseau'])

    def test_classement_et_absence_de_mot(self):
        with tempfile.TemporaryDirectory() as tmp:
            dossier = Path(tmp)
            (dossier / 'docker.md').write_text('Le volume notes-data conserve les notes Docker.', encoding='utf-8')
            (dossier / 'reseau.md').write_text('Le réseau relie plusieurs ordinateurs.', encoding='utf-8')
            moteur = BM25(charger_passages(dossier))
            self.assertEqual(moteur.rechercher('volume notes Docker')[0][1].document, 'docker.md')
            self.assertEqual(moteur.rechercher('xylophone'), [])

    def test_lecture_et_decoupage(self):
        with tempfile.TemporaryDirectory() as tmp:
            dossier = Path(tmp)
            (dossier / 'texte.txt').write_text('abcdefghij' * 3, encoding='utf-8')
            passages = charger_passages(dossier, taille=10, chevauchement=2)
            self.assertEqual(len(passages), 4)
            self.assertEqual([p.numero for p in passages], [1, 2, 3, 4])
            with self.assertRaises(ValueError):
                charger_passages(dossier, taille=10, chevauchement=10)


if __name__ == '__main__':
    unittest.main()
