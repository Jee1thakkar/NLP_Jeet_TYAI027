import nltk
from nltk.tokenize import word_tokenize, sent_tokenize
import string

#Converting into Lowercase
sent = "Hello World! NLP Is FUN."

print(f"Converted into Lowercasing: {sent.lower()}")

#Count total number of words
sent1 = "I am learning Natural Language Processing."

tokens = word_tokenize(sent1)
print(tokens)
print(f"Length: {len(tokens)}")

#Count the total sentences
corpus_small = "Hello. How are you? I am fine."

sentences = sent_tokenize(corpus_small)
print(f"Sentence length is: {len(sentences)}")


#Remove Punctuation
sentence = "Hello!!! How are you???"

cleaned_sent = [word for word in sentence if word not in string.punctuation]
print(cleaned_sent)
