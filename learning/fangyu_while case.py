i = 0
list = []
while i <= 100:
    print(i)
    list.append(i)
    i = i +1
if i > 100:
    print(f'finish, the sum of all the figure is {sum(list)}')