import nltk
from nltk import CFG

grammar = CFG.fromstring("""
    S -> NP VP
    NP -> Det N | Det Adj N
    VP -> V NP | V
    Det -> 'a' | 'the'
    N -> 'dog' | 'cat' | 'park'
    Adj -> 'big' | 'small'
    V -> 'saw' | 'chases' | 'ran'
""")

parser=nltk.ChartParser(grammar)
# print(grammar)
Sentemce=['the','cat','chases','the','dog']

for tree in parser.parse(Sentemce):
    tree.pretty_print()
