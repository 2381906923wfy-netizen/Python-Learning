money = 5000000
def bank(x):
    balance = money
    if x == '1':
        print(f'Your balance is {balance}.')
    if x == '2':
        withdraw = input(f'Your left balance is {balance}. How much do you want to withdraw?')
        balance = balance - int(withdraw)
        print(f'Success! Now your current balance is {balance}.')
    if x == '3':
        save = input('How much do you intend to save?')
        balance = balance + int(save)
        print(f'Success! Your current balance is {balance}!')


name = input('Welcome! What is your name?')
print(f'Hello,{name}!\n')
while True:
    x = input('Type 1 to check balance\nType 2 to withdraw\nType 3 to save\nType "break" to exit.\n')
    if x == 'quit':
        print('Bye!')
        break
    bank(x)