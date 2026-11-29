"""Card checkout on our own page: card saved, subscription made through the API (no checkout order), tax on it."""
from unittest import mock

from dopplesite import licenses, mailer, square

from .test_site import Base


class CardCheckoutTests(Base):
    extra_env = {'SQUARE_ENVIRONMENT': 'sandbox', 'SQUARE_SANDBOX_ACCESS_TOKEN': 't', 'SQUARE_SANDBOX_LOCATION_ID': 'L1',
                 'SQUARE_SANDBOX_APPLICATION_ID': 'sandbox-sq0idb-test', 'SQUARE_CHECKOUT': 'card', 'SALES_TAX': 'on'}
    invoice_status = 'PAID'

    def setUp(self):
        super().setUp()
        self.calls = []

        def fake(method, path, body=None):
            self.calls.append((method, path, body))
            if path == '/v2/customers/search':
                return {}
            if path == '/v2/customers':
                return {'customer': {'id': 'C1'}}
            if path == '/v2/cards':
                return {'card': {'id': 'ccof:1'}}
            sub = {'id': 'S1', 'status': 'ACTIVE', 'customer_id': 'C1', 'plan_variation_id': 'VAR1',
                   'charged_through_date': '2027-11-28', 'invoice_ids': ['I1']}
            if path == '/v2/subscriptions' or path == '/v2/subscriptions/S1':
                return {'subscription': sub}
            if path == '/v2/invoices/I1':
                return {'invoice': {'id': 'I1', 'status': self.invoice_status}}
            if method == 'POST' and (path.endswith('/cancel') or path.endswith('/disable')):
                return {}
            if method == 'GET':
                return {}
            raise AssertionError(path)
        for p in (mock.patch.object(square, 'call', fake),
                  mock.patch.object(square, '_variation_id_for',
                                    lambda o: square._remember('VAR1', o, square._spec(o['phases'])) or 'VAR1')):
            p.start()
            self.addCleanup(p.stop)
        self.sign_in_with_hh({'id': 9, 'email': 'buyer@example.com', 'email_verified': True, 'name': 'Bea Buyer'})
        with self.c.session_transaction() as s:
            self.csrf = s['csrf']

    NC = {'name': 'Bea Buyer', 'address': '1 Fayetteville St', 'city': 'Raleigh', 'country': 'US', 'state': 'NC',
          'zip': '27601'}
    VA = {**NC, 'state': 'VA', 'zip': '22201', 'city': 'Arlington'}

    def pay(self, billing=None, **extra):
        return self.c.post('/license/pay', json={'csrf': self.csrf, 'plan': 'annual', 'token': 'cnon:ok',
                                                 'consent': True, 'billing': billing or self.VA, **extra})

    def test_form_goes_to_our_page_with_square_card_fields(self):
        r = self.c.post('/license/subscribe', data={'csrf': self.csrf, 'plan': 'annual'})   # no questions first
        self.assertEqual(r.status_code, 303)
        self.assertIn('/license/pay?plan=annual', r.headers['Location'])
        page = self.c.get('/license/pay?plan=annual')
        html = page.get_data(as_text=True)
        csp = page.headers['Content-Security-Policy']
        self.assertIn('https://sandbox.web.squarecdn.com', csp)
        self.assertIn("'nonce-", csp)
        self.assertNotIn("'unsafe-inline' https://sandbox.web.squarecdn.com/v1", csp)
        self.assertIn('sandbox.web.squarecdn.com/v1/square.js', html)
        self.assertIn('Billing address', html)
        self.assertIn('I authorize Busy Beaver Group LLC', html)
        self.assertIn('Due today', html)
        q = self.c.post('/license/pay/quote?plan=annual', json={'country': 'US', 'state': 'NC', 'zip': '27601'}).get_json()
        self.assertEqual(q['county'], 'Wake')
        self.assertGreater(q['tax'], 0)
        self.assertEqual(self.c.post('/license/pay/quote?plan=annual', json={'country': 'GB', 'zip': 'SW1'}).get_json()['tax'], 0)

    def test_nc_buyer_gets_key_with_tax_on_the_subscription(self):
        mailer.sent.clear()
        r = self.pay(self.NC)
        self.assertEqual(r.status_code, 200, r.get_data(as_text=True))
        self.assertTrue(r.get_json()['key'])
        sub_body = [b for m, p, b in self.calls if p == '/v2/subscriptions'][0]
        self.assertEqual(sub_body['tax_percentage'], '7.25')
        self.assertEqual((sub_body['card_id'], sub_body['customer_id']), ('ccof:1', 'C1'))
        self.assertNotIn('order_template_id', sub_body)
        card_body = [b for m, p, b in self.calls if p == '/v2/cards'][0]['card']
        self.assertEqual(card_body['cardholder_name'], 'Bea Buyer')
        self.assertEqual(card_body['billing_address']['postal_code'], '27601')
        lic = licenses.db().execute('SELECT * FROM licenses WHERE square_subscription_id=?', ('S1',)).fetchone()
        self.assertEqual(lic['status'], 'active')
        self.assertEqual(len([m for m in mailer.sent if 'buyer@example.com' in m['to']]), 1)   # one confirmation

    def test_out_of_state_has_no_tax_and_consent_is_required(self):
        self.assertEqual(self.pay(consent=False).status_code, 400)
        self.assertEqual(self.pay({**self.VA, 'address': ''}).status_code, 400)
        self.assertEqual(self.pay().status_code, 200)
        self.assertNotIn('tax_percentage', [b for m, p, b in self.calls if p == '/v2/subscriptions'][0])

    def test_declined_first_charge_cancels_and_revokes(self):
        self.invoice_status = 'FAILED'
        r = self.pay()
        self.assertEqual(r.status_code, 402)
        self.assertIn('declined', r.get_json()['error'])
        self.assertIn(('POST', '/v2/subscriptions/S1/cancel', {}), self.calls)
        lic = licenses.db().execute('SELECT status FROM licenses WHERE square_subscription_id=?', ('S1',)).fetchone()
        self.assertEqual(lic['status'], 'revoked')

    def test_switched_off_uses_square_checkout_page(self):
        with mock.patch.dict('os.environ', {'SQUARE_CHECKOUT': 'link'}):
            from dopplesite import settings
            settings._saved['at'] = 0
            self.assertFalse(square.card_checkout_on())
            self.assertEqual(self.c.get('/license/pay').status_code, 303)


class GoogleAddressTests(CardCheckoutTests):
    extra_env = {**CardCheckoutTests.extra_env, 'GOOGLE_MAPS_KEY': 'AIza-test'}

    def test_suggestions_load_only_with_a_key(self):
        page = self.c.get('/license/pay?plan=annual')
        html, csp = page.get_data(as_text=True), page.headers['Content-Security-Policy']
        self.assertIn('maps.googleapis.com/maps/api/js?key=AIza-test', html)
        self.assertIn('Powered by Google', html)
        self.assertIn('https://places.googleapis.com', csp)
        self.assertIn('https://maps.googleapis.com', csp.split('script-src')[1].split(';')[0])

    def test_no_key_no_google(self):
        with mock.patch.dict('os.environ', {'GOOGLE_MAPS_KEY': ''}):
            from dopplesite import settings
            settings._saved['at'] = 0
            page = self.c.get('/license/pay?plan=annual')
            self.assertNotIn('maps.googleapis.com', page.get_data(as_text=True))
            self.assertNotIn('google', page.headers['Content-Security-Policy'])


class DiscountTests(CardCheckoutTests):
    extra_env = {**CardCheckoutTests.extra_env, 'PROMO_ENDS': '2099-12-31', 'PROMO_NAME': 'Holiday special'}

    def test_special_shows_as_a_discount_line(self):
        html = self.c.get('/license/pay?plan=annual').get_data(as_text=True)
        self.assertIn('Holiday special', html)
        self.assertIn('&minus;$24.00', html)
        self.assertIn('first year only', html)
        self.assertIn('$83.88', html)
        monthly = self.c.get('/license/pay?plan=monthly').get_data(as_text=True)
        self.assertNotIn('&minus;', monthly)
