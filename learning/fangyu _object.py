from importlib.util import source_hash
from tkinter.font import names


class notebook:
    name = None
    size = None
    pages = None
    def sound(self):
        import winsound
        winsound.Beep(3000,3000)

notebook_1 = notebook()
notebook_1.size = 'A4'
notebook_1.pages = 40
notebook_1.name = 'gayoku'
print(f'The brand of the notebook is {notebook_1.name}')
notebook_1.sound()



