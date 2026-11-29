# Albert — Chat with Einstein

A Gradio chatbot with an Einstein persona, powered by Google Gemini through LangChain. It answers with Socratic questioning: detailed explanations plus follow-up questions that push you to think critically.

## Features

- Einstein system prompt (Socratic style)
- Conversation memory across turns
- Clear-chat button
- `exit` command to end the conversation
- Optional avatar: drop an `EN.png` file next to `main.py`

## Setup

1. Get a free Gemini API key at https://aistudio.google.com/apikey
2. Copy `.env.example` to `.env` and paste your key
3. Install dependencies and run:

```bash
pip install -r requirements.txt
python main.py
```

Gradio prints a local URL (and a temporary public share link) to open in your browser.

## Notes

- The API key is read from the `GEMINI_API_KEY` environment variable via python-dotenv — never commit the real `.env` (it is gitignored).
- If a Gemini request fails, the error is shown in the chat instead of crashing the app.
