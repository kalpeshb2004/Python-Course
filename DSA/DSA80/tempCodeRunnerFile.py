def max_vowels(str1,k):
    vowels = "aeiou"
    if len(str1) < k:
        return 0

    count = 0
    for ch in str1[:k]:
        if ch in vowels:
         count += 1
    best = count

    for i in range(k,len(str1)):
        if str1[i] in vowels:
            count+= 1
        if str1[i-k] in vowels:
            count-= 1
        best = max(best,count)
    return best
print(max_vowels("abciiidef",3))
print(max_vowels("bcdfg", 3))  