#functions
def GetTestDataFromCSVFile(Filename):
    FileDirectory = "TestData/" + Filename
    with open(FileDirectory, "r") as csvFile:
        Lines = csvFile.readlines()
        pass
    StrippedLines = [each.strip() for each in Lines]
    SplitLines = [each.split(",") for each in StrippedLines]
    del SplitLines[0]
    TestData = [[float(each2) for each2 in each] for each in SplitLines]
    return TestData

#execution
#print(GetTestDataFromCSVFile("linearly_separable_data.csv"))