import unicodedata
import unittest

from src.preprocess import clean_text, remove_stopwords, tokenize_text


class PreprocessingTests(unittest.TestCase):
    def test_word_boundaries(self):
        self.assertEqual(clean_text("  Tốt,nhưng\tđắt! "), "tốt nhưng đắt")

    def test_urls_and_similar_words(self):
        text = "HTTPClient https://example.org/x?q=1 tốt HTTP://example.org"
        self.assertEqual(clean_text(text), "httpclient tốt")

    def test_vietnamese_accents(self):
        text = unicodedata.normalize("NFD", "Rất TỐT")
        self.assertEqual(clean_text(text), "rất tốt")

    def test_no_words(self):
        for text in ("", "   ", "!!!", "https://example.org"):
            with self.subTest(text=text):
                self.assertEqual(clean_text(text), "")

    def test_stopwords_preserve_negation_and_repetition(self):
        tokens = ["the", "pin", "là", "tốt", "và", "không", "tốt", "and", "not"]
        self.assertEqual(remove_stopwords(tokens), ["pin", "tốt", "không", "tốt", "not"])

    def test_real_tokenizer(self):
        tokens = tokenize_text(clean_text("Sản phẩm tốt!"))
        self.assertIsInstance(tokens, list)
        self.assertEqual(" ".join(tokens), "sản phẩm tốt")
