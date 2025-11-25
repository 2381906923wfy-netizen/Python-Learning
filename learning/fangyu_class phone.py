class Phone:
    def __init__(self, brand, storage, battery, version):
        self.brand = brand
        self.storage = storage
        self.__battery = int(battery)
        self.version = version

    def __voltage_check(self):
        if self.__battery >= 40:
            print('It is safe to function the phone.')
    def voltage_check(self):
        self.__voltage_check()

iPhone = Phone('iPhone','256G','100','17')
iPhone.voltage_check()