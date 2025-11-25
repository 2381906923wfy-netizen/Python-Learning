class iphone15:
    brand = 'iPhone'
    my_software = 'iOS16'

    def facetime_15(self):
        print(f'You are using {self.my_software} software to call.')

class iphone16(iphone15):
    my_software = 'iOS17'
    def facetime_16(self):
        self.facetime_15()

phone = iphone16()
phone.facetime_16()