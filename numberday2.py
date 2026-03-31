# # # def revers(n):
# # #     res = 0
# # #     while n!=0:
# # #         last = n%10
# # #         res = res*10+last
# # #         n = n//10
# # #     return res
# # #
# # # if __name__=='__main__':
# # #     x = int(input('enter a nummber'))
# # #     sum = 0
# # #     count = 0
# # #     for  i in range(1,10000):
# # #         num = i
# # #         p = revers(num)
# # #         if p==num:
# # #             sum+=num
# # #             count+=1
# # #         if count==x:
# # #             print(sum/x)
# # #             break
# #
# #
# # def fact_count(n):
# #     count = 0
# #     for i in range(1,n+1):
# #         if n%i==0:
# #             count +=1
# #     return count
# #
# # x = int(input('enter a number'))
# # sum = 0
# # for i in range(1,x+1):
# #     x = i
# #     f = fact_count(x)
# #     if f ==2:
# #         sum+=x
# # print(sum/x)
# #
# #
# #
#
#
# def revers(n):
#     res = 0
#     while n!=0:
#         last = n%10
#         res = res*10+last
#         n = n//10
#     return res
#
# if __name__=='__main__':
#     # k=1
#     # row = int(input('enter a row'))
#     # for i in range(1,row+1):
#     #     for j in range(1,i+1):
#     #         while(True):
#     #             if k==revers(k):
#     #                 print(k,end=' ')
#     #                 k+=1
#     #                 break
#     #             k+=1
#     #     print()
#
# #write a program to count the digits on the given number
# #
#
from itertools import count

num = 153

def amst(num):
    count = 0
    while num!=0:
        num//=10
        count+=1
    return  count
c = amst(num)

def last(num):
    sum = 0
    while num!=0:
        last = num%10
        sum += last**c
        num//=10
    return  sum

for i in range(1,1000):
