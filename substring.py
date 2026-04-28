# s = "hello"

# for i in range(len(s)):
#     for j in range(i,len(s)):
#         res = ""
#         for k in range(i,j+1):
#             res +=s[k]
#         print(res)



#slicing

# for i in range(len(s)):
#     for j in range(i,len(s)):
#         print(s[i:j+1])



#wtp to print all the palindroming substring from the given string
# s = "malayalam"
#
# def revers(s):
#     res = ""
#     for i in s:
#         res = i+res
#     return res
#
#
#
# for i in range(len(s)):
#     for j in range(i,len(s)):
#         res = ""
#         for k in range(i,j+1):
#             res +=s[k]
#         if res==revers(res):
#             print(res)



#wtp to print the longest palindroming substring

s = "malayalam"

def revers(s):
    res = ""
    for i in s:
        res = i + res
    return  res

long_str = ""
for i in range(len(s)):
    for j in range(i,len(s)):
        res = ""
        for k in range(i,j+1):
            res+=s[k]
        if res == revers(res):
            if len(res)>len(long_str):
                long_str = res
print(long_str)


