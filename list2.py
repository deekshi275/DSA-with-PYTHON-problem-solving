#wpt to avg of list
# arr = [12,23,34,45,56,67,78,89]
# sum = 0
# count = 0
# for i in arr:
#     if i%2==0:
#         sum+=i
#         count+=1
# print(sum/count)



#key present or not
# arr = [12,23,34,45,56,67,78,89]
# key = 1200
# def find(arr,key):
#     for i in range(len(arr)):
#         if key==arr[i]:
#             return i
#     return -1
# f = find(arr, key)
# print(f)

#
# arr = [12,23,34,45,56,67,78,89]
# key = 12
# index = -1
# for i  in range(len(arr )):
#     if key==arr[i]:
#         index=i
#         break
# print(index)

arr = [2,1,5,1,3,2]
k = 7

win_sum = 0
max_len = 0
left = 0

for i in range(len(arr)):
    win_sum-=arr[i]
