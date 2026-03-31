# row = 5
#
# k = row
# for i in range(1,row+1):
#     for j in range(1,row+1):
#        if
#     k-=1
#     print()


def fun(num):
    sq = num**2
    sum = 0
    while sq!=0:
        last = sq%10
        sum+=last
        sq=sq//10
    return sum==num

for i in range(0, 100 ):
    if fun(i):
        print(i)


