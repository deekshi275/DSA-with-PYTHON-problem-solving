#
#
# arr = [1,1,1,22,3,4,5,6,5,5,6,6,3,1]
#
# h ={}
#
# for i in arr:
#     if i in h:
#         h[i]+=1
#     else:h[i]=1
#
# print(h)


#wtp to print all the duplicate element from the given arr

# arr = [12,23,23,12,12,"deekshi","deekshi"]
#
# d = {}
# for ele in arr:
#     d[ele]= d.get(ele,0)+1
# print(d)
# for key in d:
#     if d[key]>1:
#         print(key,"-",d[key],"times")




#write a progrm to remove duplicats from given arr
arr=[12,23,12,23,46,16]


# dict = {}
# for i in arr:
#     dict[i]=dict.get(i,0)+1
# for i in dict:
#     print(i)

#
# res = []
# for i in arr:
#     if i not  in res:
#         res.append(i)
# # print(res)
arr = [1, 4, 4 ,4 ,4,4,5 ,3,3,3,3,3]
h = {}
maxi = arr[0]
ar = []
for i in arr:
    h[i]=h.get(i,0)+1
for i in h:
    if h[i]>maxi:
        maxi = h[i]
for i in h:
    if h[i]==maxi:
        ar.append(i)
print(sorted(ar)[0])




