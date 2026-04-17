import nltk
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.corpus import stopwords

text = "Ravi has 2 cats. He is playing in the garden."

sentences = sent_tokenize(text)
print("Sentences:", sentences)

stop_words = set(stopwords.words('english'))

patterns = [
    (r'.*ing$', 'VBG'),
    (r'.*ed$', 'VBD'),
    (r'.*es$', 'VBZ'),
    (r'.*ould$', 'MD'),
    (r'.*\'s$', 'NN$'),
    (r'.*s$', 'NNS'),
    (r'^-?[0-9]+(\.[0-9]+)?$', 'CD'),
    (r'.*', 'NN')
]

regexp_tagger = nltk.RegexpTagger(patterns)

for sent in sentences:
    tokens = word_tokenize(sent)
    filtered = [w for w in tokens if w.isalpha() and w.lower() not in stop_words]
    tags = regexp_tagger.tag(filtered)
    print("Tokens:", filtered)
    print("RegEx POS Tags:", tags)























"""Sentences: ['Ravi has 2 cats.', 'He is playing in the garden.']
Tokens: ['Ravi', 'cats']
RegEx POS Tags: [('Ravi', 'NN'), ('cats', 'NNS')]
Tokens: ['He', 'playing', 'garden']
RegEx POS Tags: [('He', 'NN'), ('playing', 'VBG'), ('garden', 'NN')]"""



