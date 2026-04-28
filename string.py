def reverse_string(s):
    res = ""
    for ch in s:
        res = ch + res
    return res

def reverse_words(s):
    res = []
    for i in range(len(s)-1, -1, -1):
        res.append(s[i])
    return res

def capitalize_words(s):
    res = []
    for ele in s:
        first = ele[0]

        if 'a' <= first <= 'z':
            first = chr(ord(first) - 32)
        res.append(first + ele[1:])
    return res


def reverse_and_capitalize(s):
    res = []
    for ele in s:

        rev = ""
        for ch in ele:
            rev = ch + rev

        first = rev[0]
        if 'a' <= first <= 'z':
            first = chr(ord(first) - 32)
        res.append(first + rev[1:])
    return res




if __name__ == "__main__":
    S = "dhee coding lab"
    words = S.split(" ")

    print(reverse_string(S))
    print(" ".join(reverse_words(words)))
    print(" ".join(capitalize_words(words)))
    print( " ".join(reverse_and_capitalize(words)))