#1
weight = float(input("enter your weiht(kg):"))
height = float(input("ener you height(m):"))

bmi = weight / (height ** 2)

if bmi < 19:
    print("underweight")
elif 19 <= bmi <= 25:
    print("normalweight")
else:
    print("overweight")

#2
a = float(input("enter the first number:"))
b = float(input("enter the second number:"))
operator = input("enter the mathematical operator you want to use:")



if operator == "+":
    print(a + b)
elif operator == "-":
    print(a - b)
elif operator == "*":
    print(a * b)
elif operator == "/":
    print(a / b)
elif operator == "//":
    print(a // b)
elif operator == "%":
    print(a % b)
else:
    print("invalid operator")



#3
num1 = float(input("enter the first numebr:"))
num2 = float(input("enter the second number:"))
num3 = float(input("enter the third number:"))

if num1 == num2 or num2 == num3 or num1 == num3:
    print("two of three numbers are same.the number must be different")
else:
    max_num = None
    if num1 > num2 and num1 > num3:
        max_num = num1
    elif num2 > num1 and num2 > num3:
        max_num = num2
    elif num3 > num1 and num3 > num2:
        max_num = num3
    print(f"the greatest num is {max_num}")