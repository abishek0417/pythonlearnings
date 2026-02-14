import numpy as np
from pandas import Series

arr = Series([15, 35, 55, 75])
print(arr)

print('\nValues in this Array     : ',arr.values)
print('Index Values of this Array : ',arr.index)

arr1 = Series([25, 50, 75, 100, 125], index=[2, 4, 6, 8, 10])
print(arr1)

print('\nValues in this Array     : ', arr1.values)
print('Index Values of this Array : ', arr1.index)

arr2 = Series([2, 33, 66, 70, 15], index = ['a', 'e', 'i', 'o', 'u'])
print('\nValues in this Array     : ', arr2.values)
print('Index Values of this Array : ', arr2.index)

arr4 = Series(np.arange(6))
print(arr4) # print(arr)

# Here, we are assigning the index names.
arr5 = Series(np.arange(6), index = ['a', 'b', 'c', 'd', 'e', 'f'])
print(arr5)

new_arr = Series([2, 33, 66, 70, 15], index=['a', 'e', 'i', 'o', 'u'])
print(new_arr)
print('\nValues in this Array     : ', new_arr.values)
print('Index Values of this Array : ', new_arr.index)
print(' ')

# Assigning New Index Values
new_arr.index = [1, 2, 3, 4, 5]
print(new_arr)
print('\nValues in this Array     : ', new_arr.values)
print('Index Values of this Array : ', new_arr.index)

f_dict = {'apples': 500, 'kiwi': 20, 'oranges': 100, 'cherries': 6000}
print('Dictionary Items')
print(f_dict)

arr = Series(f_dict)
print('\nArray Items')
print(arr)

f_dict = {'apples': 500, 'kiwi': 20, 'oranges': 100, 'cherries': 6000}
new_list = ['apples', 'cherries', 'kiwi', 'orange']

arr = Series(f_dict, index=new_list)
print('Array Items')
print(arr)

arr1 = Series([22, 44, 66, 88, 108])
print(arr1)
print(arr1[0])
print(arr1[4])

arr1 = Series([22, 33, 44, 55], index = ['a', 'b', 'c', 'd'])
print(arr1)

print('b' in arr1)
print('c' in arr1)
print('f' in arr1)

arr5 = Series([2, 4, -6, 8, -7], index = ['a', 'e', 'i', 'o', 'u'])

print(arr5+3)