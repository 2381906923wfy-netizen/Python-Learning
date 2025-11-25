class milktea:
    def drink(self):
        pass

class coco(milktea):
    def drink(self):
        print('I am drinking Coco.')

class chagee(milktea):
    def drink(self):
        print('I am drinking Chagee.')
        
def enjoy(milktea:milktea):
    milktea.drink()

enjoy(chagee())
enjoy(coco())
