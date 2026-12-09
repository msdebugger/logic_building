class Bank:
    name = "ABC" 
    __amount= 1000

    def get_amount(self):
        return self.__amount


    def set_amount(self):
        return self.__amount+ 100

b= Bank()

print(b.get_amount())
print(b.set_amount())