sentences = [
    "food was good",
    "food was bad",
    "food was not bad"
]

vocabulary = []

for sentence in sentences:
    words = sentence.split()

    for word in words:
        if word not in vocabulary:
            vocabulary.append(word)


for index, x in enumerate(vocabulary):
    print("Position" , index+1, ":" , x)