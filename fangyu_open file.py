
with open('C:/users/23819/PycharmProjects/PythonProject/fangyu_open file','w',encoding='utf=8') as f:
    f.write('txt\ntxt abc\n very wow\nchloroplast txt txt txt')
with open('C:/users/23819/PycharmProjects/PythonProject/fangyu_open file', 'r', encoding='utf=8') as f:
    print(f.read().count('txt'))
