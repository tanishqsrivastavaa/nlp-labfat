import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

paragraph = """Sita visited Mumbai last week and met her friends.
She enjoyed traveling and learning new things."""

tokens = word_tokenize(paragraph)
words = [w for w in tokens if w.isalpha()]

stop_words = set(stopwords.words('english'))
clean_words = [w for w in words if w.lower() not in stop_words]

lemmatizer = WordNetLemmatizer()
lemmas = [lemmatizer.lemmatize(w.lower()) for w in clean_words]

pos = nltk.pos_tag(words)
verbs = [word for word, tag in pos if tag.startswith('VB')]

ner_tree = nltk.ne_chunk(pos)
locations = []
for subtree in ner_tree:
    if hasattr(subtree, 'label') and subtree.label() in ['GPE', 'LOCATION']:
        locations.append(" ".join([token for token, tag in subtree.leaves()]))

print("Total words:", len(words))
print("Clean words:", clean_words)
print("Lemmas:", lemmas)
print("Verbs:", verbs)
print("Locations:", locations)




















"""Total words: 13
Clean words: ['Sita', 'visited', 'Mumbai', 'last', 'week', 'met', 'friends', 'enjoyed', 'traveling', 'learning', 'new', 'things']
Lemmas: ['sita', 'visited', 'mumbai', 'last', 'week', 'met', 'friend', 'enjoyed', 'traveling', 'learning', 'new', 'thing']
Verbs: ['visited', 'met', 'enjoyed', 'traveling', 'learning']
Locations: ['Mumbai']"""