import mysql.connector
from mysql.connector import Error
class atm:
    def __init__(self,host,user,password,database):
        self.host=host
        self.user=user
        self.password=password
        self.database=database
        self.connection=None
        self.userid=None
        self.cursor=None
    def connect(self):
        try:
            self.connection=mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database)
            if self.connection.is_connected():
                self.cursor=self.connection.cursor(dictionary=True)
                print("Welcome! to Bank Of India")
        except Error as e:
            print(f"Error : {e}")
    def close(self):
        if self.connection.is_connected:
            self.cursor.close()
            self.connection.close()
            print("connection closed successfully")
    def login(self,username,pin):
        sql=f"select * from userinfo where name='{username}' and pin='{pin}'"
        self.cursor.execute(sql)
        user=self.cursor.fetchone()
        print(user)
        if user:
            self.userid=user['id']
            print(f"Welcome! {username}")
            return True
        else:
            print("Invalid username or pin")
    def balance(self):
        if not self.userid:
            print("You need to Login first!")
            return
        sql=f"select balance from userinfo where id={self.userid}"
        self.cursor.execute(sql)
        result=self.cursor.fetchone()
        if result:
            print(f"Your balance is : ${result['balance']:.2f}")
            return result['balance']
    def deposit(self,amount):
        if not self.userid:
            print("you need to Login first!")
            return
        if amount<=0:
            print("please enter correct amount")
            return
        sql = f"select balance from userinfo where id={self.userid}"
        self.cursor.execute(sql)
        result = self.cursor.fetchone()
        if result:
            sql = f"update userinfo set balance=balance+{amount} where id={self.userid:.2f}"
            self.cursor.execute(sql)
            self.connection.commit()
            print("deposited successfully")

    def withdraw(self,amount):
        if not self.userid:
            print("you need to Login first!")
            return
        result=self.balance()
        if result<amount:
            print("insufficent balance")
        else:
            sql = f"update userinfo set balance=balance-{amount} where id={self.userid}"
            self.cursor.execute(sql)
            self.connection.commit()
            print(f"withdrawal amount : ${amount:.2f}\nyour balance is : ${self.balance()}")

def main():
    a=atm("localhost","root","Starboy17","atm")
    a.connect()

    while True:
        print("\nATM MENU")
        print("1.Login     ")
        print("2.balance   ")
        print("3.deposit   ")
        print("4.withdraw  ")
        print("5.Exit      ")

        choice=int(input("Enter your choice : "))

        if choice==1:
            username=str(input("Enter your Username : "))
            pin=int(input("Enter the pin       : "))
            a.login(username,pin)
        elif choice==2:
            a.balance()
        elif choice==3:
            amount=int(input("Enter the amount to deposit"))
            a.deposit(amount)
        elif choice==4:
            amount=int(input("Enter the amount to Withdraw"))
            a.withdraw(amount)
        elif choice==5:
            print("Exiting ATM")
            a.close()
            break
        else:
            print("Invaild choice! please choose correct choice")

if __name__=="__main__":
    main()
