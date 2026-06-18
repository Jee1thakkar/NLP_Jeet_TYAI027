from nltk.stem import PorterStemmer

stemmer = PorterStemmer()

filtered_tokens = ['i','love','nlp','nlp','stands','for','artificial','intelligence']
stems = [stemmer.stem(word) for word in filtered_tokens]

print(stems)
