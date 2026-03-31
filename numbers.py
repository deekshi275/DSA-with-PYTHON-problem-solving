# n = 10
# for i in range(1,n+1):
#     if i%2!=0:
#       print(i,end=' ')
#     else:
#         print(' ',i)
#
# for i in range(1,n+1):
#     # if i%2!=0:
#     #     print(i,i+1)
#
# for i in range(1,n+1,2):
#     print(i,i+1)
from itertools import count


# n = 12
# for i in range(1,n+1//2):
#     if n%i==0:
#         print(i)
# print(n)


# n = 12
# list = []
# for i in range(n,1000):
#     if i%n==0:
#         list.append(i)
#
# print(max(list))



# n = 100
# sum = 0
# for i in range(1,n+1):
#     sum+=i
# print(sum)



# def fun1(num):
#     sum = 0
#     for i in range(1,num+1//2):
#         if num%i==0:
#             sum+=i
#     return  sum
# num = 28
# sum = fun1(num)
# if sum == num:
#     print('perfct')
# else:
#     print('not perfect')

# num = 232
# n = num
# res = 0
# while num!=0:
#     last = num%10
#     res = res*10+last
#     num//=10
#
# print(res)
# print(n)
# if n == res:
#     print('poly')
# else:
#     print('notpoly')

# def poly(num):
#     res = 0
#     while num != 0:
#         last = num % 10
#         res = res * 10 + last
#         num //= 10
#     return  res
# if __name__=='__main__':
#     num = 140
#     p = poly(num)
#     if num==p:
#         print('poly')
#     else:
#         print('not poly')


#check polindrome up to 10000
# def poly(num):
#     res = 0
#     while num!=0:
#         last  = num%10
#         res = res*10+last
#         num = num//10
#     return res
# for i in range(1,1000):
#     num = i
#     p = poly(num)
#     if p==num:
#         print(num)
# #
#
# def perfect(n):
#     sum = 0
#     for i in range(1,n+1//2):
#         if n%i==0:
#             sum+=i
#     return sum
#
# if __name__=='__main__':
#     for i in range(1,10000):
#         n=i
#         p = perfect(n)
#         if p==n:
#             print(n)




# def revers(n):
#     res = 0
#     while n!=0:
#         last = n%10
#         res = res*10+last
#         n = n//10
#     return res
#
# if __name__=='__main__':
#     count =0
#     for i in range(1,1000):
#         num = i
#         r = revers(num)
#         if r==num:
#             print(num)
#             count+=1
#         if count==50:
#             break

    # k =1
    # count = 0
    # while True:
    #     r = revers(k)
    #     if k==r:
    #         print(k)
    #         count+=1
    #     if count==50:
    #         break
    #     k+=1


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
#     x = int (input('entar a number'))
#     count = 0
#     sum = 0
#     for i in range(1, 1000):
#         num = i
#         r = revers(num)
#         if r == num:
#             sum +=num
#             count += 1
#         if count == x:
#             print(sum/x)
#             break


# def revers(n):
#     res = 0
#     while n!=0:
#         last = n%10
#         res = res*10+last
#         n = n//10
#     return res
#
# if __name__=='__main__':
#     x = int(input('enter a number'))
#     count = 0
#     sum = 0
#     k = 1
#     while True:
#         r = revers(k)
#         if r==k:
#             sum+=k
#             count+=1
#         if count ==x:
#             print(sum/x)
#             break
#         k+=1



#
# x = int(input('enter a number'))
# def fact_count(n):
#     count = 0
#     for i in range(1,x+1):
#         if x%i==0:
#             count+=1
#     return count
#
#
# fact = fact_count(x)
# print('total count',fact)


# x = int(input('enter a number'))
# def fact_count(n):
#     count = 0
#     for i in range(1,x+1):
#         if x%i==0:
#             count+=1
#     return count
#
# fact = fact_count(x)
# if fact==2:
#     print('prime number')
# else:
#     print('not a prime')



# def fact_count(n):
#     count = 0
#     for i in range(1,n+1):
#         if n%i==0:
#             count+=1
#     return count
#
# if __name__=='__main__':
#     for i in range(1,10000):
#         count = 0
#         num = i
#         fact = fact_count(i)
#         if fact==2:
#             count+=1





