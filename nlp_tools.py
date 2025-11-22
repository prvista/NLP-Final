import random
import nltk
from nltk.stem import PorterStemmer
from nltk.tokenize import word_tokenize

nltk.download("punkt", quiet=True)

ps = PorterStemmer()

def normalize_text(text):
    # Expand contractions, normalize repeated letters, proper casing
    text = text.lower()
    text = " ".join(c*2 if c.isalpha() else c for c in text)  # exaggerate letters
    return text

def stem_sentence(sentence):
    tokens = word_tokenize(sentence)
    stemmed = [ps.stem(t) for t in tokens]
    return " ".join(stemmed)

def replace_word(word):
    # For demo purposes, simple synonym replacement
    replacements = {
        "quick": "fast",
        "happy": "joyful",
        "sad": "unhappy",
        "small": "tiny",
        "big": "large",
    }
    return replacements.get(word, word)

def unscramble_sentence(sentence):
    tokens = word_tokenize(sentence)
    random.shuffle(tokens)
    return " ".join(tokens)
