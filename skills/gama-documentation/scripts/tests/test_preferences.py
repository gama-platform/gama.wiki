"""JDK AST extraction regressions; no GAMA dependencies or user settings."""
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / 'PreferencesFromSource.java'


@unittest.skipUnless(shutil.which('java') and shutil.which('javac'), 'full JDK required')
class Preferences(unittest.TestCase):
    def extract(self, source):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'GamaPreferences.java'
            path.write_text(source, encoding='utf-8')
            output = Path(folder) / 'catalogue.json'
            run = subprocess.run(['java', str(SCRIPT), str(path), str(output)],
                                 capture_output=True, text=True, timeout=60)
            return run, json.loads(output.read_text(encoding='utf-8')) if output.exists() else None

    def test_scopes_forward_constants_comments_and_chain_boundaries(self):
        run, report = self.extract('''class GamaPreferences {
          static class Interface { static final String NAME = "Interface"; }
          static class First {
            static final String NAME = "First";
            static final Pref<Boolean> A = create(KEY, "A \\"label\\"", true, IType.BOOL, true)
              .in(NAME, GROUP).onChange(x -> other.hidden()).inPlayer(false).hidden();
            static final String GROUP = "Group" + " A", KEY = "first";
            // create("fake", "Comment", true, IType.BOOL, true).hidden();
          }
          static class Second {
            static final String NAME = "Second", GROUP = "Group B";
            static final Pref<Boolean> B = create("second", "Second", true, IType.BOOL, false)
              .in(First.NAME, First.GROUP).in(NAME, GROUP);
          }
        }''')
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(len(report['preferences']), 2)
        a, b = report['preferences']
        self.assertEqual((a['key'], a['pane'], a['group']), ('first', 'First', 'Group A'))
        self.assertEqual(a['label'], 'A "label"')
        self.assertEqual((a['hidden'], a['in_player']), ('true', 'false'))
        self.assertEqual((b['pane'], b['group'], b['hidden'], b['in_player']),
                         ('Second', 'Group B', 'false', 'true'))
        self.assertEqual(len(report['sha256']), 64)

    def test_unresolved_is_reported_not_guessed(self):
        run, report = self.extract('''class GamaPreferences {
          static final Pref<Boolean> A = create("key", "Label", true, IType.BOOL, true).in(Unknown.NAME, "Group");
        }''')
        self.assertEqual(run.returncode, 1, run.stderr)
        self.assertTrue(report['warnings'])
        self.assertIn('UNRESOLVED', report['preferences'][0]['pane'])

    def test_parse_failure_has_no_catalogue(self):
        run, report = self.extract('class Broken { not valid java !!!')
        self.assertEqual(run.returncode, 2)
        self.assertIsNone(report)


if __name__ == '__main__':
    unittest.main()
