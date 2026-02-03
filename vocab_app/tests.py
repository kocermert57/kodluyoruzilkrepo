import unittest
import json
from app import app

class VocabAppTestCase(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_index(self):
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Vocab App', response.data)

    def test_quiz_page(self):
        response = self.app.get('/quiz')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Quiz', response.data)

    def test_api_search(self):
        # Search for "merhaba"
        response = self.app.get('/api/search?q=merhaba')
        data = json.loads(response.data)
        self.assertGreater(len(data), 0)
        self.assertEqual(data[0]['tr'], 'Merhaba')

    def test_api_search_empty(self):
        response = self.app.get('/api/search?q=xyz123')
        data = json.loads(response.data)
        self.assertEqual(len(data), 0)

    def test_api_random_word(self):
        response = self.app.get('/api/random_word')
        data = json.loads(response.data)
        self.assertIn('tr', data)
        self.assertIn('en', data)
        self.assertIn('ind', data)

if __name__ == '__main__':
    unittest.main()
