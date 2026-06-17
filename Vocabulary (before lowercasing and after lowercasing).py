from nltk.tokenize import word_tokenize

sentence = "Cat dog cat BiRd dog bird"

tokens = word_tokenize(sentence)

vocabulary_before_lowercasing = set(tokens)

print("Tokens:", tokens)
print("Vocabulary Before Lowercasing:", vocabulary_before_lowercasing)
print("Vocabulary Size Before Lowercasing:", len(vocabulary_before_lowercasing))

lower_tokens = [token.lower() for token in tokens]

vocabulary_after_lowercasing = set(lower_tokens)

print("\n\n\n")

print(f"Lower Tokens: {lower_tokens}")
print(f"Vocabulary After Lowercasing: {vocabulary_after_lowercasing}")
print(f"Vocabulary Size After Lowercasing: {len(vocabulary_after_lowercasing)}")
