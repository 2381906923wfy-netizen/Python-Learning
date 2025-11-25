from fangyu_profit import filereader,jan_file,feb_file
from pyecharts.charts import Bar
from pyecharts.options import *
from pyecharts.globals import ThemeType

jan_data = jan_file('C:/users/23819/PycharmProjects/PythonProject/一月营业额.txt')
feb_data = feb_file('C:/users/23819/PycharmProjects/PythonProject/二月营业额.txt')

list1 = jan_data.read_data()
list2 = feb_data.read_data()

list_all = list1 + list2

data_dict = {}
for record in list_all:
    if record.date in data_dict.keys():
        data_dict[record.date] += record.money
    else:
        data_dict[record.date] = record.money


bar = Bar()
bar.add_xaxis(list(data_dict.keys()))
bar.add_yaxis('Sales',list(data_dict.values()))
bar.set_global_opts(
    title_opts=TitleOpts(title = 'Daily profit')
)

bar.render('Daily profit.html')