# hermetyzacja - ukrywanie pól
# enkpsulacja - ukrywanie pól i wystawianie metod do odczytu i zapisu
# gettery, settery

class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        # pole prywatne
        # name mangling
        self.__balance = balance

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
        else:
            print("Invalid deposit amount")


account = BankAccount("Radek", 2500)
# AttributeError: 'BankAccount' object has no attribute '__balance'.
# Did you mean '.get_balance' instead of '.__balance'?
print(account.__balance)

print(account.get_balance())
