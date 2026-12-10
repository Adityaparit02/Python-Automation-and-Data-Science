###################################################################################
#Step 1: Import required libraries
###################################################################################
border = "-"*70
from tensorflow.keras.datasets import imdb
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Embedding
from tensorflow.keras.preprocessing.sequence import pad_sequences


###################################################################################
#Step 2: configuration of values
###################################################################################

VOCAB_SIZE = 10000              #consider most frequent 10000 unique words
MAX_LENGTH = 200                #consider maximum 200 words in review


###################################################################################
#Step 3: Load the imdb dataset
###################################################################################

print(border)
print("Movie Review Sentiment Analysis using LSTM")
print(border)


print("Loading the Dataset ...")

(X_train , Y_train) , (X_test , Y_test) = imdb.load_data(num_words = VOCAB_SIZE)

print("imdb Dataset Loaded Successfully..")

print("Number of Training Reviews : ",len(X_train))
print("Number of Testing Reviews : ",len(X_test))

###################################################################################
#   X_train        :   Reviews used for training 
#   X_test         :   Actual Sentiments of training
#   Y_train        :   Reviews used for testing
#   Y_test         :   Actual sentiment of testing

#   Sentiments:
#   0 -> Negative Sentiments
#   1 -> Positive Sentiments
###################################################################################

###################################################################################
#Step 4: Load the Word Dictionary
###################################################################################

word_index = imdb.get_word_index()

###################################################################################
#Dictionary Contains Mapping of word and its corresponding number
# Eg.
# Drishyam is good movie             -> (20  56  78  43)
# 20 -> Drishyam
# 56 -> is
# 78 -> good
# 43 -> movie
###################################################################################


###################################################################################
#Step 5: Create reverse Dictionary
###################################################################################

reverse_word_index = {}

for word,index in word_index.items():
    reverse_word_index[index+3] = word



###################################################################################
#Step 6: Function to decode the review (number to word)
###################################################################################

def DecodeReview(encoded_review):

    words = []

    for number in encoded_review:

        if number >= 3:
            word = reverse_word_index.get(number, "?")
            words.append(word)

        elif number == 2:
            words.append("<UNK>")

    return " ".join(words)


###################################################################################
#Step 7: Display Sample Reviews
###################################################################################
print(border)
print("Sample Reviews from the Dataset")    
print(border)

for i in range(3,7):

    print("Review number : ", i+1)
    print("Review : ",DecodeReview(X_train[i]))

    if Y_train[i] == 1:
        print("Sentiment : Positive")

    else:
        print("Sentiment : Negative")
    print(border)


###################################################################################
#Step 8: Padding
###################################################################################

X_train_Padded = pad_sequences(
    X_train,
    maxlen = MAX_LENGTH,

)

X_test_Padded = pad_sequences(
    X_test,
    maxlen = MAX_LENGTH,
    
)

print("Training Data Shape : ", X_train_Padded.shape)
print("Testing Data Shape : ", X_test_Padded.shape)


###################################################################################
#Step 9: Create LSTM Model
###################################################################################

model = Sequential()

model.add(
    Embedding(
        input_dim=VOCAB_SIZE,
        output_dim=32   #Each word is represented in 32 values
    )
)

model.add(
    LSTM(
        units = 64,     #Size of LSTM Hidden State

    )
)

model.add(
    Dense(
        units=1,            #one Output
        activation="sigmoid",       #Used to Produce Probability

    )
)

###################################################################################
#                           Project Architecture                                  #
#---------------------------------------------------------------------------------#
#  Review  -> Embeding  -> LSTM -> Dense -> Sigmoid -> Positive / Negative        #
###################################################################################

###################################################################################
#Step 10: Compile the Model
###################################################################################

model.compile(
    optimizer = "adam",                     #algorithm to update weights
    loss = "binary_crossentropy",           #loss function
    metrics = ["accuracy"]                  # Measure classification accuracy
)

###################################################################################
#Step 11: Train the Model
###################################################################################
print("---------------- Model Training ---------------------")

                    
model.fit(                      #no need of build fit automatically does it implicitly
    X_train_Padded,             #input training reviews
    Y_train,                    #Actual sentiment labels
    epochs = 3,                 #Complete dataset gets processes 3 times
    batch_size = 64,            #Process 64 reviews in one batch
    validation_split = 0.2      #use 20 percent training for validation
)   

print("Model Training Completed")

###################################################################################
#Step 12: Evaluate the Model
###################################################################################

Accuracy = model.evaluate(
                    X_test_Padded,              #Testing Reviews
                    Y_test,                     #Actual Testing Labels
                    verbose = 0,                #Don't Display the process bar
                )


print("Testing Accuracy : ", Accuracy)


###################################################################################
#Step 13: Predict the Review
###################################################################################

test_review_number = 0
original_review = X_test[test_review_number] #0 index of testing review
decoded_review = DecodeReview(original_review)
print(border)
print("Review Given to the Model : ")
print(border)
print(decoded_review)
print(border)
print(border)

###################################################################################
#Step 14: Get the Actual Sentiment
###################################################################################

actual_value = Y_test[test_review_number]       #test_review_number index of testing review

if actual_value == 1:
    actual_sentiment = "POSITIVE"
else:
    actual_sentiment = "NEGATIVE"

print("Actual Sentiment : ", actual_sentiment)


###################################################################################
#Step 15: Predict the Sentiment
###################################################################################

#predicted_value = model.predict(X_test_Padded[12:13])  # Predict sentiment for the 12th test review

review_for_prediction = X_test_Padded[test_review_number:test_review_number+1]  # Get the review for prediction
predicted_value = model.predict(review_for_prediction , verbose=0)                          # Predict sentiment for the selected test review

probability = predicted_value[0][0]  # Get the probability of positive sentiment
if probability >= 0.5:
    predicted_sentiment = "POSITIVE"
else:
    predicted_sentiment = "NEGATIVE"

print(border)
print("Final Result : ")
print(border)
print("Predicted Probability : ", probability)
print("Actual Sentiment : ", actual_sentiment)
print("Predicted Sentiment : ", predicted_sentiment)

print(border)


