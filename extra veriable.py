row = 5
# for i in range(1,row+1):
#     k = i
#     for j in range(k):
#         print('*',end=" ")
#     print()

# for i in range(1,row+1):
#     k = 1
#     for j in range(k,i+1):
#         print(j,end=' ')
#     print()

# for i in range(1,row+1):
#     k = row-i+1
#     for j in range(k,row+1):
#         print(k,end=' ')
#         k+=1
#     print()

# k = 1
# for i in range(1,row+1):
#     for j in range(1,i+1):
#         print(chr(k+96),end=' ')
#         k+=1
#     print()
#
# k = 1
# for i in range(1,row+1):
#     for j in range(1,i+1):
#         print(k,end=' ')
#         k+=1
#     print()


# k =1
# for i in range(1,row+1):
#     for j in range(1,i+1):
#         if k%2==0:
#             print(0,end=' ')
#         else:
#             print(1,end=' ')
#         k+=1
#     print()

# k =1
# for i in range(1,row+1):
#     for j in range(1,i+1):
#         print(k%2,end=' ')
#         k+=1
#     print()

k=0
# for i in range(1,row+1):
#     for j in range(1,i+1):
#         print(k, end=' ')
#         if k<4:
#             k+=1
#         else:
#             k=0
#     print()

# for i in range(1,row+1):
#     for j in range(1,i+1):
#         print(k%5,end=' ')
#         k+=1
#     print()


for i in range(1,row+1):
    for j in range(1,i+1):
        print(k,end=' ')
        k+=1
        if k==5:
            k=0
    print()