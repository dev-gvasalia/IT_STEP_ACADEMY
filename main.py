#1
sentence = "Python is an interesting programming language"

print(len(sentence))
print(sentence[0:10])
print(sentence[-10:])
print(sentence.replace("interesting","powerful"))
print(sentence.upper())
print(sentence.lower())

#2
name = input('name:')
surname = input('surname:')
age = int(input('age:'))
city = input('city:')
favorite_language = input('favorite language:')
hobby = input('your hobby:')

print('========== MY PROFILE ==========')
print(f'\nName: {name}')
print(f'Surname: {surname}')
print(f'Age: {age}')
print(f'City: {city}')
print(f'Favorite programming language: {favorite_language}')
print(f'Hobby: {hobby}')
print('\n================================')