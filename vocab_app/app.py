import json
import random
import os
from flask import Flask, render_template, jsonify, request

app = Flask(__name__)

# Load data
def load_words():
    filepath = os.path.join(os.path.dirname(__file__), 'words.json')
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)

WORDS = load_words()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/quiz')
def quiz():
    return render_template('quiz.html')

@app.route('/api/search')
def search():
    query = request.args.get('q', '').lower()
    if not query:
        return jsonify([])

    results = []
    for word in WORDS:
        if (query in word['tr'].lower() or
            query in word['en'].lower() or
            query in word['ind'].lower()):
            results.append(word)
    return jsonify(results)

@app.route('/api/random_word')
def random_word():
    word = random.choice(WORDS)
    return jsonify(word)

if __name__ == '__main__':
    app.run(debug=False, host='0.0.0.0', port=5000)
