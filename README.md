# DocuMind

Python Flask + pypdf backend with a responsive royal-blue/silver CSS 3D interface. Extracts common invoice fields from selectable PDF text, allows manual correction, and exports CSV.

Deploy on Vercel with the included configuration. Python dependencies are in requirements.txt. Run tests with `python -m unittest discover -s tests` after installing dependencies. For local development run `vercel dev` (Vercel CLI).

Limits: 3 MB client upload, 50 pages, no OCR or encrypted PDFs. Regex extraction is heuristic and does not infer arbitrary tables. Documents are transmitted to the server for processing; no application-level storage or accounts are provided. Review extracted values before use.
