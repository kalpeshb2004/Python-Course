# Medium and IMP DSA Q 

# Traversal / Basic Loop 

# 2nd largest element in array
num = [3,4,12,67,6,2]

largest = 0
second_largest= 0

for i in num:
    if i > largest:
        second_largest = largest
        largest = i

    elif i > second_largest and i != largest:
        second_largest = i

print(second_largest)

# merge 2 sorted array
num1 = [2,3,5,7]
num2 = [4,6,8,10]

i = 0
j = 0
result = []

while i < len(num1) and j < len(num2):
    if num1[i] <= num2[j]:
        result.append(num1[i])
        i += 1
    else:
        result.append(num2[j])
        j += 1

result.extend(num1[i:])
result.extend(num2[j:])

print(result)

# 3rd largest element in array 
num = [2,3,1,4,6]

first = 0
second = 0
third = 0

for i in num:
    if i > first:
        third = second
        second = first
        first = i

    elif i > second:
        third = second
        second = i

    elif i > third:
        third = i

print(third)

# min and maximum 
num = [3, 2, 4, 65, 7, 9, 6]

largest = num[0]
smallest = num[0]

for i in num:
    if i > largest:
        largest = i
    if i < smallest:
        smallest = i

print(smallest)   # 2
print(largest)    # 65

# armstrong no 
# 153
def armstrong(num):
    original = num
    power = len(str(num))
    total = 0

    while num > 0:
        digit = num % 10
        total += digit ** power
        num = num // 10

    return total == original
print(armstrong(153))

# Reverse digits: 12345 → 54321
def reverse(num):
    total = 0

    while num > 0:
        digit = num % 10
        total = total * 10 + digit
        num = num // 10

    return total
print(reverse(12345))

# Prime check: 17 → True
def prime(num):

    for i in range(2,int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True
print(prime(17))

# Fibonacci series (N terms): 6 → [0,1,1,2,3,5]
def fibonicci(num):

    a,b = 0,1
    for i in range(num):
        print(a,end=" ")
        a , b = b , a + b
    return num

print(fibonicci(6))

# Best time to buy and sell stock: [7,1,5,3,6,4] → 5
num = [7,1,5,3,6,4]
slow = 0
max_p = 0
for fast in range(len(num)):
    if num[fast] < num[slow]:
        slow = fast 
    elif num[fast] > num[slow]:
        if max_p == 0 or max_p < num[fast] - num[slow]:
            max_p = num[fast] - num[slow] 
print(max_p)

# Maximum subarray (Kadane): [-2,1,-3,(4,-1,2,1) inki sum aayegi,-5,4] → 6
# Kadane lagorithm dp ka concept he - agar operation -ve value aati he usko 0 kardo bas 

arr = [-2,1,-3,4,-1,2,1,-5,4]

cur_sum = 0
max_sum = 0

for i in range(len(arr)):
    cur_sum += arr[i]
    max_sum = max(cur_sum , max_sum)
    if (cur_sum < 0):
        cur_sum = 0

print(max_sum)

# 2. Strings

# Reverse string: "hello" → "olleh" 
def reverse(stre):
    stre = list(stre)
    left = 0
    right = len(stre) - 1
    while left < right:
        stre[left],stre[right] = stre[right] , stre[left]
        left += 1
        right -= 1
    return "".join(stre)
print(reverse("hello"))

# Palindrome check: "madam" → True 
def palindrome(stre):
    stre = list(stre)
    left = 0
    right = len(stre) - 1
    while left < right:
        if stre[left] != stre[right]:
            return False
        left += 1
        right -= 1

    return True
print(palindrome("madawm"))
print(palindrome("madam"))

# Valid palindrome (symbols/case ignore): "A man, a plan, a canal: Panama" → True
# agar true false return karana ho to list mt sue karana space complexity o(1) rahegi
# time complexity o(n) best he 

def valid_palindrome(sentence):
    left = 0
    right = len(sentence) - 1

    while left < right:
        while left < right and not sentence[left].isalnum():
            left += 1
        while left < right and not sentence[right].isalnum():
            right -= 1
        if sentence[left].lower() != sentence[right].lower():
            return False
        left += 1
        right -= 1
    return True
print(valid_palindrome("A man, a plan, a canal: Panama"))

# Anagram check: "listen", "silent" → True
# ye already optimized hai: Time O(n), Space O(k)
def anagram(str1,str2):
    freq = {}
    for ch in str1:
        freq[ch] = freq.get(ch,0) + 1
    for ch in str2:
        freq[ch] = freq.get(ch,0) - 1

    for i in freq.values():
        if i != 0:
            return False
    return True
print(anagram("listen","silent"))

# Count vowels and consonants: "hello world" → Vowels=3, Consonants=7
str1 = "hello world"
vowels = 0
consonent = 0

for i in str1:
    if i in "aeiou":
        vowels += 1
    elif i.isalpha():
        consonent += 1

print(vowels)
print(consonent)

# Reverse words of a sentence: "I love Java" → "Java love I"
def rev_word(sent):
    word = sent.split(" ")
    left = 0 
    right = len(word) - 1
    while left < right:
        word[left], word[right] = word[right] , word[left]
        left += 1
        right -= 1
    return " ".join(word)
print(rev_word("I love Java"))

# Longest common prefix: ["flower","flow","flight"] → "fl"
def prefix(str1,str2,str3):
    i = 0
    while i < len(str1) and i < len(str2) and i < len(str3):
        if str1[i] == str2[i] == str3[i]:
            i += 1
        else:
            break

    return str1[:i]
print(prefix("flower","flow","flight"))

# Remove duplicate characters: "programming" → "progamin"
def duplicate(str1):
    seen = set()
    result = []
    for ch in str1:
        if ch not in seen:
            seen.add(ch)
            result.append(ch)
    return "".join(result)

print(duplicate("programming"))  # progamin









