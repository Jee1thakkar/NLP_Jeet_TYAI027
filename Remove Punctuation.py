import string
from nltk.tokenize import sent_tokenize
from nltk.tokenize import word_tokenize

corpus = "NLP Preprocessing is the process of cleaning and transforming raw text into a structured format that can be understood by NLP models. It involves several steps such as tokenization (splitting text into words or tokens), case normalization (converting text to lowercase), removing stop words (common words like 'the' and 'is), stemming or lemmatization (reducing words to their root form), and handling punctuation or special characters. These preprocessing techniques help reduce noise, improve data quality, decrease vocabulary size, and enhance the accuracy and efficiency of NLP tasks such as text classification, sentiment analysis, machine translation, and chatbot development."


sentences = sent_tokenize(corpus)
print(f"We found {len(sentences)} sentences")

for sentence in sentences:
    tokens = word_tokenize(sentence)    
    lower_tokens = [word.lower() for word in tokens]

    tokens_no_punct = [token for token in lower_tokens if token not in string.punctuation]
print(f"We found {len(tokens)} tokens")
print(f"We found {len(lower_tokens)} Lower tokens")
print(f"Now after removing punctuation mark sentences are..")
print(tokens_no_punct)

