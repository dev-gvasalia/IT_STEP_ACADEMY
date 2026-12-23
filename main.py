#1
num = int(input('enter teh number:'))
result = 1

if num < 0 :
    print('the number should not be negative')
elif num == 0 :
    result = 1
else:
    for i in range(1,num+1):
        result *= i

    print(f'factorial of {num}: {result}')

#2

import random

x = random.randint(1,100)
lives = 5

while lives > 0:
    guess = int(input('guess teh number between 1-100:'))
    if guess == x:
        print("correct! you won!")
        break
    else:
        lives -= 1

        if guess > x:
            print("your guess is greater than the number,pick smaller")
        else:
            print("your guess is smaller than the number,pick greater")
else:
    print("you lose!you have used all attempts")


#3
price = 50

print("service costs 50 lari")

while price > 0:
    money = int(input("put your money here,the machine only accepts 5,10 and 20 lari banknots:"))

    if money != 5 and money != 10 and money != 20:
        print("the banknot is not valid")
    else:
        if money > price:
            money -= price
            price = 0
            print(f"you have {money} lari left")
        else:
            price -= money
            print(f"{money} lari is payed,you have {price} lari left to pay")
print("purchased succsesfuly")