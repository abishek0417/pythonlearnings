
#public=can be accesable anywhere
#protedcted=can be accesiable outside if class and fun inheritance class
#private=can be assesible within the class only




class BankingAccount:
    def __init__(self,owner,balance):
        self.owner=owner #it is a public variable
        self._balance=balance #it is protected
        self.__pin=1234 #it is private

    def displayAccountInformation(self):
        print(f"owner:{self.owner}")
        print(f"balance:{self._balance}")

     # it is protected method
    def __verifypin(self,pin):
        return pin==self.__pin

    def _get_balance(self):
        print(self._balance)
    def withdrawamount(self,amount,pin):
        if self.__verifypin(pin):
            if amount<=self._balance:
                self._balance-=amount
                print(f"withdraw:${amount} and newbalance=${self._balance}")
            else:
                print("insufficent balance")
        else:
            print("invalid pin")
account=BankingAccount("abishek",40000)
print(account.owner)
print(account._balance)
account.displayAccountInformation()
account.withdrawamount(amount=int(input("enter the amount to withdraw : ")),pin=int(input("enter the pin : ")))
account._get_balance()
account.withdrawamount(1000,1234)
#print(account.__pin)