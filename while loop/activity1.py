n = int(input("enter a number: "))
sum = 0
while n > 0:
    sum += n
    n -= 1
print("The sum of all numbers from 1 to", n, "is", sum)