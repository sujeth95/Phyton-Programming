# --Data Types--
# Subscripting
print("Hello"[-1])

# String
print("123" + "456")
print(type("1234"))

# Integer => whole number (numbers without any decimal places)
print(123 + 345)

# Large Integers
print(123_456_789)

# Float = Floating point number
print(3.14159)

# Boolean (Use Capital T and F)
print(True)
print(False)


# --Type Error, Checking and Conversion--
# Type Conversion
print(int("123") + int("456"))

# int()
# float()
# str()
# bool()

# PAUSE 3. Make this line of code run without errors
print("Number of letters in your name: " + str(len(input("Enter your name"))))


# --Mathematical Operations--
print("My age: " + str(12))
print(123 + 456)
print(7 - 3)
print(3 * 2)
print(5 / 3) # This gives float type
print(5 // 3) # This gives the integer instead of float
print(2 ** 2) # Gives the exponent of the number


# --Number Manipulation--
bmi = 84 / 1.65 ** 2
print(bmi)
print(int(bmi))

# Round Up
print(round(bmi))
print(round(bmi, 2))

# Assignment Operator
score = 0
score += 1
print(score)

# f-strings
print(f"Your score is : {score}")


# --Tip Calculator Project--
print("Welcome to the tip calculator!")
bill = float(input("What was the total bill? $"))
tip = int(input("What percentage tip would you like to give? 10 12 15 "))
people = int(input("How many people to split the bill? "))

finalBill = round((((bill * (tip/100)) + bill) / people), 2)
print(f"Each person should pay: ${finalBill}")