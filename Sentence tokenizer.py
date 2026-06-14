import nltk
from nltk.tokenize import sent_tokenize

#nltk.download('punkt_tab')

corpus = "My Name is Jeet Thakkar. I am studying in BSC AI. My current is CGPA is 7.7. I created an AI attendance system using FaceNet, DeepFace and used Euclidean distance to find distance between two faces"

sentences = sent_tokenize(corpus)

for i,sentence in enumerate(sentences):
    print(f"Sentence {i+1}: {sentence}")
