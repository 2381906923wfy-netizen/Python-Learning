def check(x):
    if x>= 37.7:
        print(f'Your temperature is {x}, 隔离.')
    else:
        print(f'Your temperature is {x}, safe to enter.')

check(37.1)
check(38)