while True:
    age = input('Please type in your age here(or type "quit" to quit).')
    if age.strip() == 'quit':
        break
    elif not age.isdigit():
        print('Please type in a valid number.')
    if int(age) >= 18:
        print('You are allowed to enter.')
    else:
        print('Get the fuck away!')