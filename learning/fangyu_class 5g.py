class Phone:
    def __init__(self, is_5g_able):
        self.__is_5g_able = (is_5g_able == '5G')
    def __check_5g(self):
        if self.__is_5g_able:
            print('5g is functioning.')
        else:
            print('5G is close. 4G is used currently.')
    def call_by_5g(self):
        self.__check_5g()
        print('Calling now.')

phone = Phone('5G')
phone.call_by_5g()