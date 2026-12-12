"""Optional Playwright browser test; use python -m unittest ... or run directly."""
from pathlib import Path
import sys
import threading
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parent))
from test_host import HostTests
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'Support'))
import host

class BrowserIntegration(unittest.TestCase):
    def setUp(self):
        try:from playwright.sync_api import sync_playwright
        except ImportError:self.skipTest('Playwright optional; browser test not run')
        from playwright.sync_api import expect
        self.expect=expect
        self.sync=sync_playwright
        self.b=HostTests('test_valid_nested_project')
        self.b.setUp()
        self.addCleanup(self.b.doCleanups)
        self.server=host.Server(self.b.h)
        self.thread=threading.Thread(target=self.server.serve_forever,daemon=True)
        self.thread.start()
        self.addCleanup(self.stop_server)
        self.play=self.sync().start()
        self.addCleanup(self.play.stop)
        self.browser=self.play.chromium.launch(headless=True,executable_path='/usr/bin/chromium' if Path('/usr/bin/chromium').is_file() else None)
        self.addCleanup(self.browser.close)
        self.page=self.browser.new_page(viewport={'width':1440,'height':900})
        self.errors=[]
        self.page.on('pageerror',lambda err:self.errors.append(str(err)))
        self._load_page()
    def _load_page(self):
        self.page.goto(f'http://127.0.0.1:{self.server.server_port}/', wait_until='load')

    def stop_server(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(3)

    def test_complete_deep(self):
        p=self.page
        self.expect(p.locator('.preview-label')).to_contain_text('LIVE WINDOWS', timeout=12000)
        p.locator('[data-mode="deep"]').click()
        self.expect(p.locator('.preview-label')).to_contain_text('LIVE WINDOWS', timeout=3000)
        self.expect(p.locator('#projectCount')).to_contain_text('2 of 2', timeout=12000)
        self.assertIn('Alpha-Service',p.locator('#projectList').inner_text())
        self.assertNotIn('fictional',p.locator('#projectCount').inner_text())
        p.locator('#previewButton').click()
        self.expect(p.locator('#resultBody')).to_contain_text('Deep handoff created', timeout=12000)
        self.assertIn('Verified outputs',p.locator('#resultBody').inner_text())
        self.assertIn('Latest.zip',p.locator('#resultBody').inner_text())
        self.assertEqual([],self.errors)
        self.assertEqual('complete',self.b.h.status()['status'])
        shot=Path(__file__).resolve().parents[1]/'logs'/'LIVE-FIXTURE-PREVIEW.png'
        p.screenshot(path=str(shot),full_page=True)

    def test_ignored_inclusion_requires_preview_and_explicit_consent(self):
        p=self.page
        self.expect(p.locator('.preview-label')).to_contain_text('LIVE WINDOWS', timeout=12000)
        p.locator('[data-mode="deep"]').click()
        self.expect(p.locator('.preview-label')).to_contain_text('LIVE WINDOWS', timeout=12000)
        detail=p.locator('#ignoredInclusionDetails')
        self.assertFalse(detail.is_hidden())
        detail.locator('summary').click()
        p.locator('#ignoredFilePaths').fill('src/a.py')
        p.locator('#previewButton').click()
        # Review cannot occur without clicking the separate preview control.
        self.assertIsNone(self.b.h.ignored_preview)
        p.locator('#ignoredPreviewButton').click()
        self.expect(p.locator('#ignoredReviewResults')).to_contain_text('Review digest', timeout=12000)
        self.assertIsNotNone(self.b.h.ignored_preview)
        self.assertFalse(p.locator('#ignoredConsentRow').is_hidden())
        self.assertFalse(p.locator('#ignoredConsent').is_checked())
        p.once('dialog',lambda d: d.dismiss())
        p.locator('#previewButton').click()
        self.assertIsNotNone(self.b.h.ignored_preview)  # consent missing, no run
        self.assertEqual('idle',self.b.h.status()['status'])
        p.locator('#ignoredConsent').check()
        p.once('dialog',lambda d: d.accept())
        p.locator('#previewButton').click()
        self.expect(p.locator('#resultBody')).to_contain_text('Deep handoff created', timeout=12000)
        self.assertIsNone(self.b.h.ignored_preview)
        self.assertEqual('complete',self.b.h.status()['status'])
        self.assertEqual([],self.errors)

    def test_ignored_review_invalidates_on_selection_change(self):
        p=self.page
        self.expect(p.locator('.preview-label')).to_contain_text('LIVE WINDOWS', timeout=12000)
        p.locator('[data-mode="deep"]').click()
        self.expect(p.locator('.preview-label')).to_contain_text('LIVE WINDOWS', timeout=12000)
        p.locator('#ignoredInclusionDetails summary').click()
        p.locator('#ignoredFilePaths').fill('src/a.py')
        p.locator('#ignoredPreviewButton').click()
        self.expect(p.locator('#ignoredReviewResults')).to_contain_text('Review digest', timeout=12000)
        self.assertFalse(p.locator('#ignoredConsentRow').is_hidden())
        p.locator('#ignoredFilePaths').fill('src/b.py')
        self.assertTrue(p.locator('#ignoredConsentRow').is_hidden())
        self.assertTrue(p.locator('#ignoredReviewResults').is_hidden())
        p.locator('#projectList [data-project="Beta-App"]').click()
        self.assertTrue(p.locator('#ignoredConsentRow').is_hidden())
        self.assertEqual([],self.errors)

    def test_structure_and_theme(self):
        p=self.page
        self.expect(p.locator('.preview-label')).to_contain_text('LIVE WINDOWS', timeout=12000)
        self.expect(p.locator('#pageTitle')).to_have_text('Structure Map')
        p.locator('#themeButton').click()
        self.assertEqual('light',p.locator('html').get_attribute('data-theme'))
        p.locator('#previewButton').click()
        self.expect(p.locator('#resultBody')).to_contain_text('Structure map created', timeout=12000)
        self.expect(p.locator('#resultBody .artifact b').first).to_have_text('DEVELOPMENT-MAP.md')
        self.assertIn('Verified outputs',p.locator('#resultBody').inner_text())
        self.assertEqual([],self.errors)

    def test_context_capture_after_typing_ignored_paths(self):
        p = self.page
        self.expect(p.locator('.preview-label')).to_contain_text('LIVE WINDOWS', timeout=12000)
        p.locator('[data-mode="deep"]').click()
        self.expect(p.locator('#projectCount')).to_contain_text('2 of 2')
        p.locator('#ignoredInclusionDetails summary').click()
        p.locator('#ignoredFilePaths').fill('src/private.py')
        p.locator('[data-capture="context"]').click()
        self.assertTrue(p.locator('#ignoredInclusionDetails').is_hidden())
        diffs = p.locator('[data-setting="includeDiffs"]')
        self.assertTrue(diffs.is_disabled())
        self.assertFalse(diffs.is_checked())
        p.locator('#previewButton').click()
        self.expect(p.locator('#resultBody')).to_contain_text('Context-only', timeout=12000)
        self.assertIn('-NoDiffs', self.b.h.job.args)
        p.locator('[data-capture="source"]').click()
        self.assertTrue(diffs.is_checked() and diffs.is_enabled())
        self.assertNotIn('-IncludeIgnoredPathsText', self.b.h.job.args)

    def test_workspace_run_preserves_last_actual_project(self):
        p = self.page
        self.expect(p.locator('.preview-label')).to_contain_text('LIVE WINDOWS', timeout=12000)
        p.locator('[data-mode="deep"]').click()
        self.expect(p.locator('#projectCount')).to_contain_text('2 of 2')
        p.locator('#projectList [data-project="Beta-App"]').click()
        p.locator('#previewButton').click()
        self.expect(p.locator('#recentProject')).to_contain_text('Beta-App', timeout=12000)
        p.locator('[data-mode="structure"]').click()
        p.locator('#previewButton').click()
        self.expect(p.locator('#resultBody')).to_contain_text('Structure map created', timeout=12000)
        p.locator('[data-mode="deep"]').click()
        self.expect(p.locator('#recentProject')).to_contain_text('Beta-App')

        self.assertEqual(p.locator('[data-open-artifact]').count(), 0)

    def test_discovery_failure_does_not_disable_workspace(self):
        p = self.page
        p.route('**/api/projects', lambda route: route.fulfill(status=422, json={'error':'Discovery timed out'}))
        p.reload()
        self.expect(p.locator('.preview-label')).to_contain_text('LIVE WINDOWS')
        p.locator('[data-mode="deep"]').click()
        self.expect(p.locator('#projectCount')).to_contain_text('unavailable')
        self.assertTrue(p.locator('#previewButton').is_disabled())
        p.locator('[data-mode="structure"]').click()
        p.locator('#previewButton').click()
        self.expect(p.locator('#resultBody')).to_contain_text('Structure map created', timeout=12000)

    def test_missing_backend_disabled(self):
        p=self.page
        self.b.h.root=self.b.base/'missing-development'
        p.reload()
        self.expect(p.locator('.preview-label')).to_contain_text('LIVE WINDOWS', timeout=12000)
        self.assertTrue(p.locator('#previewButton').is_disabled())
        self.assertIn('Backend unavailable',p.locator('#resultBody').inner_text())
        self.assertEqual([],self.errors)

if __name__=='__main__':unittest.main()
