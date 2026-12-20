"""Offline checks for the homepage and report-only Vercel builds."""
import os, re, subprocess, sys, tempfile, unittest
from pathlib import Path
from html import unescape
root = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root / 'gen'))
from catalogue import CATEGORIES, TOTAL
from homepage import SHORTCUTS


class Discovery(unittest.TestCase):
    def test_catalogue(self):
        s = (root / 'docs/index.html').read_text().split('<!-- gen:home-products -->')[1].split('<!-- /gen:home-products -->')[0]
        self.assertIn(f'View all {TOTAL} products', s)
        self.assertEqual(len(CATEGORIES), s.count('class="gp-cat-title"'))
        for cat in CATEGORIES:
            self.assertIn(f'href="/shop/{cat["slug"]}"',s)
            self.assertIn(f'{cat["name"]}<small>{len(cat["products"])}</small>', unescape(s))
        for slug,label in SHORTCUTS:
            self.assertRegex(unescape(s),f'"/shop/[^/]+/{slug}" data-chip>{re.escape(label)}</a>')
        for url in re.findall('href="(/shop[^"]*)"',s):
            path, _, anchor = url.partition('#')
            target = root / ('docs'+path+'.html')
            self.assertTrue(target.exists(), url)
            if anchor:
                self.assertIn(f'id="{anchor}"', target.read_text(), url)

    def test_skip_only_pure_report_changes(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            def git(*args):
                return subprocess.check_output(['git','-c','user.name=Test','-c','user.email=check@example.invalid',*args],cwd=tmp,text=True).strip()
            def run(sha,env='production'):
                return subprocess.run(['sh',str(root / 'checks/ignore-reports.sh')],cwd=tmp,
                    env={**os.environ,'VERCEL_ENV':env,'VERCEL_GIT_PREVIOUS_SHA':sha},capture_output=True).returncode
            git('init','-q')
            (repo/'seo').mkdir()
            (repo/'index.html').write_text('site')
            git('add','.')
            git('commit','-qm','first')
            sha = git('rev-parse','HEAD')
            self.assertEqual(1,run(sha))
            (repo/'seo/report.md').write_text('report')
            git('add','.')
            git('commit','-qm','report')
            self.assertEqual(0,run(sha))
            self.assertEqual(1,run(sha,'preview'))
            self.assertEqual(1,run(''))
            self.assertEqual(1,run('badsha'))
            (repo/'index.html').write_text('site updated')
            git('commit','-qam','site')
            self.assertEqual(1,run(sha))


if __name__ == '__main__':
    unittest.main()
