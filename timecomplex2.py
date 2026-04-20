#euclide algoritham to HCF
from itertools import count

# a = 20
# b = 15
#
# while a!=b:
#     if a>b:
#         a= a-b
#     else: b = b-a
# print(a)


#gabrial lane HCF timecomplexity = o(log(min(a,b)))
# a = 12
# b = 18
#
# while a!=0 and b!=0:
#     if a>b:
#         a=a%b
#     else:b = b%a
# if a!=0:
#     print(a)
# else:print(b)
#
# arr = [1,2,1,3,4,2]
# count = {}
#
# for num in arr:
#     count[num] = count.get(num,0) + 1
#
# print(count)


# numbers of sub arrays in array
# arr =[4,5,3,2,9]
#
# for i in range(0,len(arr)):
#     for j in range(i,len(arr)):
#         for k in range(i,j+1):
#             print(arr[k],end=' ')
#         print()
#



# arr = [2,7,11,15]
# target = 9
# def two(arr,target):
#     h = {}
#
#     for i in range(len(arr)):
#         num = target - arr[i]
#         if num in h:
#             return i,h[num]
#         else:h[arr[i]]=i
#
# print(two(arr, target))


# s ="anagran"
# t ="nagaram"
#
# def ana(s,t):
#     if len(s)!=len(t):
#         return False
#     h = {}
#     for i in s:
#         h[i]=h.get(i,0)+1
#     for j in t:
#         if j not in  h or h[j]==0:
#             return False
#         h[j]-=1
#     return True
#
# print(ana(s,t))


#write a progrm to find maximunm sum of sub array whose size is equl to l(3)



# def windo(arr,l):
#     windo_sum  = sum(arr[:l])
#     max_sum = windo_sum
#
#     for i in range(l,len(arr)):
#         windo_sum = windo_sum - arr[i-l] + arr[i]
#         max_sum = max(windo_sum,max_sum)
#     return  max_sum
#
# arr = [-4,-5,-3,-2,-9]
# l = 3
# print(windo(arr,l))
#













# arr = [10,10,10,30,20,20,10,"deekshi",'deekshi']
# h = {}
# for i in arr:
#     h[i] = h.get(i,0)+1
# print(h)





