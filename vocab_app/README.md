# Multilingual Vocabulary App

This is a Flask-based web application for learning Turkish, English, and Indonesian vocabulary.

## Features
- **Dictionary**: Search for words in any of the three languages.
- **Quiz Mode**: Test your knowledge with random flashcards.

## Setup
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the application:
   ```bash
   python app.py
   ```
3. Open your browser at `http://localhost:5000`.

## Data
The vocabulary is stored in `words.json`. The application currently includes a sample of 30 common words. To reach the goal of 500 words, you can edit this file and add more entries following the same format:
```json
{
  "id": 31,
  "tr": "Yeni Kelime",
  "en": "New Word",
  "ind": "Kata Baru"
}
```
