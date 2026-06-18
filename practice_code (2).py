import nltk
import string
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.stem import PorterStemmer

stemmer = PorterStemmer()

corpus = "Hello Friends! 😊 I am Jeet, and I LOVE learning NLP. NLP stands for Natural Language Processing.I have completed 3 projects in AI & ML.Visit: https://example.com.Email: abc@gmail.com.Phone: +91 9876543210.The students are studying, studied, and study NLP every day.This is a sample sentence for NLP preprocessing!!!"

sentences = sent_tokenize(corpus)

for i,sentence in enumerate(sentences):
    print(sentence)
    
    tokens = word_tokenize(sentence)
    print("+++++++TOTAL NUMBER OF TOKENS")
    print(f"Token {i+1}")
    print(tokens)
    print("\n")

    lower_tokens = [ word.lower() for word in tokens]
    print("------------LOWERCASE OUTPUT-----------")
    print(f"Lowercase output {i+1}")
    print(lower_tokens)
    print("\n")


    tokens_no_punct = [word1 for word1 in lower_tokens if word1 not in string.punctuation]
    print("************AFTER REMOIVING PUNCTUATION***********")
    print(f"Punctuation removed {i+1}")
    print(tokens_no_punct)
    print("\n")

    #Stemming
    stems = [stemmer.stem(worddd) for worddd in tokens_no_punct]
    print("{{{{{{{{{{{{{{}}}}}}}}}}}}")
    print(f"Stemming {i+1}")
    print(stems)
    print("\n\n")
