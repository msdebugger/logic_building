class Bank:
    def __init__ (self, amount):
        self.__amount = amount

    @property
    def amount(self):
        return self.__amount      

    @amount.setter
    def amount(self, new_amount:float ):
        return self.__new_amount

b=Bank(100)
print(b.amount)
print(b.amount, 102)
