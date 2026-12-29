from flask import Flask, request, jsonify
from pypdf import PdfReader
from io import BytesIO
import re
app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 4 * 1024 * 1024

def extract_fields(text):
    patterns = {
        'invoice_number': r'(?im)\binvoice[^\S\r\n]*(?:number\b|no\b\.?|#)[^\S\r\n]*[:#]?[^\S\r\n]*([\w/-]+)',
        'date': r'(?im)^[ \t]*date[ \t]*:?[ \t]*(\d{1,4}[-/.]\d{1,2}[-/.]\d{2,4})\b',
        'gstin': r'(?i)\b\d{2}[A-Z]{5}\d{4}[A-Z][A-Z0-9]Z[A-Z0-9]\b',
        'total': r'(?im)^[ \t]*(grand[ \t]+total|amount[ \t]+due|total[ \t]+payable|total)[ \t]*:?[ \t]*(?:INR|USD|Rs\.?|₹|\$)?[ \t]*(\d+(?:,\d+)*(?:\.\d{1,2})?)[ \t]*\r?$',
        'email': r'(?i)\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b'
    }
    result = {}
    for key, pattern in patterns.items():
        if key == 'total':
            # A partial amount due can differ from the full invoice total.
            priority = ['grand total', 'total payable', 'amount due', 'total']
            matches = re.finditer(pattern, text)
            best = min(matches, default=None, key=lambda m: priority.index(
                ' '.join(m.group(1).lower().split())))
            result[key] = best.group(2) if best else ''
            continue
        if key == 'date':
            # Prefer the labeled issue date even when a different date is listed first.
            match = re.search(r'(?im)\binvoice[ \t]+date[ \t]*:?[ \t]*(\d{1,4}[-/.]\d{1,2}[-/.]\d{2,4})\b', text)
            if not match:
                match = re.search(pattern, text)
        else:
            match = re.search(pattern, text)
        result[key] = (match.group(1) if match.lastindex else match.group()) if match else ''
    return result

@app.errorhandler(413)
def too_large(error):
    return jsonify(error='File exceeds upload limit'), 413

@app.post('/api/extract')
def extract():
    f = request.files.get('file')
    if not f:
        return jsonify(error='Select a PDF'), 400
    data = f.read(3_000_001)
    if len(data) > 3_000_000:
        return jsonify(error='PDF exceeds 3 MB limit'), 413
    if not data.startswith(b'%PDF-'):
        return jsonify(error='Invalid PDF'), 400
    try:
        reader = PdfReader(BytesIO(data))
        if reader.is_encrypted or len(reader.pages) > 50:
            return jsonify(error='Encrypted PDFs and PDFs over 50 pages are unsupported'), 400
        text = '\n'.join(page.extract_text() or '' for page in reader.pages)
        if not text.strip():
            return jsonify(error='No selectable text; OCR is not supported'), 422
        return jsonify(fields=extract_fields(text), pages=len(reader.pages), text=text[:100000])
    except Exception:
        return jsonify(error='Unable to read this PDF'), 422

if __name__ == '__main__':
    app.run(port=8000)
