# class student:
#     def __init__(self):
#         self.__marks = None
#
#     def set(self,m):
#         if m>=35 and m<=100:
#             self.__marks = m
#         else:return  "failed"
#     def get(self):
#        return self.__marks
# s1 = student()
# s1.set(36)
# print('the total marksis',s1.get())


#-----------------------day3-------------------------------------------------------------

# arr = [1,2,3,4,6,7,8]
# key = 3
# print(key in arr)
# print(key not in arr)

#
# a = 'deekshi'
# print('f' in a)
# print('dk' in a)
# print('dee' in a)
# print('k' in a)

# arr = ['deekshi','rakshi','lion','adarsh']
# arr2 = ['deekshi','lion','rakshi','adarsh']
# print(arr is arr2)
# print(arr[0] is arr2[0])
# print(arr[2] is not arr2[1])  #false
# print(arr[2] is   arr2[1])  #false

# a = 0
# print('pos' if a>0 else 'negetive' if a<0 else 'zero')



arr  = [1,2,3,4,5,8,3]
arr1  = [1,2,3,4,5,8,3]
arr3 = arr
print(arr is arr3)
arr[0] = 3030
print(arr3)


