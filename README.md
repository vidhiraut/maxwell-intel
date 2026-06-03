# Maxwell Intel

Analyze member feedback for private members clubs — fully offline.

## The Problem

Private members clubs operate on gut instinct. Managers skim a few comment cards, talk to the loudest members, and miss the signal buried in dozens or hundreds of feedback entries. There is no intelligence layer — no way to systematically surface sentiment, detect churn risk, or spot recurring themes before they become problems.

## What This Tool Does

Maxwell Intel reads a text file of member reviews (one per line) and runs fully offline analysis using VADER sentiment scoring and keyword matching to extract:

- **Overall sentiment** — positive, neutral, or negative
- **Churn risk** — low/medium/high
- **Top themes** — what members love and what they complain about
- **Actionable recommendations** — 3 bullet points for the club operator

No API keys, no internet, no cloud services. Output is printed cleanly to the terminal.

## Installation

```bash
pip install -r requirements.txt
```

No API keys needed. The tool runs entirely offline.

## Usage

```bash
python main.py
# uses sample_data.txt by default

python main.py path/to/your/reviews.txt
```

## Example Output

```
===== MAXWELL INTEL REPORT =====

Overall Sentiment: positive
Churn Risk: low

Positive Themes:
- gorgeous
- best
- fascinating
- flawlessly
- love

Negative Themes:
- condescending
- dismissive
- dropping constantly
- nightmare
- out of order

Recommendations:
- Improve booking and appointment availability
- Address facility maintenance issues
- Continue investing in dining and events
```
