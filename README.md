# College Club Minutes Bot

A lightweight Streamlit web application powered by the Google Gemini API (`gemini-3.5-flash-lite`) that transforms rough, unstructured college club meeting notes into clean, organized meeting minutes.

## Live Demo
- **Project Overview Page:** [https://khushibembulge-ship-it.github.io/club-minutes-bot/](https://khushibembulge-ship-it.github.io/club-minutes-bot/)
- **Source Code:** [https://github.com/khushibembulge-ship-it/club-minutes-bot](https://github.com/khushibembulge-ship-it/club-minutes-bot)

*(Note: The interactive Streamlit app runs locally with your own Gemini API key stored safely in `.env`.)*

## Features
- **Structured Meeting Minutes:** Automatically converts raw notes into clear sections: **Summary**, **Decisions Made**, and **Action Items (with owners)**.
- **Secure API Key Management:** Reads `GEMINI_API_KEY` from a local `.env` file using `python-dotenv`—the key is never hardcoded in the source code and `.env` is ignored via `.gitignore`.
- **Polite Error & Input Handling:** Warns users when submitting empty notes and displays friendly error messages for missing keys, network issues, or API errors instead of crashing with raw Python tracebacks.
- **Token Usage & Cost Tracker:** Displays exact input/output token counts and estimated API cost (in USD and INR) after every call.

## Tech Stack
- **Language:** Python
- **Frontend:** Streamlit
- **AI SDK:** Google GenAI (`google-genai`)
- **Model:** `gemini-3.5-flash-lite`
- **Config:** `python-dotenv`

## Project Structure
```text
club-minutes-bot/
├── app.py              # Main Streamlit application & Gemini API logic
├── index.html          # GitHub Pages landing page
├── requirements.txt    # Python dependencies
├── .env.example        # Template showing required environment variable
├── .gitignore          # Ensures .env secrets are never committed
└── README.md           # Project documentation
