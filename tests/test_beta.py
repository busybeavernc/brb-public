"""Beta features: the app learns which to show from the license status; Admin switches them."""
import hashlib

from .test_site import Base

DEV = {'device_id': hashlib.sha256(b'beta').hexdigest(), 'device_name': 'PC', 'platform': 'windows', 'app_version': '1.0.147'}


class BetaTests(Base):
    def test_status_carries_flags_and_admin_switches_them(self):
        d = self.c.post('/api/v1/license/status', json=DEV).get_json()
        self.assertEqual(d['beta'], {'face_guide': True, 'name_alerts': True, 'align_assist': True, 'edges': True})
        self.c.post('/admin/login', data={'password': 'test-pw'})
        with self.c.session_transaction() as s:
            tok = s.get('admin_csrf') or s.get('csrf') or ''
        r = self.c.post('/admin/api/beta', json={'face_guide': True, 'name_alerts': False, 'align_assist': False, 'edges': True},
                        headers={'X-CSRF-Token': tok})
        self.assertEqual(r.status_code, 200, r.get_data(as_text=True))
        from dopplesite import settings
        settings._saved['at'] = 0
        d = self.c.post('/api/v1/license/status', json=DEV).get_json()
        self.assertEqual(d['beta'], {'face_guide': True, 'name_alerts': False, 'align_assist': False, 'edges': True})
        self.assertIn('Beta features', self.c.get('/admin').get_data(as_text=True))

    def test_feedback_link_prefills_the_support_form(self):
        html = self.c.get('/support?topic=beta&subject=Beta+feedback%3A+Name+alerts').get_data(as_text=True)
        self.assertIn('value="Beta feedback: Name alerts"', html)
        self.assertIn('value="beta" selected', html)
        self.assertIn('Are any features still being improved?', self.c.get('/').get_data(as_text=True))
