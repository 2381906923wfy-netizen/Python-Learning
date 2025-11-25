from pyecharts.charts import Line

line = Line()
line.add_xaxis(['china','the us','italy'])
line.add_yaxis('GDP',[300,200,100])
line.render()
