''' Class deep diving
(1) INCAPSULATION
(2) INHERITANCE
(3) POLIMORPHISM
'''

print("====== INCAPSULATION ======")

''' c++, java, php, typescript --> publik , private, protected;
python --> Public, __private, _protected
'''


class Account ():
    # state
    description = " The class makes bank accounts"

    # constructor
    def __init__(self, owner, amount):
        self.__owner = owner
        self.__amount = amount

# method

    def get_balance(self):
        print(f"the owner {self.__owner} has {self.__amount} usd")

    def deposit(self, amount):
        print("deposit:",  amount)
        self.__amount += amount

    def withdraw(self, amount):
        print("deposit:",  amount)
        self.__amount -= amount

    @property  # --> getter obj ichidagi mahfiy malumotlarni tashqariga olib beradi
    def holder(self):
        return self.__owner

    @holder.setter
    def holder(self, new_owner):
        print("holder.setter:", new_owner)
        self.__owner = new_owner

    def change_ownership(self, new_owner):
        print("change_ownership:", new_owner)
        self.__owner = new_owner


my_account = Account("Shawn", 1000)
my_account.get_balance()

print("========")
my_account.deposit(3500)
my_account.withdraw(400)
my_account.get_balance()


# print("========")
# my_account.amount = 100000000
# my_account.owner = "Mathew"
# my_account.amount = 10000000000
# my_account.get_balance()

try:
    result = my_account.__amount
    print("result:", result)
except Exception as err:
    print(" No target state found", err)

# getter & setter
account_owner = my_account.holder  # --> state
print("current owner before:", my_account.holder)

# my_account.change_ownership("Mathew")
my_account.holder = "Mathew"
print("current owner after:", my_account.holder)
