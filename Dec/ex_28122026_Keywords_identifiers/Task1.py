num1 = int(input("Enter a number 1 : "))
num2 = int(input("Enter another number 2 : "))

if num2 !=0:
    quotient, remainder = divmod(num1, num2)
    print(quotient)
    print(remainder)
    print(num1)
    print(num2)
else:
    print("Cannot divide by zero")


