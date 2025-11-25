balance = 20000
for worker in range(1,21):
    import random
    num = random.randint(1,10)
    if balance>0:
        if num <= 5:
            print(f"The worker{worker} cannot get salary due to his performance of {num}")
        else:
            balance = balance-2000
            print(f'The worker{worker} can get the salary as the performamce is {num}, left balance is {balance}.')
    else:
        print(f'The last worker{worker} cannot get salary because the balance runs out.')
        break