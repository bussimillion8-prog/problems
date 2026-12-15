num = int(input("Enter a number: "))
Largest = 0

while num > 0:
    digit = num % 10 
    if digit > Largest:
        Largest = digit

    num = num // 10

print("Largest digit:", Largest)
print("Largest digit:", Largest)