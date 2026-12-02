import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from pptx import Presentation
from pptx.util import Inches


SCRIPT = Path(__file__).resolve().parents[1] / 'convertir_documents.py'


class ConversionTest(unittest.TestCase):
    def test_presentation_et_deuxieme_passage(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source, output = root / 'originaux', root / 'texte'
            source.mkdir()
            presentation = Presentation()
            slide = presentation.slides.add_slide(presentation.slide_layouts[6])
            slide.shapes.add_textbox(Inches(1), Inches(1), Inches(3), Inches(1)).text = 'Titre test'
            table = slide.shapes.add_table(1, 2, Inches(1), Inches(2), Inches(3), Inches(1)).table
            table.cell(0, 0).text = 'Cellule gauche'
            table.cell(0, 1).text = 'Cellule droite'
            group = slide.shapes.add_group_shape()
            group.shapes.add_textbox(Inches(1), Inches(3), Inches(3), Inches(1)).text = 'Texte dans groupe'
            nested = group.shapes.add_group_shape()
            nested.shapes.add_textbox(Inches(1), Inches(4), Inches(3), Inches(1)).text = 'Texte dans sous-groupe'
            presentation.save(source / 'exemple.pptx')
            cmd = [sys.executable, str(SCRIPT), str(source), str(output)]
            env = {**os.environ, 'PYTHONIOENCODING': 'utf-8'}
            first = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', env=env)
            self.assertEqual(first.returncode, 0, first.stderr)
            result = (output / 'exemple.pptx.txt').read_text(encoding='utf-8')
            for expected in ('Titre test', 'Cellule gauche', 'Cellule droite', 'Texte dans groupe', 'Texte dans sous-groupe'):
                self.assertIn(expected, result)
            second = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', env=env)
            self.assertEqual(second.returncode, 0, second.stderr)
            self.assertIn('1 déjà converti(s)', second.stdout)
            self.assertEqual((output / 'exemple.pptx.txt').read_text(encoding='utf-8'), result)


if __name__ == '__main__':
    unittest.main()
