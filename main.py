print("Which two numbers do you want to add together?")

user_input1 = input("Input your first number: ")
user_input2 = input("Input your second number: ")

try:
    number1 = float(user_input1)   # Convert the input to a float
    number2 = float(user_input2)
    print("The sum of", number1, "and", number2, "is", number1 + number2)
except:
    print("That is not a number.")
