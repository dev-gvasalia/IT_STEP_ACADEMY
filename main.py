#1

d = {i:i**2 for i in range(1,11)}
print(d)

#2

products = [
    {"cola": {
        "price": 1.5,
        "quantity": 10
    }},
    {"fanta": {
        "price": 2.5,
        "quantity": 5
    }},
    {"snickers": {
        "price": 3.5,
        "quantity": 12
    }},
    {"water": {
        "price": 4.5,
        "quantity": 8
    }},
    {"beer": {
        "price": 6.5,
        "quantity": 5
    }}
]

for i in products:
    for j in i:
        print(j)

summary = 0

for i in products:
    for j in i.values():
        summary += j["price"] * j["quantity"]

print(summary)

#3

fruits = {}

while True:
    fruit = input("enter the name of fruit:").strip().lower()

    if fruit == "stop":
        print(fruits)
        break 
    else:
        if fruit in fruits:
            fruits[fruit] += 1
        else:
            fruits[fruit] = 1
