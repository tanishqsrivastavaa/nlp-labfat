import nltk
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.corpus import stopwords

text = "Ravi has 2 cats. He is playing in the garden."

sentences = sent_tokenize(text)
print("Sentences:", sentences)

stop_words = set(stopwords.words('english'))

for sent in sentences:
    tokens = word_tokenize(sent)
    filtered = [w for w in tokens if w.isalpha() and w.lower() not in stop_words]
    tags = nltk.pos_tag(filtered)
    print("Tokens:", filtered)
    print("POS Tags:", tags)









"""

Sentences: ['Ravi has 2 cats.', 'He is playing in the garden.']
Tokens: ['Ravi', 'cats']
POS Tags: [('Ravi', 'NNP'), ('cats', 'NNS')]
Tokens: ['He', 'playing', 'garden']
POS Tags: [('He', 'PRP'), ('playing', 'VBG'), ('garden', 'NN')]
"""







