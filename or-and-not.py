#Starting
print('Welcome to our University')

#gpa input
a = float(input('Please enter your mathemathics GPA: '))
b = float(input('Please enter your chemistry GPA: '))
c = float(input('Please enter your physics GPA: '))
d = float(input('Please enter your english GPA: '))
e = float(input('Please enter your philosophy GPA: '))
f = float(input('Please enter your computer GPA: '))
g = float(input('Please enter your entrepreneurship GPA: '))

#average gpa calculations
total_gpa = a + b + c + d + e + f + g
average_gpa = total_gpa / 7
print(f'Your average GPA is: {average_gpa}')

#processing and output
#chemical engineering eligibility
if average_gpa >= 4.0 or average_gpa <= 3.50 and b >= 3.00:
    print('You are eligible for chemical engineering')
else:
    print('You are not eligible for chemical engineering')
#ai engineering eligibility
if average_gpa > 3.50 or average_gpa <= 3.00 and c >= 3.00:
    print('You are eligible for AI engineering')
else:
    print('You are not eligible for AI engineering')
#computer engineering eligibility
if average_gpa > 3.00 or average_gpa <= 2.50 and a >= 3.00 or b >= 3.00 or c >= 3.00 or d >= 3.00 or e >= 3.00 or f >= 3.00 or g >= 3.00:
    print('You are eligible for computer engineering')
else:
    print('You are not eligible for computer engineering')
#not eligible for any engineering
if average_gpa < 2.50:
    print('You are not eligible for our University')

#personal info
name = str(input('what is your name: '))
age = int(input('how old are you: '))
legal_age = 18
info = False #you can change this to True if you want to test the other conditions
if age < legal_age and info:
    print('You are not eligible for our University')
elif age >= legal_age and not info:
    print('You are not eligible for our University')
elif age < legal_age and not info:
    print('You are not eligible for our University')
else:
    print(f'Welcome to our University {name}')

