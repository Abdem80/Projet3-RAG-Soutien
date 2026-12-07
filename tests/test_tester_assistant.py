import json
import csv
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from unittest.mock import MagicMock, patch

from tester_assistant import interroger, tester

ROOT = Path(__file__).resolve().parents[1]


class FauxWebhook(BaseHTTPRequestHandler):
    def do_POST(self):
        length = int(self.headers['Content-Length'])
        question = json.loads(self.rfile.read(length).decode('utf-8'))['question']
        data = json.dumps({'reponse': 'Réponse simulée', 'question': question,
                           'passages': [{'rang': 1, 'source': 'exemple.md'}],
                           'sources_consultees': ['exemple.md']}, ensure_ascii=False).encode('utf-8')
        self.send_response(200)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, format, *args):
        pass


class TestAssistant(unittest.TestCase):
    @patch('tester_assistant.urllib.request.urlopen')
    def test_envoi_question_et_reponse_n8n(self, urlopen):
        payload = {
            'reponse': 'La réponse se trouve dans le rapport.',
            'passages': [{'rang': 1, 'source': 'rapport.md'}],
            'sources_consultees': ['rapport.md'],
        }
        response = MagicMock()
        response.__enter__.return_value.read.return_value = json.dumps(payload).encode('utf-8')
        urlopen.return_value = response
        resultat, duree = interroger('Quelle est la réponse ?')
        request = urlopen.call_args.args[0]
        self.assertEqual(json.loads(request.data.decode('utf-8')), {'question': 'Quelle est la réponse ?'})
        self.assertEqual(resultat, payload)
        self.assertGreaterEqual(duree, 0)

    @patch('tester_assistant.interroger', side_effect=OSError('Service indisponible'))
    def test_erreur_conservee_sans_inventer_de_resultat(self, interroger_mock):
        questions = [{'numero': '01', 'categorie': 'Normal', 'question': 'Question ?',
                      'reponse_attendue': 'Réponse', 'source_attendue': 'rapport.md'}]
        ligne = tester(questions)[0]
        self.assertEqual(ligne['etat'], 'erreur')
        self.assertEqual(ligne['reponse_obtenue'], '')
        self.assertEqual(ligne['reponse_correcte'], '')
        self.assertIn('Service indisponible', ligne['commentaire'])

    def test_25_questions_vers_faux_webhook_et_tableau(self):
        server = ThreadingHTTPServer(('127.0.0.1', 0), FauxWebhook)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with tempfile.TemporaryDirectory() as tmp:
                output = Path(tmp) / 'resultats.csv'
                url = f'http://127.0.0.1:{server.server_port}/webhook/assistant-tests'
                cmd = [sys.executable, str(ROOT / 'tester_assistant.py'), str(output), '--url', url]
                env = {**os.environ, 'PYTHONIOENCODING': 'utf-8'}
                process = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', env=env, timeout=30)
                self.assertEqual(process.returncode, 0, process.stderr)
                with output.open(encoding='utf-8-sig', newline='') as fichier:
                    lignes = list(csv.DictReader(fichier))
                self.assertEqual(len(lignes), 25)
                self.assertEqual([l['numero'] for l in lignes], [f'{n:02}' for n in range(1, 26)])
                self.assertTrue(all(l['etat'] == 'reçu' and l['reponse_obtenue'] == 'Réponse simulée' for l in lignes))
                self.assertTrue(all(l['reponse_correcte'] == '' and l['source_correcte'] == '' for l in lignes))
                result = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', env=env, timeout=30)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn('existe déjà', result.stderr)
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=5)


if __name__ == '__main__':
    unittest.main()
