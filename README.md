# AI Astrology Reader (Streamlit + Gemini)

A web app that generates a personalised astrology report from a user's birth details, using Google's Gemini AI.

## What it does

1. The user enters their **name, date of birth, time of birth, AM/PM and birth city**.
2. The app works out the **zodiac sign** from the date of birth (Python logic, no AI needed).
3. It builds a structured prompt and sends it to **Gemini**.
4. Gemini returns an **800-word report** shown right in the app.

## What the report covers

| Section | Details |
|---|---|
| About you | Personality traits |
| Life areas | Career, Love & Relationships, Marriage, Wealth, Health |
| Forecasts | Today, Weekly, Monthly and Yearly horoscope |
| Lucky picks | Number, Colour, Day of the week, Gemstone |

Every report ends with a note that it is AI-generated and for entertainment only.

## Tech Stack

- **Python**
- **Streamlit** for the web interface
- **Google Gemini API** (`google-genai`) for report generation
- **Prompt engineering** to get a consistent, structured report

## How it works

- `zodiac()` maps the date of birth to one of the 12 signs using date ranges.
- User inputs and the sign are inserted into a prompt template with fixed headings, so every report follows the same layout.
- The API key is stored in Streamlit secrets, never in the code.
- Empty name or city fields show a warning instead of calling the API.

## Run it locally

```bash
git clone https://github.com/Shrayashree-Mitra/streamlit_AI_Astro_app.git
cd streamlit_AI_Astro_app
pip install -r requirements.txt
```

Create a file `.streamlit/secrets.toml` and add your key:

```toml
GEMINI_API_KEY = "your-api-key-here"
```

Then start the app:

```bash
streamlit run astro.py
```

Get a free Gemini API key from [Google AI Studio](https://aistudio.google.com/).

## Files

| File | Purpose |
|---|---|
| `astro.py` | Main Streamlit app |
| `requirements.txt` | Python packages needed |

## Disclaimer

This app is for entertainment only. Reports are AI-generated and are not predictions or professional advice.
