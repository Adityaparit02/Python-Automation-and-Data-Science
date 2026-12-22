from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
border = "#" * 100
print(border)
sentences = [
    "food was good",
    "food was bad",
    "food was not bad"
]

tokenizer = Tokenizer()
tokenizer.fit_on_texts(sentences)


sequences = tokenizer.texts_to_sequences(sentences)

for sequence in sequences:
    print(sequence, "Length : " , len(sequence))
print(border)

print("All Sequences are of diffrent lengths ...")
print(border)

max_length = 4 

padded_sequences = pad_sequences(
    sequences,
    maxlen = max_length,
    padding = "pre"
)

for sentence , sequence , padded in zip(sentences , sequences , padded_sequences):
    print("Sentence : ", sentence)
    print("Original Sequence : ", sequence)
    print("Padded Sequence : ", padded)
    print(border)
