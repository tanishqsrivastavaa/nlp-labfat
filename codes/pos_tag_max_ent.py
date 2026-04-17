import nltk
from nltk.tokenize import word_tokenize

sentence ="Ravi bought 3 books from the store"
tokens = word_tokenize(sentence)

tags = nltk.pos_tag(tokens)

numbers = [word for word, tag in tags if tag == 'CD']
nouns = [word for word, tag in tags if tag.startswith('NN')]

print("POS Tags: ", tags)
print("Numbers: ", numbers)
print("Nouns: ", nouns)



























"""POS Tags: [('Ravi', 'NNP'), ('bought', 'VBD'), ('3', 'CD'), ('books', 'NNS'), ('from', 'IN'), ('the', 'DT'), ('store', 'NN')]
Numbers: ['3']
Nouns: ['Ravi', 'books', 'store']"""