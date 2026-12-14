import nltk

grammar = nltk.CFG.fromstring("""
    S  -> NP VP

    NP -> D N | D ADJ N
    VP -> V | V NP | V NP PP
    PP -> P NP

    D   -> "the" | "a" | "an" | "his" | "her"
    ADJ -> "blue" | "old" | "hungry" | "busy" | "friendly" | "strange"
    N   -> "she" | "Peter" | "cat" | "city" | "car" | "dog" | "teacher" | "book"
    V   -> "saw" | "ate" | "walked" | "drove" | "read" | "loved"
    P   -> "in" | "on" | "with" | "to" | "under" | "beside"
""")

parser = nltk.ChartParser(grammar)

sentences = [
    "the old teacher read a strange book",
    "her dog walked",
    "the friendly teacher drove her car beside the old city",
]

for sentence in sentences:
    words = sentence.split()
    trees = list(parser.parse(words))

    print("=" * 62)
    print("Sentence:", sentence)
    print("Words   :", len(words), "| Parse trees:", len(trees))
    print("=" * 62)

    if not trees:
        print("No parse tree possible.")
        continue

    for tree in trees:
        tree.pretty_print()
        print("Productions:", tree.productions())
        print()

    print("Bracket notation:", trees[0].pformat(margin=200))
    print()

print("=" * 62)
print("Parse trees:", len(trees))
if not trees:
    print("No parse tree possible - the grammar has no VP -> V PP.")
