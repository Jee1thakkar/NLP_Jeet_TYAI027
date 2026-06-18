from nltk.stem import WordNetLemmatizer

lemmatizer = WordNetLemmatizer()

filtered_tokens = ['i','love','nlp','nlp','stands','for','artificial','intelligence']

lemmas = [lemmatizer.lemmatize(word) for word in filtered_tokens]

print(lemmas)
