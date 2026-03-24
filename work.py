row = 5
for i in range(1,row):
    for j in range(1,row-i+1):
        print(' ',end=' ')
    for j in range(1,i+1):
        print('*',end=' ')
    for j in range(i-1):
        print('*',end=' ')
    print()