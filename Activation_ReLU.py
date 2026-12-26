import numpy as np

def ReLU(z):
    return max(0,z)

def Marvellous_Neuron_Foraward(inputs,weights,bias):
    print("Inputs are (X): ", inputs)
    print("Weights are (W): ", weights)
    print("Bias (b) : ",bias)

    z= 0
    for i in range (len(inputs)):
        z = z + (inputs[i] * weights[i])

    z = z + bias

    #z = sum(w * x for w , x in zip(weights,inputs))  + bias

    print("Weighted Sum (z) : ",z)

    Y = ReLU(z) 
    return Y

def main():
    print("----- Marvellous Neural Network -----")
    inputs = [1.0 , 2.0 , 3.0]
    weights = [0.6 , 0.4 , -0.2]
    bias = 0.5

    Result =  Marvellous_Neuron_Foraward(inputs , weights , bias )
    print("Predicted Result : ",Result)
    
if __name__ == "__main__":
    main()









