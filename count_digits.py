number = int(input("Enter a number: "))
number = abs(number)
count = 0

while number > 0:
    digit = number % 10
    if digit % 2 == 1:
        count += 1
    number = number // 10    

print("Total odd digits:", count)
