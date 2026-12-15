# DocuMind

Reduce repetitive transcription of common invoice fields from selectable-text PDFs.

## Overview and existing setup

Python Flask + pypdf backend with a responsive royal-blue/silver CSS 3D interface. Extracts common invoice fields from selectable PDF text, allows manual correction, and exports CSV.

Deploy on Vercel with the included configuration. Python dependencies are in requirements.txt. Run tests with `python -m unittest discover -s tests` after installing dependencies. For local development run `vercel dev` (Vercel CLI).

Limits: 3 MB client upload, 50 pages, no OCR or encrypted PDFs. Regex extraction is heuristic and does not infer arbitrary tables. Documents are transmitted to the server for processing; no application-level storage or accounts are provided. Review extracted values before use.

## Technology stack

Python, Flask, pypdf, regex, HTML/CSS/JavaScript.

## System architecture

```mermaid
flowchart TD
    N0["Upload PDF from browser"] --> N1
    N1["Flask extraction endpoint"] --> N2
    N2["Page and upload constraints"] --> N3
    N3["pypdf text and regex extraction"] --> N4
    N4["Editable fields and CSV download"]
```

## Application workflow

```mermaid
flowchart LR
    N0["Choose a non-sensitive invoice PDF"] --> N1
    N1["Send file to Flask endpoint"] --> N2
    N2["Extract common invoice fields"] --> N3
    N3["Review and correct values"] --> N4
    N4["Download CSV"]
```

## How to use

1. Choose a non-sensitive invoice PDF.
2. Send file to Flask endpoint.
3. Extract common invoice fields.
4. Review and correct values.
5. Download CSV.

## Project structure

```text
documind/
├── README.md
├── api
├── public
├── requirements.txt
├── tests
└── vercel.json
```

## Suggested verification checklist

- [ ] Use a synthetic selectable-text invoice PDF.
- [ ] Manually compare extracted fields with document.
- [ ] Check invalid or oversized file handling.
- [ ] Run python -m unittest discover -s tests.

This is a reproducible checklist for local verification; the documentation update does not claim that these tests were executed.

## Repository and portfolio

[Source code](https://github.com/Harsh496-rajput/documind) · [Harsh Raj portfolio](https://www.harshrajportfolio.in/)
