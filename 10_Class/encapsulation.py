class Bank:
    name="ABC"
    _branch="Mumbai"
    __amount= 1000

b=Bank()
print(b.name)
print(b._branch)
print(b._Bank__amount) #Name Mangling
print(b.__amount)
