"""Downloads are free: never behind a sign-in, whatever an old setting says."""
from unittest import mock

from dopplesite import hhauth, settings

from .test_site import Base


class DownloadingTests(Base):
    def test_no_sign_in_even_with_the_old_setting_on(self):
        with mock.patch.object(settings, 'flag', lambda k, *a: k == 'DOWNLOADS_REQUIRE_SIGNIN'), \
                mock.patch.object(hhauth, 'enabled', lambda: True):
            r = self.c.get('/download/windows')
        self.assertNotIn('/auth/happyhacks', r.headers.get('Location', ''))

    def test_downloading_page_starts_the_download(self):
        r = self.c.get('/downloading/windows')
        self.assertEqual(r.status_code, 200)
        html = r.get_data(as_text=True)
        self.assertIn('url=/download/windows', html)
        self.assertIn('Your download is starting', html)
        self.assertIn('HappyHacks Virtual Camera', html)

    def test_download_buttons_go_to_getting_started(self):
        html = self.c.get('/').get_data(as_text=True)
        self.assertIn('/get-started/windows', html)
        self.assertNotIn('href="/download/', html)
        self.assertEqual(self.c.get('/get-started/windows').status_code, 200)
