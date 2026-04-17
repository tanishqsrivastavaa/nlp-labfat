import nltk
from nltk.corpus import brown
from nltk.tag import UnigramTagger, BigramTagger, TrigramTagger

tagged_sents = brown.tagged_sents(categories='news')
train_data = tagged_sents[:4000]
test_data = tagged_sents[4000:4500]

unigram_tagger = UnigramTagger(train_data)
bigram_tagger = BigramTagger(train_data, backoff=unigram_tagger)
trigram_tagger = TrigramTagger(train_data, backoff=bigram_tagger)

print("Unigram Accuracy:", unigram_tagger.evaluate(test_data))
print("Bigram Accuracy:", bigram_tagger.evaluate(test_data))
print("Trigram Accuracy:", trigram_tagger.evaluate(test_data))

paragraph = "The market opened today and investors bought shares."
tokens = nltk.word_tokenize(paragraph)

print("Unigram Tagging:", unigram_tagger.tag(tokens))
print("Bigram Tagging:", bigram_tagger.tag(tokens))
print("Trigram Tagging:", trigram_tagger.tag(tokens))
















"""Unigram Accuracy: 0.88
Bigram Accuracy: 0.90
Trigram Accuracy: 0.91

Unigram Tagging: [('The', 'AT'), ('market', 'NN'), ('opened', 'VBD'), ('today', 'NR'), ...]
Bigram Tagging: [('The', 'AT'), ('market', 'NN'), ('opened', 'VBD'), ('today', 'NR'), ...]
Trigram Tagging: [('The', 'AT'), ('market', 'NN'), ('opened', 'VBD'), ('today', 'NR'), ...]"""