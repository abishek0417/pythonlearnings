class Header:
    def __init__(self):
        print("""
                     ---------------------------------------------------------
                     welcome to tamilnadu electric city board
                     it is maintained by tamilnadu government
                     bill calculation are calculator based on below table

                     ---------------------------------------------------------
            """)
class footer:
    def __init__(self):
        print("""
                     ---------------------------------------------------------
                                    Thankyou😄
                     please pay bill on time, otherwish your connection will be disconnected
                     it is maintained by tamilnadu government
                     bill calculation are calculator based on below table
                     https://www.biob.in/2023/04/04/tneb.html#google_vignette

                     ---------------------------------------------------------
            """)
class billgeneration:
    def __init__(self,noofunit):
        self.noofunit=noofunit

    def billcalculator(self):
        if self.noofunit<=100:
            billamount=0
        elif self.noofunit<=200:
            billamount=(self.noofunit-100)*2.35
        elif self.noofunit<=400:
            billamount=(100*2.35)+(self.noofunit-200)*4.70
        elif self.noofunit<=500:
            billamount=(100*2.35)+(200*4.70)+(self.noofunit-400)*6.30
        elif self.noofunit<=600:
            billamount=(300*4.70)+(100*6.30)+(self.noofunit-500)*8.40
        elif self.noofunit<=800:
            billamount=(300*4.70)+(100*6.30)+(100*8.40)+(self.noofunit-600)*9.45
        elif self.noofunit<=1000:
            billamount=(300*4.70)+(100*6.30)+(100*8.40)+(200*9.45)+(self.noofunit-800)*10.45
        else:
            billamount = (300 * 4.70) + (100 * 6.30) + (100 * 8.40) + (200 * 9.45) + (200*10)
        return billamount
u=int(input("enter the unit : "))
h=Header()
b=billgeneration(u)
total_amount=b.billcalculator()
print(total_amount)
f=footer()
