num1 =float(input("Enter your 1st num"))
           
num2 =float(input("Enter your 2nd num"))

# add = num1+ num2
# print("Addition:", add)

# sub = num1 - num2
# print("Subtraction:", sub)

# mul = num1 * num2
# print("Multiplication:", add)

# div = num1 / num2
# print("Division:", div)

# second method using conditional statements
Op1 = "Addition"
Op2 ="Subtraction"
Op3 ="Multiplication"
Op4="Division"

if num1+num2:
    print(Op1)
elif num1-num2:
    print(Op2)    
elif num1 * num2:
    print(Op3)
else:
    print(Op4)        
