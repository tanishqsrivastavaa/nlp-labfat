import nltk
import matplotlib.pyplot as plt
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
from nltk.probability import FreqDist

text = """Natural language processing is very useful.
Natural language processing helps computers understand language.
Language processing includes stemming and tokenization."""

sentences = sent_tokenize(text)
print("Sentences:", sentences)

tokens = word_tokenize(text)
words = [w.lower() for w in tokens if w.isalpha()]

stop_words = set(stopwords.words('english'))
filtered = [w for w in words if w not in stop_words]

fdist = FreqDist(filtered)
print("Word Frequency:", fdist)

common_words = [w for w in filtered if fdist[w] > 1]
print("After removing rare words:", common_words)

stemmer = PorterStemmer()
stemmed = [stemmer.stem(w) for w in common_words]
print("Stemmed words:", stemmed)

fdist.plot(5)
plt.show()








"""Sentences: ['Natural language processing is very useful.',
            'Natural language processing helps computers understand language.',
            'Language processing includes stemming and tokenization.']

Word Frequency: <FreqDist with 8 samples and 11 outcomes>
After removing rare words: ['natural', 'language', 'processing', 'natural', 'language', 'processing', 'language', 'processing']
Stemmed words: ['natur', 'languag', 'process', 'natur', 'languag', 'process', 'languag', 'process']
"""