import nltk
from nltk.tokenize import word_tokenize

# First-time download (only once)
nltk.download('punkt_tab')

sentence = "I love AI"

tokens = word_tokenize(sentence)

print(tokens)
