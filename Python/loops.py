#for - print tables of 12
# for i in range(12,121,12):
#     print(i)

#while
# i=1
# while(i<=5):
#     print(i)
#     i=i+1

#while
# i=2
# while(i<=10):
#     print(i)
#     i=i+1

#iterations
#i=2, while(2<=10) (T) i=2+1=3, i=3
#i=3,while(3<=10) (T) i=3+1=4, i=4
#i=4,while(4<10)(T) i=4+1=5,i=5
#i=5,while(5<10)(T) i=5+1=6,i=6
#i=6,while(6<10)(T) i=6+1=7,i=7
#i=7,while(7<10)(T) i=7+1=8,i=8
#i=8,while(8<10)(T) i=8+1=9,i=9
#i=9,while(9<10)(T) i=9+1=10,i=10
#i=10,while(10<=10)(T) i=10+1=11,i=11
#i=11,while(11<=10)(T) i=11+1=12,i=12 --- this will not be printed

#nested loops
# for i in range(3):
#     for j in range(2):
#         print(i,j)


#nested loops
# for i in range(5):
#     for j in range(4):
#         print(i,j)        

#write a program which can take the password from user and try to match it with your password variable
# if it matches print the password and proceed ahead 
# if not ask the same user to enter the password again    

# mypass = "Test"
# user_pass = " "
# while user_pass != mypass:
#     user_pass = input("Enter your password:")
# print("correct password")    


#write a ATM pin program, where you need to check if the original password matches 
# with the one entered by the user
#use loop,conditioning and break

# mypin = "12345"
# attempts =0
# max_attempts=3

# while attempts < max_attempts:
#         user_pin = input("Enter your pin:")
#         if user_pin == mypin:
#             print("Login successful")
#             break
#         else:
#               print("Enter the correct pin:")   
#               attempts = attempts+1

#using for loop

mypin="12345"
#while True:
user_pin = input("Enter your pin:")
if user_pin == mypin:
    print("Login success:")
    #break
else:
    print("Enter the correct pin")
