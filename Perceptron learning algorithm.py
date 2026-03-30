#libraries
import random
import Perceptron

#functions
def UpdateWeights(WeightTXT, WeightDict):
    ListOfLines = [f"{each}: {str(WeightDict[each])}" for each in WeightDict]
    with open(WeightTXT, "w") as file:
        file.writelines("\n".join(ListOfLines))
        pass
    pass

def ResetWeights(WeightTXT):
    WeightDict = {"W1": 0, "W2": 0, "Wb": 0}
    UpdateWeights(WeightTXT, WeightDict)
    pass

#____________________________________________________________________________________

def GiveUpdatedWeights(WeightTXT, X1, X2, ExpectedOutcome, LearningRate):
    W1, W2, Wb = Perceptron.GetPerceptronInputs(WeightTXT)
    OutCome = Perceptron.GivePerceptronOutput(X1, X2, WeightTXT)

    Error = ExpectedOutcome - OutCome
    UW1 = W1 + (Error * LearningRate * X1)
    UW2 = W2 + (Error * LearningRate * X2)
    UWb = Wb + (Error * LearningRate)
    UpdatedWeights = {"W1": UW1, "W2": UW2, "Wb": UWb}
    return UpdatedWeights, ExpectedOutcome==OutCome

def LearningAlgorithm(WeightTXT, TrainingData, LearningRate, Epochs):
    print("Starting Learning Algorithm")
    print("First Weights", Perceptron.GetWeightsDictionary(WeightTXT))
    for epoch in range(Epochs):
        random.shuffle(TrainingData)
        Accuracy = []
        for TrainingExample in TrainingData:
            X1, X2, ExpectedOutcome = TrainingExample

            UpdatedWeights, WasCorrect = GiveUpdatedWeights(WeightTXT, X1, X2, ExpectedOutcome, LearningRate)

            Accuracy.append(WasCorrect)
            UpdateWeights(WeightTXT, UpdatedWeights)
            pass

        ErrorRate = 1 - sum(Accuracy) / len(Accuracy)
        print("ErrorRate", ErrorRate)
        if ErrorRate == 0:
            print("amount of attempts: ", epoch)
            print("Perceptron predictions are perfect")
            break
        pass
    print("Finished Learning Algorithm")
    print("Final Weights", Perceptron.GetWeightsDictionary(WeightTXT))
    pass

#execution
#dicTest = {"W1": 3, "W2": 40, "Wb": 589}
#dicTest = {"W1": 0, "W2": 0, "Wb": 0}
#UpdateWeights("WeightValues.txt", dicTest)

import GetData as GD
TestData = GD.GetTestDataFromCSVFile("linearly_separable_data.csv")
ResetWeights("WeightValues.txt")
LearningAlgorithm("WeightValues.txt", TestData, 0.1, 100)