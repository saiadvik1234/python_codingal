string = (input(" Please enter Number : "))
char = input(" Please enter One Character : ")
i = 0
count = 0
while(i < len(string)):
    if(string[i] == char):
        count += 1
    i += 1
print("The number of times", char, "occurs in", string, "is", count)