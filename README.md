# SkillMatch | Résumé keyword analyzer

[Try the browser demo](https://ayogitha10-sys.github.io/resume-keyword-analyzer/) · [Beginner walkthrough and interview questions](LESSON.md)

Upload a text PDF, DOCX or TXT file (5 MB maximum, 12 PDF pages, 30,000 extracted characters) or compare pasted text from a job description and a résumé. The app highlights shared, missing and additional skills. Expand any job skill to inspect the first matching line. Three fictional examples cover data analysis, ML engineering and data engineering.

![Data analyst example with four of six skills matched](overview.png)

## One-minute experiment

Load Data analyst. The example matches Python, SQL, Pandas and Power BI. Excel and Statistics are missing. Git is extra. Add Excel to the fictional résumé and analyze again. The percentage rises from 66.7% to 83.3%. Repeat Excel and it stays at 83.3%.

![ML and machine learning appear under one skill](evidence.png)

## How it works

Python normalizes punctuation and case, maps aliases to standard names and compares distinct skill sets. The numerator counts matches and the denominator counts recognized job skills. Unknown requirements are ignored unless added as extra keywords. No recognized job skills gives N/A. A recognized job skill with no matches gives 0%.

This is a transparent text comparison. It cannot verify competence, understand negation, infer required versus optional skills, or predict an employer's screening decision. Phrases must occur on one line. Only add truthful claims to your résumé.

## ATS readiness estimate

This is a practice rubric, not a vendor ATS result. Keyword points equal 60 times the fraction of matched job skills, rounded to an integer. The other 40 points check email (5), skills heading (5), education heading (5), projects or experience (10), a recognized action verb (5) and evidence of scale (10). Without recognized job skills only the checks out of 40 apply. This cannot assess visual formatting or judge whether a skill claim is true.

Python runs the matching, section detection and scoring. docs/reader.js handles browser files using bundled PDF.js 6.5.438 and fflate 0.8.4 for DOCX. Licences are in docs. Text extraction and editing do not need an upload server.

## Privacy and deployment

Review the extracted text and editable rows before analyzing. Scanned pages need OCR first. Multi-column text, headers and tables may not extract in order. Remove personal details. The application runs in the browser without an upload, database, API key or analytics script. Reload to start again. All screenshots use fictional inputs. Public hosting uses GitHub Pages from main/docs. The bundled Brython runtime executes Python in the browser. Its licence is in docs/BRYTHON-LICENSE.txt.

## Run locally

Use Python 3.11 or later. Run each command from the project folder. No pip install is needed.

```sh
python -m unittest -v
python build.py
python -m http.server 8000 --bind 127.0.0.1 --directory docs
```

Open http://127.0.0.1:8000/ and press Ctrl+C in the terminal to stop. Use HTTP for PDF module loading.

- analyzer.py contains matching and scoring, independent of the browser.
- ui.py connects browser controls to the analyzer using Brython.
- layout.html provides the document structure and styling.
- build.py combines the source files into docs/index.html. Regenerate after edits.
- test_analyzer.py contains 15 standard-library tests, including a documented false positive.
