import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

paragraph = """Rahul is going to Chennai for attending a conference.
He was speaking about machine learning applications."""

tokens = word_tokenize(paragraph)

words = [word for word in tokens if word.isalpha()]

stop_words = set(stopwords.words('english'))

filtered = [word for word in words if word.lower() not in stop_words]

lemmatizer= WordNetLemmatizer()

lemmas = [lemmatizer.lemmatize(w.lower()) for w in filtered]

pos = nltk.pos_tag(words)

verbs  = [word for word, tag in pos if tag.startswith('VB')]

ner_tree = nltk.ne_chunk(pos)

locations = []

for subtree in  ner_tree:
    if hasattr(subtree,'label') and subtree.label() in ['GPE','LOCATION']:
        locations.append(" ".join([token for token, tag in subtree.leaves()]))

print("Total words: ", len(words))
print("After stopword removal: ", filtered)
print("Lemmatized words: ", lemmas)
print("Verbs: ", verbs)
print("Locations: ",locations)


























"""Total words: 15
After stopword removal: ['Rahul', 'going', 'Chennai', 'attending', 'conference', 'speaking', 'machine', 'learning', 'applications']
Lemmatized words: ['rahul', 'going', 'chennai', 'attending', 'conference', 'speaking', 'machine', 'learning', 'application']
Verbs: ['is', 'going', 'attending', 'was', 'speaking']
Locations: ['Chennai']"""