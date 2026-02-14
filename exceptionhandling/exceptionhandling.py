#ZeroDivisionError = this error will occur when you try to divide number by zero
#name error = if variable is not declear
#index error = when givin index is not there or out of range
#Type error = if you trying to operant on two different datatype
#attribute error = if the variable is called in invalid  function or spelling mistake  for example upper() =uppercase()
#module not found error = importing wrong module
#key error = if you tring to access a key which is not present in the dict
#value error = when we trying to convert string datatype to int
#file not found error = when file is not there
# expections handling is mainly used for smooth executionif you we did use in our program we can tent to see our program crash


try:
    a=7
    b=0
    print(a/b)
except ZeroDivisionError:
    print ("the number can not be divisiable by zero")
else:   #this will execute if try is run successfully
    print("operation was successfull")
finally:
    print("Operation was successfull")


try:
    a=17
    b=[1,2,3]
    print(b[2])
    print(b[7])
except NameError:
    print("variable has to be defined before access them")
except IndexError:
    print("the value you try to access is out of index")
else:
    print("only if all the statement in try is executed")

