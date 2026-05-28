file = open("FileLineCounter.txt", "r")
Counter = 0

Content = file.read()
Colist = Content.split("\n")

for i in Colist:
    if i:
        Counter += 1

print("The number of lines in this file is: ", Counter)