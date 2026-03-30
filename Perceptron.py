#libraries

#functions
def GetWeightsDictionary(WeightTXT):
    with open(WeightTXT, "r") as file:
        Lines = file.readlines()
        pass
    StrippedLines = [each.strip() for each in Lines]
    SplitLines = [each.split(": ") for each in StrippedLines]
    dicOutput = {}
    for each in SplitLines:
        dicOutput[each[0]] = float(each[1])
        pass
    return dicOutput

def GetPerceptronInputs(WeightTXT):
    WeightDic = GetWeightsDictionary(WeightTXT)
    W1 = WeightDic["W1"]
    W2 = WeightDic["W2"]
    Wb = WeightDic["Wb"]
    return W1, W2, Wb

def GivePerceptronOutput(X1, X2, WeightValuesFileName):
    W1, W2, Wb = GetPerceptronInputs(WeightValuesFileName)
    OutputValue = (W1 * X1) + (W2 * X2) + Wb
    Output = (int(OutputValue) >= 0)
    return Output

#execution
#print(GetPerceptronInputs("WeightValues.txt"))
#print(GivePerceptronOutput(X1, X2, "WeightValues.txt"))