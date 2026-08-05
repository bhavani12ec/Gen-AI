# num1 = int(input("Enter your first number: "))
# num2 = int(input("Enter your second number: "))
# operator = (input("Enter your operator(+,-,*,/): "))
# match operator:
#     case"+":
#         print("Result: ", num1 + num2)
#     case"-":
#         print("Result: ", num1 - num2)
#     case"*":
#         print("Result: ", num1 * num2)
#     case"/":
#         print("Result: ", num1 / num2)
#     case"_":
#         print("Invalid operator")

###################
colour = input("Enter your traffic color(red,yellow,green):")
match colour:
    case"red":
        print("Please stop your vehicle")
    case"yellow":
        print("get ready to move your vehicle")
    case"green":
        print("You can GO")      