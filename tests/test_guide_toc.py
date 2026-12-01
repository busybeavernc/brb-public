import os
import re
import tempfile
import unittest
from unittest import mock

from dopplesite import create_app, releases, users
from tests.test_site import RELEASE

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class GuideToc(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.env = mock.patch.dict(os.environ, {'DATA_DIR': self.tmp.name, 'SECRET_KEY': 'test-secret',
                                                'UPDATES_DIR': self.tmp.name, 'NO_AUTO_BACKUP': '1'})
        self.env.start()
        users.reset()
        self.rel = mock.patch.object(releases, '_fetch', return_value=RELEASE)
        self.rel.start()
        releases.reset()
        self.c = create_app().test_client()

    def tearDown(self):
        self.rel.stop()
        self.env.stop()
        users.reset()
        self.tmp.cleanup()

    def test_contents_panel_links_install_and_each_setting(self):
        html = self.c.get('/guide').get_data(as_text=True)
        self.assertIn('class="toc"', html)
        for anchor in ('install-windows', 'install-mac', 'quick-start', 'set-hide-share', 'set-loop-length', 'set-voice'):
            self.assertIn(f'href="#{anchor}"', html)
            self.assertIn(f'id="{anchor}"', html)
        self.assertLess(html.index('href="#install"'), html.index('href="#quick-start"'))

    def test_every_guide_picture_exists(self):
        text = open(os.path.join(ROOT, 'GUIDE.md'), encoding='utf-8').read()
        pics = re.findall(r'\]\((/static/guide/[^)]+)\)', text)
        self.assertTrue(pics)
        for p in pics:
            self.assertTrue(os.path.exists(os.path.join(ROOT, p.lstrip('/'))), p)
            self.assertEqual(self.c.get(p).status_code, 200, p)

    def test_legal_pages_have_no_contents_panel(self):
        self.assertNotIn('class="toc"', self.c.get('/eula').get_data(as_text=True))
