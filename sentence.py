import nltk
for p in["punkt","punkt_tab","averaged_perceptron_tagger","averaged_percepton_tagger_eng"]:
    nltk.download(p)

text=input("Enter english statements:")
parser=nltk.RegexpParser("NP:{<DT>?<JJ>*<NN>}")

for sent in nltk.sent_tokenize(text):
    words=nltk.word_tokenize(sent)
    tags=nltk.pos_tag(words)
    print("Sentence:",sent)
    print("Words:",words)
    print("Tags:",tags)
    print("Tree:",parser.parse(tags))
    
