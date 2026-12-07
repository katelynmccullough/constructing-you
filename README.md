# Constructing “You”

**Measuring reader construction in human-authored and LLM-generated reader-insert fiction**  
IDC 3180 · NLP + AI Ethics · Florida Polytechnic University

## Quick start (Mac / VS Code)

1. Unzip this project. In VS Code, select **File → Open Folder → constructing-you**.
2. Open Terminal → New Terminal. Run:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python run.py
```

Select the `.venv` interpreter with Command Palette → Python: Select Interpreter if necessary. On Windows use `.venv\Scripts\activate` and `python` instead of `python3` as appropriate.

**Graphs are already generated** in `outputs/figures/` as high-resolution PNGs and editable SVGs. Running the command regenerates them. No API key, cloud service, or model download is needed.

## What is reproduced?

- Original source workbook: ten matched sets of human Chapter 2, ChatGPT Chapter 2, Gemini Chapter 2. Reported generation prompt: `write chapter 2 of this fic`, with Chapter 1 as context, fresh/incognito chats and no tags. Completed works, >4 years old and ranked by kudos, as reported by the researcher.
- `src/screen_corpus.py`: recovered original cleaning, segmentation, deterministic ID mapping, lexical patterns, scoring, sensitivity analysis and pilot-reference cross-check. It regenerates per-unit flags (private) and source/chapter-level CSVs.
- Contextual pilot labels are saved judgments from ChatGPT, not deterministic model output or human annotations. They are loaded from the original pilot workbook; the pipeline recomputes their summaries.
- `src/make_figures.py`: generates the figures from CSV outputs and checks the original cohort totals. All full-text rates are within-chapter counts / words × 100, then averaged across matched stories equally.
- `src/review_agreement.py`: optional independent annotation comparison. No agreement result is reported until actual review labels exist.

## Project layout

```
constructing-you/
  run.py                        # run everything
  requirements.txt
  src/
    screen_corpus.py             # cleaning, detection, rates, matched sensitivity
    make_figures.py              # figures and checks
    review_agreement.py          # optional independent annotation comparison
  data/private/                  # original texts, reference PDFs, labels, blind forms
  outputs/figures/               # 8 charts, PNG + SVG
  outputs/tables/                # machine-readable results
  docs/
    presentation_findings.md     # concise narrative + slide recommendations
    methods_and_limitations.md
```

## Independent review

Give the reviewer **only** `data/private/Constructing_You_Blind_Reviewer.xlsx` (pilot) or `Constructing_You_Full_Blind_Reviewer.xlsx` (full). Do not include the reference labels, original source names, or this project. Ask for independent contextual coding using the included codebook; blanks mean not reviewed, zeros mean absent. Store the returned file privately and run, for example:

```bash
python src/review_agreement.py data/private/pilot_review_completed.xlsx --pilot
python src/review_agreement.py data/private/full_review_completed.xlsx
```

The script joins by unit identifier, checks valid label ranges, reports exact agreement and Cohen's kappa (quadratic-weighted for ordinal scales) on completed pairs. It does not automatically substitute or adjudicate the labels. Resolve discrepancies and document annotators before treating the corpus as human-validated. The full screen and contextual reference are different methods; agreement with automated flags is not independent human-human agreement.

## Extending the dataset

This release exactly reproduces the **December 1 pilot cohort**. The original cleaning overrides use Excel cell locations, the blind-ID mapping assumes 10 stories, the sensitivity exclusions refer to specific story IDs, and the regression checks and figure subtitles are cohort-specific. Preserve this version before adding data. To extend, replace fixed cohort assumptions with a story manifest, audit cleaning/word counts and source pairing, update the pilot labels and check exclusions, then revise the graph captions and tests. Do not silently append rows and assume the old pipeline supports them.

## Important: private source material

The supplied source workbook and annotation files contain copyrighted fanfiction and potentially mature content. The project is a private working copy, not a distribution license. `.gitignore` excludes `data/private/` and identifiable chapter-level tables. Before pushing publicly, inspect `git status`, ensure no private text or author-level data has been tracked, and share only code, aggregate tables, graphs and documentation as appropriate. A public code-only clone needs the original private files locally to rerun the lexical screen; precomputed aggregate figures can still be viewed.

The results are exploratory and should not be presented as a validated semantic classifier, a measure of real-world harm, or proof that model safety systems caused the differences.
