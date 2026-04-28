# write a program to revers the given string
#
s = "hello"
res = ""

for i in s:
    res = i + res
print(res)

s = "hello"
res = ""
for i in  range(len(s)-1,-1,-1):
    res += s[i]
print(res)


#wtp to check wether the given string is polyndrome or not

# s = "madam"
#
# def poly(s):
#     res = ""
#     for i in s:
#         res = i + res
#     return res
#
# if s == poly(s):
#     print('poly')
# else:
#     print('not poly')



# inbuilt functions of string

# s = "Hello"
#
# print(s.upper())
# print(s.lower())
# print(s.swapcase())
# print(s.count("l"))
# print(s.join("ll"))


# cheke the given string is alpha or numaric

s = "hello"
s1 = "12345"
s2= "hello12345"
s3= ""
s4= "@#$%^&"

# print(s.isalpha())
# print(s1.isalpha())
# print(s2.isalpha())
# print(s3.isalpha())
# print(s4.isalpha())


# print(s.isalnum())
# print(s1.isalnum())
# print(s2.isalnum())
# print(s3.isalnum())
# print(s4.isalnum())

# print(s.isnumeric())
# print(s1.isnumeric())
# print(s2.isnumeric())
# print(s3.isnumeric())
# print(s4.isnumeric())