from os import close

with open('C:/users/23819/PycharmProjects/PythonProject/bill.txt','r', encoding='utf-8') as f,\
     open('C:/users/23819/PycharmProjects/PythonProject/bill_no_test.txt','a',encoding="utf-8") as t:
        for lines in f.readlines():
            if '测试' not in lines:
                t.write(lines)
