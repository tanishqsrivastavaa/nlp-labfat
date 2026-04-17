import nltk
from nltk.tokenize import word_tokenize

sentence = "John paid 500 dollars on 12 June 2024 in Delhi"
tokens = word_tokenize(sentence)
tags = nltk.pos_tag(tokens)
ner_tree = nltk.ne_chunk(tags)

nouns = [word for word, tag in tags if tag.startswith('NN')]
verbs = [word for word, tag in tags if tag.startswith('VB')]
numbers = [word for word,tag in tags if tag == 'CD']

print("POS: ", tags)
print("Verbs: ", verbs)
print("Nouns: ",nouns)
print("Numbers: ",numbers)
print("NER Tree: ")
print(ner_tree)



























"""
POS: [('John', 'NNP'), ('paid', 'VBD'), ('500', 'CD'), ('dollars', 'NNS'), ('on', 'IN'), ('12', 'CD'), ('June', 'NNP'), ('2024', 'CD'), ('in', 'IN'), ('Delhi', 'NNP')]
Verbs: ['paid']
Nouns: ['John', 'dollars', 'June', 'Delhi']
Numbers: ['500', '12', '2024']
NER Tree:
(S
  (PERSON John/NNP)
  paid/VBD
  500/CD
  dollars/NNS
  on/IN
  12/CD
  June/NNP
  2024/CD
  in/IN
  (GPE Delhi/NNP))
  """