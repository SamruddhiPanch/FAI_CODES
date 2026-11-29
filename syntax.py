import nltk
nltk.download("punkt")
nltk.download("punkt_tab")
nltk.download("averaged_perceptron_tagger")
nltk.download("averaged_perceptron_tagger_eng")

text = input("Enter English statements: ")

sentences = nltk.sent_tokenize(text)
print("Sentences:", sentences)

grammar = """
NP: {<DT>?<JJ>*<NN.*>+}
    {<PRP>}
VP: {<VB.*>+}
"""
parser = nltk.RegexpParser(grammar)

for sent in sentences:
    words = nltk.word_tokenize(sent)
    print("Words:", words)
    tags = nltk.pos_tag(words)
    print("Tags:", tags)
    tree = parser.parse(tags)
    print(tree)
    tree.draw()