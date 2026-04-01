
# #happy numbers
#
def sum_digit(num):
    res = 0
    while num!=0:
        last = num%10
        res=last**2 + res
        num = num//10
    return res

if __name__=="__main__":
    num = 19
    res = sum_digit(num)
    # print(res)
    while res!=1 and res!=4:
        res = sum_digit(res)
        # print(res)
    if res==1:
        print('happy')
    else:
        print('not happy')


# #happy numbers 1-10000
#
# def sum_digit(num):
#     res = 0
#     while num!=0:
#         last = num%10
#         res=last**2 + res
#         num = num//10
#     return res
#
# if __name__=="__main__":
#     for i in range(1,10000):
#         num = i
#         res = sum_digit(num)
#         # print(res)
#         while res!=1 and res!=4:
#             res = sum_digit(res)
#             # print(res)
#         if res==1:
#             print(num)












# def sum_digit(num):
#     res = 0
#     while num!=0:
#         last = num%10
#         res  = last+res
#         num = num//10
#     return  res
#
# n = 14
# res = sum_digit(n)
# nu = n+1
# while sum_digit(n)*2!=sum_digit(nu):
#     nu+=1
# print(nu)

