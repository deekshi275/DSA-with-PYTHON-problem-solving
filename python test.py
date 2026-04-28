arr = [5,3,4,3,5,6]
def ret(arr):
    h = {}
    for i in arr:
        if i in h:
            h[i]+=1
        else:h[i] = 1
    for j in arr:
        if j in h:
            return j
print(ret(arr))
