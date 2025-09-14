print("Simple Calculator")
print("1.Addition")
print("2.Substraction")
print("3.Multiplication")
print("4.Division")

Operations = int(input("Enter the option(1,2,3,4)>> "))
num1 = float(input("Enter num1>> "))
num2 = float(input("Enter num2>> "))

if Operations==1:
    print(num1+num2)
elif Operations==2:
    print(num1-num2)
elif Operations==3:
    print(num1*num2)
elif Operations==4:
    print(num1/num2)
else:
    ("Invalid option! please try again")