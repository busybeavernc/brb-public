"""Sales tax at checkout: NC buyers pay their county's rate (when switched on), everyone else none."""
import os
from decimal import Decimal
from unittest import mock

from dopplesite import salestax, settings, square

from .test_site import Base


class QuoteTests(Base):
    extra_env = {'SALES_TAX': 'on', 'SQUARE_CHECKOUT': 'card', 'SQUARE_SANDBOX_ACCESS_TOKEN': 't', 'SQUARE_SANDBOX_APPLICATION_ID': 'a'}

    def test_nc_zip_picks_the_county_rate(self):
        q = salestax.quote('NC', '27514')                 # Chapel Hill
        self.assertEqual((q['county'], q['rate']), ('Orange', Decimal('7.5')))
        self.assertIn('Orange County, 7.5%', q['label'])
        self.assertEqual(salestax.quote('nc', '27401')['rate'], Decimal('6.75'))   # Greensboro
        self.assertEqual(salestax.quote('NC', '27262', county='Davidson')['county'], 'Davidson')   # buyer's choice wins

    def test_other_states_and_off(self):
        self.assertEqual(salestax.quote('VA', '')['rate'], 0)
        self.assertEqual(salestax.quote('XX')['rate'], 0)
        with mock.patch.dict(os.environ, {'SALES_TAX': 'off'}):
            self.assertEqual(salestax.quote('NC', '')['rate'], 0)
            self.assertEqual(salestax.quote('')['state'], '')

    def test_bad_input(self):
        for args in (('',), ('ZZ',), ('NC', '123'), ('NC', '90210')):
            with self.assertRaises(ValueError):
                salestax.quote(*args)

    def test_rate_overrides(self):
        self.assertEqual(salestax.parse_rates('wake county: 7.5%\n\n Durham:7.75'), 'Wake: 7.5\nDurham: 7.75')
        with self.assertRaises(ValueError):
            salestax.parse_rates('Atlantis: 5')
        with mock.patch.dict(os.environ, {'NC_TAX_RATES': 'Wake: 7.5'}):
            settings._saved['at'] = 0
            self.assertEqual(salestax.quote('NC', '27601')['rate'], Decimal('7.5'))

    def test_tax_cents_rounds_half_up(self):
        self.assertEqual(salestax.tax_cents(5988, Decimal('6.75')), 404)
        self.assertEqual(salestax.tax_cents(999, Decimal('7.25')), 72)


class LinkCheckoutTests(Base):
    """Square's own checkout page: no tax (it can't depend on the address); tax needs card checkout."""
    extra_env = {'SALES_TAX': 'on', 'SQUARE_SANDBOX_ACCESS_TOKEN': 't', 'SQUARE_SANDBOX_LOCATION_ID': 'L1'}

    def test_tax_is_off_without_card_checkout(self):
        self.assertFalse(salestax.enabled())
        self.assertEqual(salestax.quote('NC', '')['rate'], 0)

    def test_promo_check_ignores_tax(self):
        orders = {'O1': {'total_money': {'amount': 8954}, 'total_tax_money': {'amount': 566}}}   # $83.88 + tax

        def fake(method, path, body=None):
            return {'order': orders[path.rsplit('/', 1)[1]]}
        with mock.patch.object(square, 'call', fake):
            self.assertFalse(square._will_bill_too_little({'order_template_id': 'O1'}, 8388))
            orders['O1'] = {'total_money': {'amount': 6392}, 'total_tax_money': {'amount': 404}}   # promo + tax
            self.assertTrue(square._will_bill_too_little({'order_template_id': 'O1'}, 8388))


class BillingTests(Base):
    extra_env = {'SALES_TAX': 'on', 'SQUARE_CHECKOUT': 'card', 'SQUARE_SANDBOX_ACCESS_TOKEN': 't', 'SQUARE_SANDBOX_APPLICATION_ID': 'a'}
    OK = {'name': 'Pat Lee', 'address': '1 Main St', 'city': 'Raleigh', 'country': 'US', 'state': 'NC', 'zip': '27601'}

    def test_us_address_sets_the_tax(self):
        b, where = salestax.billing(self.OK)
        self.assertEqual((b['county'], where['rate']), ('Wake', Decimal('7.25')))
        b, where = salestax.billing({**self.OK, 'state': 'VA', 'zip': '22201-1234'})
        self.assertEqual((b['zip'], where['rate']), ('22201', 0))

    def test_abroad_has_no_tax(self):
        b, where = salestax.billing({**self.OK, 'country': 'CA', 'state': '', 'zip': 'K1A 0B1', 'city': 'Ottawa'})
        self.assertEqual((where['state'], where['rate']), ('XX', 0))

    def test_missing_fields(self):
        for k in ('name', 'address', 'city', 'state', 'zip'):
            with self.assertRaises(ValueError):
                salestax.billing({**self.OK, k: ''})


class PageTests(Base):
    extra_env = {'SALES_TAX': 'on', 'SQUARE_CHECKOUT': 'card', 'SQUARE_SANDBOX_ACCESS_TOKEN': 't', 'SQUARE_SANDBOX_APPLICATION_ID': 'a'}

    def test_tax_data_and_faq(self):
        d = self.c.get('/license/tax-data').get_json()
        self.assertEqual(d['zips']['27514'], 'Orange')
        self.assertEqual(d['rates']['Mecklenburg'], '8.25')
        self.assertIn('Do you charge sales tax?', self.c.get('/').get_data(as_text=True))
