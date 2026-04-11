#write a program to impliment binary search algorithm
# arr = [1,2,3,4,5,6,7,8,9]
# key = 9
# def binary(arr,key):
#     start = 0   #0
#     end = len(arr)-1 #8
#
#     while start<=end:
#         mid = (start + end )// 2  #8
#         if arr[mid]==key:   #9==9
#             return mid
#         elif arr[mid]>key:  #8>9
#             end = mid-1
#         else:
#             start = mid+1   #8
#     return -1
# print(binary(arr, key))


#wtp to impliment bubble sort algorithm

# arr =[32,19,21,7,3,2]
#
# def bubble(arr):
#     for i in range(len(arr)):
#         for j in range(len(arr)-1):
#             if arr[j]>arr[j+1]:
#                 arr[j],arr[j+1]=arr[j+1],arr[j]
#     print(arr)
# bubble(arr)




#wtp to compare two arr
# def compare(arr,arr1):
#     if len(arr)!=len(arr1):
#         return False
#     for i in range(len(arr1)):
#         if arr[i]!=arr1[i]:
#             return False
#     return True
# def poly(arr):
#     i = 0
#     j = len(arr)-1
#     while i<j:
#         arr[i],arr[j]=arr[j],arr[i]
#         i+=1
#         j-=1
#     return arr
#
#
#
# arr =[1,2,3,4,5,6]
# arr1= poly(arr)
# print(compare(arr,arr1))







#time complexity










arr = [1, -3, 5, -2, 6, -1]

def m_s(arr):
    windo_sum = sum(arr)
    right = len(arr)-1
    max_sum = 0
    for i in range(len(arr)):
        windo_sum = windo_sum - arr[i]
        max_sum = max(max_sum,right-i+1)
    return max_sum
print(m_s(arr))