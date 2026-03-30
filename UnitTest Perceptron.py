#libraries
import Perceptron as p
import GetData as GD

#unit Tests
def PerceptronUnitTest(Filename, WeightValuesFileName):
    Data = GD.GetTestDataFromCSVFile(Filename)
    TestNumber = 1
    for each in Data:
        Answer = p.GivePerceptronOutput(each[0], each[1], WeightValuesFileName)
        expected = each[2]
        if Answer != expected:
            return False
        print("Test: ", TestNumber, "was Correct")
        TestNumber += 1
        pass
    print("All tests passed")
    return True

PerceptronUnitTest("linearly_separable_data.csv", "WeightValues.txt")