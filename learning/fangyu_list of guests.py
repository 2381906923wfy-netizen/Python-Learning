guests = ['frank','jena','gibbs']
print('The guests invited are', ','.join(guests).title(),'.')
del guests[2]
print(guests)
guests.append('iris')
print(guests)
guests.insert(0,'olivia')
print('\nhere is the original list:',guests)
print('\nhere is the sorted list:', sorted(guests))
print('here is the alphabetical list', end='')
guests.sort(reverse= True)
print(guests)