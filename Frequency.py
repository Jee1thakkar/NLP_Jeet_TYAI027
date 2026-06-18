from collections import Counter

filtered_tokens = ['I','Love','NLP','NLP','stands','for','Natural','Language','Processing']

freq = Counter(filtered_tokens)

print(freq.most_common(5))
