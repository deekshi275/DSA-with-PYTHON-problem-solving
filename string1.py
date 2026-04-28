text = input("Enter a sentence: ")

vowel_count = 0
cononentes_count = 0
space_count = 0
sp = 0

vowels = "aeiouAEIOU"
specal = "!@#$%^&*()_+"

for ch in text:
    if ch in vowels:
        vowel_count += 1
    if ch == " ":
        space_count += 1
    if ch in specal:
        sp+=1
    else:
        cononentes_count+=1



print("Number of vowels:", vowel_count)
print("Number of words:", cononentes_count)
print("Number of whitespaces:", space_count)
print("specal chrecters",sp)
