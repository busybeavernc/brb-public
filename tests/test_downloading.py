"""Signing in to download lands on a BRB page that starts the download (not on the sign-in code page)."""
from unittest import mock

from dopplesite import hhauth, settings

from .test_site import Base


class DownloadingTests(Base):
    def test_sign_in_returns_to_the_downloading_page(self):
        with mock.patch.object(settings, 'flag', lambda k, *a: k == 'DOWNLOADS_REQUIRE_SIGNIN'), \
                mock.patch.object(hhauth, 'enabled', lambda: True):
            r = self.c.get('/download/windows')
        self.assertEqual(r.status_code, 303)
        self.assertIn('next=/downloading/windows', r.headers['Location'])

    def test_downloading_page_starts_the_download(self):
        with mock.patch.object(settings, 'flag', lambda k, *a: False):
            r = self.c.get('/downloading/windows')
        self.assertEqual(r.status_code, 200)
        html = r.get_data(as_text=True)
        self.assertIn('url=/download/windows', html)
        self.assertIn('Your download is starting', html)
