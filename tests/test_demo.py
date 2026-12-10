import importlib.util
import tempfile
import threading
import unittest
from http.server import HTTPServer
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

spec = importlib.util.spec_from_file_location('demo', Path(__file__).parents[1] / 'scripts/demo.py')
demo = importlib.util.module_from_spec(spec)
spec.loader.exec_module(demo)


class DemoWorkflowTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.original_root = demo.ROOT
        demo.ROOT = Path(self.temp.name)
        for folder in ('sources', 'drafts', 'outputs', 'test-data/normal'):
            (demo.ROOT / folder).mkdir(parents=True)
        for name in demo.REQUIRED:
            (demo.ROOT / 'test-data/normal' / name).write_bytes(b'test input')
        self.sheet = demo.ROOT / 'outputs/check-sheet.md'
        self.sheet.write_text('# Review\n\n| ![reference](../sources/reference.png) | ![new](../sources/design.png) |\n\n**Designer decision (approve or drop):** ________\n')

    def tearDown(self):
        demo.ROOT = self.original_root
        self.temp.cleanup()

    def test_prepare_archives_output_and_starts_fresh(self):
        old = self.sheet.read_bytes()
        demo.prepare('normal')
        self.assertFalse(self.sheet.exists())
        archived = list((demo.ROOT / '.demo-archive').glob('*/outputs/check-sheet.md'))
        self.assertEqual(archived[0].read_bytes(), old)
        self.assertEqual({p.name for p in (demo.ROOT / 'sources').iterdir()}, set(demo.REQUIRED))

    def test_viewer_reads_real_handoff_and_escapes_text(self):
        p = demo.ROOT / 'drafts/title.md'
        self.assertIn('Not generated yet', demo.page('title'))
        p.write_text('Fresh title <script>alert(1)</script>')
        body = demo.page('title')
        self.assertIn('Fresh title', body)
        self.assertNotIn('<script>', body)
        self.assertIn('&lt;script&gt;', body)

    def test_image_paths_cannot_read_arbitrary_files(self):
        (demo.ROOT / 'sources/design.png').write_bytes(b'image')
        self.assertIsNotNone(demo.safe_image_path('../sources/design.png'))
        self.assertIsNone(demo.safe_image_path('../../private.png'))
        self.assertIsNone(demo.safe_image_path('../AGENTS.md'))

    def test_human_decision_saved_once_on_separate_line(self):
        demo.save_decision('drop', 'Specs incomplete')
        demo.save_decision('approve', 'Manual checks complete')
        saved = self.sheet.read_text()
        self.assertEqual(saved.count('Designer decision'), 1)
        self.assertEqual(saved.count('Designer reason'), 1)
        self.assertIn('\n\n**Designer decision (approve or drop):** approve', saved)
        self.assertNotIn('Specs incomplete', saved)

    def test_invalid_decision_does_not_change_sheet(self):
        before = self.sheet.read_bytes()
        with self.assertRaises(ValueError):
            demo.save_decision('maybe', 'Uncertain')
        self.assertEqual(before, self.sheet.read_bytes())

    def test_http_rejects_foreign_form_and_accepts_local_form(self):
        server = HTTPServer(('127.0.0.1', 0), demo.Handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        base = 'http://127.0.0.1:' + str(server.server_port)
        data = urlencode({'decision': 'drop', 'reason': 'Specs incomplete'}).encode()
        try:
            with self.assertRaises(HTTPError) as ctx:
                urlopen(Request(base + '/decision', data=data, headers={'Origin': 'https://example.com'}))
            self.assertEqual(ctx.exception.code, 403)
            ctx.exception.close()
            with urlopen(Request(base + '/decision', data=data, headers={'Origin': base})) as response:
                self.assertEqual(response.status, 200)
            self.assertIn('**Designer decision (approve or drop):** drop', self.sheet.read_text())
        finally:
            server.shutdown()
            server.server_close()
            thread.join()


if __name__ == '__main__':
    unittest.main()
