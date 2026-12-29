import unittest
from api.index import extract_fields, app
class ExtractionTests(unittest.TestCase):
    def test_invoice(self):
        fields = extract_fields("Invoice No: INV-123\nDate: 12/12/2026\nGrand Total: INR 1200.50")
        self.assertEqual(fields['invoice_number'], 'INV-123')
        self.assertEqual(fields['total'], '1200.50')
    def test_missing(self):
        self.assertEqual(extract_fields('hello')['total'], '')
    def test_no_file(self):
        self.assertEqual(app.test_client().post('/api/extract').status_code, 400)
    def test_invoice_number_stays_on_its_line(self):
        for label in ('Invoice Notes: paid', 'Invoice No:\nDate: 12/12/2026'):
            with self.subTest(label=label):
                self.assertEqual(extract_fields(label)['invoice_number'], '')

    def test_real_number_after_notes(self):
        for label in ('Invoice No. 42/B', 'Invoice #42/B', 'Invoice Number: 42/B'):
            fields = extract_fields('Invoice Notes: paid\n' + label)
            self.assertEqual(fields['invoice_number'], '42/B')


    def test_invoice_date_has_priority(self):
        fields = extract_fields('Due Date: 01/02/2027\nDate: 30/12/2026\nInvoice Date: 29/12/2026')
        self.assertEqual(fields['date'], '29/12/2026')

    def test_unrelated_dates_do_not_become_invoice_dates(self):
        for text in ('Delivery Date: 01/01/2027', 'Due Date: 01/01/2027', 'Date:\n2027-01-01'):
            with self.subTest(text=text):
                self.assertEqual(extract_fields(text)['date'], '')

    def test_standalone_date_fallback(self):
        self.assertEqual(extract_fields('  Date : 2026-12-28')['date'], '2026-12-28')


    def test_grand_total_has_priority_over_earlier_amounts(self):
        text = 'Total: 1000\nAmount Due: 200\nGRAND   TOTAL: ₹1,180.00'
        self.assertEqual(extract_fields(text)['total'], '1,180.00')

    def test_payable_and_currency_fallbacks(self):
        text = 'Total: 5\r\nTotal Payable: Rs. 1,02,300.50\r\n'
        self.assertEqual(extract_fields(text)['total'], '1,02,300.50')
        self.assertEqual(extract_fields('Amount due: $12.35')['total'], '12.35')

    def test_empty_total_cannot_consume_an_unrelated_line(self):
        for text in ('Total:\n1234', 'Total: ,,,', 'Subtotal: 500'):
            self.assertEqual(extract_fields(text)['total'], '')


if __name__ == '__main__':
    unittest.main()
