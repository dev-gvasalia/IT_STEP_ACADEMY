#1
a = float(input('enter the elength of the first leg:'))
b = float(input('enter the length of the second leg:'))

h = ((a ** 2) + (b ** 2)) ** 0.5
s = (a * b) / 2

print(f'Hypotenuse:{h}\nArea:{s}')

#2 
seconds = int(input('enter the number of seconds:'))
hour = (seconds // 3600)
minutes = (seconds % 3600) // 60
remaining_seconds = seconds % 60

print(f'{hour}:{minutes}:{remaining_seconds}')
