# row =5
# for i in range(1,row+1):
#     for j in range(row,0,-1):
#         print(j,end=' ')
#     print()
from pkgutil import resolve_name

# for i in range(1,row+1):
#     for j in range(1,i+1):
#         print("*",end='')
#     print()

# for i in range(1,row+1):
#     for j in range(1,i+1):
#         print(j,end=" ")
#     print()

# for i in range(1,row+1):
#     for j in range(row,row-i,-1):
#         print(j,end=' ')
#     print()


# row = 5
# for i in range(row,0,-1):
#     for j in range(i,row+1):
#         print(j,end=' ')
#     print()

# row = 5
# for i in range(1,row+1):
#     for j in range(1,row-i+1):
#         print('  ',end=' ')
#     for j in range(1,i+1):
#         print('#',end=' ')
#     print()

row = 5
# for i in range(1,row+1):
#     for j in range(1,i+1):
#         print(chr(j+96),end=' ')
#     print()

# for i in range(1,row+1):
#     for j in range(i,0,-1):
#         print(chr(j+64),end=' ')
#     print()

# for i in range(1,row+1):
#     for j in range(row,row-i,-1):
#         print(chr(j+64),end=' ')
#     print()

#
# for i in  range(1,row+1):
#     for j in range(row-i+1,row+1):
#         print(chr(j+64),end=' ')
#     print()
#
# for i in range(1,row+1):
#     for j in range(row-i+1,0,-1):
#         print(' ',end=' ')
#     print()

for i in range(1,row+1):
    for j in range(row-i):
        print(' ',end=' ')
    for j in range(1,i+1):
        print(j,end=' ')
    print()