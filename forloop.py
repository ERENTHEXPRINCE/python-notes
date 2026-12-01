print('please wait 5 seconds')

for i in range(5, 0, -1):
    print(i)
    import time
    time.sleep(1)

print("thanks for waiting")
name = input('please enter your name: ')
while name == '':
    print('you did not enter your name')
    name = input('please enter your name: ')
print(f'Welcome {name}')
for letter in name:
    print(letter)
    time.sleep(1)

for letter in name:
    print (letter, end = ' ')

for letter in name:
    print(letter, end = '-')