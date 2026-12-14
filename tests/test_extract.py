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
if __name__ == '__main__':
    unittest.main()
