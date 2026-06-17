import nltk
from nltk.corpus import stopwords

nltk.download('stopwords')

tokens_no_punct = ['these', 'preprocessing', 'techniques', 'help', 'reduce', 'noise', 'improve', 'data', 'quality', 'decrease', 'vocabulary', 'size', 'and', 'enhance', 'the', 'accuracy', 'and', 'efficiency', 'of', 'nlp', 'tasks', 'such', 'as', 'text', 'classification', 'sentiment', 'analysis', 'machine', 'translation', 'and', 'chatbot', 'development']
stop_words = set(stopwords.words('english'))

filtered_tokens = [word for word in tokens_no_punct if word not in stop_words]
print(filtered_tokens)
