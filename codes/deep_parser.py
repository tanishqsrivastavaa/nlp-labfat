import nltk

from nltk import CFG

from nltk.tokenize import word_tokenize
nltk.download("punkt")

sentence = "John sees a dog"
tokens = word_tokenize(sentence)

grammar =CFG.fromstring("""
S -> NP VP
NP -> NNP | DT NN
VP -> VBZ NP
NNP -> 'John'
VBZ -> 'sees'
DT -> 'a'
NN -> 'dog'
""")

parser = nltk.ChartParser(grammar)

print("Words: ", len(tokens))

pos = nltk.pos_tag(tokens)

verbs = [word for word, tag in pos if tag.startswith('VB')]

print("Verbs: ", verbs)


for tree in parser.parse(tokens):
    print(tree)
    tree.pretty_print()











"""
Words: 4
Verbs: ['sees']
(S (NP (NNP John)) (VP (VBZ sees) (NP (DT a) (NN dog))))

"""