"""Convertir en texte les documents du corpus conservés localement.

Usage : python convertir_documents.py dossier_source dossier_sortie
Les fichiers .pdf, .docx, .pptx, .md et .txt sont pris en charge.
"""
import argparse
from pathlib import Path
import sys

from docx import Document
from pptx import Presentation
from pypdf import PdfReader

SUPPORTED = {'.pdf', '.docx', '.pptx', '.md', '.txt'}


def extract(path):
    suffix = path.suffix.lower()
    if suffix == '.pdf':
        return '\n\n'.join(page.extract_text() or '' for page in PdfReader(path).pages)
    if suffix == '.docx':
        doc = Document(path)
        paragraphs = [p.text for p in doc.paragraphs]
        tables = [' | '.join(cell.text for cell in row.cells) for table in doc.tables for row in table.rows]
        return '\n'.join(paragraphs + tables)
    if suffix == '.pptx':
        slides = Presentation(path).slides
        return '\n\n'.join('\n'.join(shape.text for shape in slide.shapes if shape.has_text_frame) for slide in slides)
    return path.read_text(encoding='utf-8-sig')


def main():
    parser = argparse.ArgumentParser(description='Convertir des documents locaux en texte.')
    parser.add_argument('source', type=Path, help='Dossier contenant les documents')
    parser.add_argument('sortie', type=Path, help='Dossier destiné aux fichiers texte')
    args = parser.parse_args()
    source, output = args.source.resolve(), args.sortie.resolve()
    if not source.is_dir():
        parser.error('Le dossier source est introuvable.')
    if source == output or source in output.parents or output in source.parents:
        parser.error('Les dossiers source et sortie doivent être distincts et séparés.')
    paths = sorted(p for p in source.rglob('*') if p.is_file() and p.suffix.lower() in SUPPORTED)
    output.mkdir(parents=True, exist_ok=True)
    errors = 0
    for path in paths:
        # Preserve the original extension in the output filename to prevent collisions.
        dest = output / path.relative_to(source).parent / (path.name + '.txt')
        try:
            if dest.exists():
                raise FileExistsError('fichier de sortie déjà présent')
            text = extract(path).strip()
            if not text:
                raise ValueError('aucun texte extrait ; document peut-être numérisé')
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(text + '\n', encoding='utf-8')
            print(f'Converti : {path.relative_to(source)}')
        except Exception as exc:
            errors += 1
            print(f'Échec : {path.relative_to(source)} ({exc})', file=sys.stderr)
    print(f'{len(paths) - errors} fichier(s) converti(s), {errors} échec(s).')
    return 1 if errors else 0


if __name__ == '__main__':
    raise SystemExit(main())
