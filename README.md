# career_agent

A command-line assistant that collects a job seeker's commute preferences and returns them as JSON.

Describe yourself in free text, in Hebrew or English. Gemini fills in what it can, the program asks only about what is missing, and OpenStreetMap turns your home address into coordinates.

> **Status:** early stage. Runs in the terminal. Reading a job description, a web page and travel times are not built yet.

## Setup

Requires Python 3.10 or later and a [Gemini API key](https://aistudio.google.com).

```
pip install requests python-dotenv google-genai pydantic
```

Copy `.env.example` to `.env` and put your key in it. Git ignores `.env`, so the key stays on your computer.

## Run

```
python main.py
```

Example input:

```
I live at Dizengoff 5, Tel Aviv. I want to drive to work and leave at 6:00 at the earliest.
```

Answer the questions in the format they show, for example `09:00` or `45`. Part of the result:

```json
{
  "origin": { "lat": 32.073557, "lon": 34.78121 },
  "precision": "exact",
  "required_arrival_time": "09:00",
  "preferences": {
    "earliest_departure": "06:00",
    "allowed_modes": ["driving"]
  }
}
```

`precision` is `exact` when the house number was found, or `street` when only the street was. Questions that don't apply are `null`.

## Files

| File | Purpose |
|---|---|
| `main.py` | Runs the steps in order |
| `extract.py` | Gemini: free text to fields |
| `questions.py` | Asks about missing fields and builds the JSON |
| `geocoding.py` | OpenStreetMap: address to coordinates |

## Privacy

Your first message is sent to Google Gemini, and your address to OpenStreetMap. On Gemini's free tier, Google may use the content to improve its products.
