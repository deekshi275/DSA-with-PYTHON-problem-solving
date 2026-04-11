#time complexity

#time = o(n)
# num = 24
# for i in range(1,num+1):
#     if num%i==0:
#         print(i)


#time = o(n/2)
# num = 24
# for i in range(1,num//2+1):
#     if num%i==0:
#         print(i)
# print(num)


#time = o(sqrt/n)
import math
#
# num = 24
# for i in range(1,int(math.sqrt(num)+1)):
#     if num%i==0:
#         print(i)
#         print(int(num/i))



num = 25
for i in range(1,int(math.sqrt(num))+1):
    if num%i==0:
        print(i)
for i in range(int(math.sqrt(num)),0,-1):
    # if num%i==0:
        print(int(num/i))