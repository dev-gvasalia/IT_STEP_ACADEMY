#1
l = [1, 45, 3, 57, 30]

summary = 0

for i in l:
    summary += i

average = summary / len(l)

print(f"summary: {summary}")
print(f"average: {average}")

#2
l1 = ['a', 'b', 2, 4, 2, 'c', 'j', 1, 'b', 'd', 'c', 4, 1]

unique = []

for i in l1:

    if i not in unique:
        unique.append(i)

print(unique)

#3
import random

l2 = []

for i in range(20):
    rand_num = random.randint(-50,50)
    l2.append(rand_num)

l2_even = [i for i in l2 if i % 2 == 0]

print(f"orgiinal lsit: {l2}")
print(f"list that contains only even numbers: {l2_even}")

#4
persons = [
    ['Kelly', 'Simpson', 26],
    ['Erika', 'Stephens', 24],
    ['Cheryl', 'Dunn', 30],
    ['Amy', 'Larsen', 49],
    ['Christine', 'Gordon', 23],
    ['Monica', 'Huff', 38],
    ['David', 'Nixon', 36],
    ['Cindy', 'Escobar', 41],
    ['Cindy', 'White', 33],
    ['Joel', 'Hall', 43],
    ['Steven', 'Winters', 28],
    ['Alex', 'Cole', 68],
    ['Alex', 'Smith', 32],
    ['Alex', 'White', 42],
    ['Brittany', 'Thompson', 18],
    ['Ernest', 'Young', 43],
    ['Traci', 'Wells', 38],
    ['Andrew', 'Flores', 61],
    ['Christopher', 'Lewis', 29],
    ['Kevin', 'Willis', 57],
    ['Kayla', 'Lucas', 28],
    ['Michelle', 'Rush', 43],
    ['Thomas', 'Mason', 37]
]

while True:
    name = input("enter your name:")

    if name.lower() == "stop":
        break

    for i in range(len(persons)):

        n = persons[i][0]

        if name.capitalize() == n:
            break
    else:
        print(f"{name} is not in the persons list")
        continue

    surname = input("enter your surname:")

    if surname.lower() == "stop":
        break

    for j in range(len(persons)):

        n = persons[j][0]
        s = persons[j][1]

        if name.capitalize() == n and surname.capitalize() == s:
            print(f"your age is {persons[j][2]}")
            break
    else:
        print(f"{name} {surname} is not in the persons list")