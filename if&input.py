#data
#age
adult = 18
senior=60
#ticket price
kid = 'Your ticket price is RM 12'
adult_price = 'Your ticket price is RM 30'
senior_price = 'Your ticket price is RM 15'
true = 'Welcome to our cinema'
#input
input_age = int(input('Please enter your age: '))
input_ticket = str(input('Do you have ticket (yes/no): '))

#if process
if input_ticket.lower() == 'no':
    if input_age < adult:
        print('You are a child')
        print(kid)
    elif input_age >= adult and input_age < senior:
        print('You are an adult')
        print(adult_price)
    else:
        print('You are a senior citizen')
        print(senior_price)

if input_ticket.lower() == 'yes':
    print(true)