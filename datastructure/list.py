import random

import random
l10=[[1,4,7],[2,3,5],[8,9,10]]
print(l10[2])
print(l10[2][2])
#print(dir(l10))
l9=[1,2,3,4,5,6]
print(l9[2:5])
print(l9[2:])
print(l9[::-1])
print(l9[:2])
a=[1,4,7,8,9,10,12,14]
print(a)
print(a[2:5])
print(a[5:2:-1])
b=['apple','grape','orange','banana']
print(b)
random.shuffle(b)
print(b)
r=random.randint(1,5)
print(r)


import random
def generate_otp(length=6):
    # Generate a numeric OTP of the given length
    otp = ''.join([str(random.randint(0, 9)) for _ in range(length)])
    return otp
# Example usage:
otp = generate_otp(4)
print(f"Your OTP is: {otp}")