#wtp to rotet the array in anti clock wise direction for one time

def anti(arr):
    temp = arr[0]
    for i in range(1,len(arr)):
        arr[i-1]=arr[i]
    arr[len(arr)-1]=temp
    print(arr)



def clock(arr):
    temp = arr[len(arr)-1]
    for i in range(len(arr)-2,-1,-1):
        arr[i+1]=arr[i]
    arr[0]=temp


if __name__=='__main__':
    arr = [1,2,3,4,5,6,7,8,9]
    for i in range(10%len(arr)):
        clock(arr)
    print(arr)
