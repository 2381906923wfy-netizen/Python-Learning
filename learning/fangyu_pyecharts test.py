from pyecharts.charts import Bar
from pyecharts import options as opts

bar = (
    Bar()
    .add_xaxis(["A", "B", "C", "D"])
    .add_yaxis("示例", [10, 20, 30, 40])
    .set_global_opts(title_opts=opts.TitleOpts(title="Bar-基本示例"))
)
bar.render("bar_test.html")  # 在当前目录下生成 bar_test.html 文件
