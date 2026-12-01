name = input('please enter your name: ')
while name == '':
    print('you did not enter your name')
    name = input('please enter your name: ')

age = input('please enter your age: ')
while not age.isdigit() or int(age) <= 0:
    print('you did not enter a valid age')
    age = input('please enter your age: ')

print(f'Welcome {name}, you are {age} years old')
