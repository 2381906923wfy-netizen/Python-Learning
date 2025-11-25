class Phone:
    __is_5G_enable = False

    def __check_5g(self):
        if self.__is_5G_enable:
            print('The phone is calling.')
        else:
            print('5G is close.4G is used currently.')

    def call_by_5g(self):
        self.__check_5g()
        print('Calling now.')

phone = Phone()
phone.call_by_5g()
