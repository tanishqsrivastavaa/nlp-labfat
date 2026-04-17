import nltk

from nltk.tokenize import word_tokenize

sentence = "The little boy bought a red ball"
tokens = word_tokenize(sentence)
pos = nltk.pos_tag(tokens)

grammer = r"""
    NP : {<DT>?<JJ>*<NN|NNS>}    
"""

cp = nltk.RegexpParser(grammer)

tree = cp.parse(pos)

print("Words: ",len(tokens))

nouns = [word for word, tag in pos if tag.startswith('NN')]
print("Nouns: ", nouns)

print(tree)
tree.pretty_print()








"""

Words: 7
Nouns: ['boy', 'ball']
(S
  (NP The/DT little/JJ boy/NN)
  bought/VBD
  (NP a/DT red/JJ ball/NN))
  
  """