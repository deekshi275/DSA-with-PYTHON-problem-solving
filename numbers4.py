#hcf


# a = 12
# b = 8
# hcf = 1
#
# for i in range(1,min(a,b)+1):
#     if a%i==0 and b%i==0:
#         hcf = i
# print(hcf)


# def hcf(a,b):
#     hc = 0
#     for i in range(1,min(a,b)+1):
#         if a%i==0 and b%i==0:
#             hc = i
#     return hc
#
# print(hcf(12,48))




#lcm

# a = 90
# b = 6
#
# for i in range(max(a,b),(a*b)+1):
#     if i%a==0 and i%b==0:
#         print(i)


# def lcm(a,b):
#     for i in range(max(a,b),(a*b)+1):
#         if i%a==0 and i%b==0:
#             return i
#
# print(lcm(5,7))



# def lcm(a,b):
#     i = max(a,b)
#     j=a*b+1
#     while i<j:
#         if i%a==0 and i%b==0:
#             return i
#         i+=1
#
# a = 3
# b = 9
# print(lcm(a,b))



# def factorial(n):
#     res = 1
#     for i in range(1,n+1):
#             res = res*i
#     return res
# # print(factorial(5))
# n = 145
# num = n
# res = 0
# while num!=0:
#     last = num%10
#     res = res + factorial(last)
#     num = num//10
# print(n)

