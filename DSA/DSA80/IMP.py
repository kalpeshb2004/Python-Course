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

# 3. Two Pointer

# Reverse array: [1,2,3,4,5] → [5,4,3,2,1]
def reverse_no(arr):
    left = 0
    right = len(arr) - 1

    while left < right:
        arr[left] , arr[right] = arr[right] , arr[left]
        left += 1
        right -= 1
    return arr
print(reverse_no([1,2,3,4,5]))

# Pair with given sum (sorted): [1,2,3,4,6], target=6 → (2,4)
arr = [1,2,3,4,6]
target = 6
left = 0
right = len(arr) - 1

while left < right:
    total = arr[left] + arr[right]
    if total == target:
        print(arr[left],arr[right])
        break
    elif total < target:
        left += 1
    elif total > target:
        right -= 1

# Move zeros to end: [0,1,0,3,12] → [1,3,12,0,0]
# isme order preserve nahi hoti 
def move_zero(arr):
    left = 0 
    right = len(arr) - 1

    while left < right:
        while left < right and arr[left] != 0:
            left += 1
        while left < right and arr[right] == 0:
            right -= 1

        arr[left] , arr[right] = arr[right] , arr[left]
        left += 1
        right -= 1
    return arr
print(move_zero([0,1,0,3,12]))

# 2nd approach with same direction O(n) he already
def move_zero(arr):
    slow = 0

    for fast in range(len(arr)):
        if arr[fast] != 0:
            arr[slow] = arr[fast]
            slow += 1

    while slow < len(arr):
        arr[slow] = 0
        slow += 1
    return arr
print(move_zero([0,1,0,3,12]))

# space complexity O(1) ke according
def move_zero(arr):
    slow = 0

    for fast in range(len(arr)):
        if arr[fast] != 0:
            if slow != fast:                              # same jagah swap ki zarurat nahi
                arr[slow], arr[fast] = arr[fast], arr[slow]
            slow += 1

    return arr

print(move_zero([0, 1, 0, 3, 12]))   # [1, 3, 12, 0, 0]

# Remove duplicates (sorted): [1,1,2,2,3] → [1,2,3]
def duplicate(arr):
    slow = 0
    for fast in range(len(arr)):
        if arr[fast] != arr[fast - 1]:
            arr[slow] = arr[fast]
            slow += 1
    return arr[:slow]
print(duplicate([1,1,2,2,3]))

# Merge two sorted arrays: [1,3,5], [2,4,6] → [1,2,3,4,5,6]
def merge_arr(arr1,arr2):
    i = 0
    j = 0
    result= []
    while i < len(arr1) and j < len(arr2):
        if arr1[i] <= arr2[j]:
            result.append(arr1[i])
            result.append(arr2[j])
            i += 1
            j += 1
    return result
print(merge_arr([1,3,5], [2,4,6]))

# Squares of sorted array: [-4,-1,0,3,10] → [0,1,9,16,100]
def sq_sort_arr(arr):
    result = []
    left = 0
    right = len(arr) - 1

    while left <= right:
        sq_left = arr[left] ** 2
        sq_right = arr[right] ** 2

        if sq_left > sq_right:
            result.append(sq_left)
            left += 1
        else:
            result.append(sq_right)
            right -= 1

    return result[::-1]
print(sq_sort_arr([-4,-1,0,3,10]))

# Is subsequence: "abc", "ahbgdc" → True
def is_subsequence(str1,str2):
    i = 0
    j = 0
    while i < len(str1) and j < len(str2):
        if str1[i] == str2[j]:
            i += 1
        j += 1
    return i == len(str1)
print(is_subsequence("abc","ahbgdc"))

# Sort colors (0,1,2): [2,0,1,2,0,1]→ [0,0,1,1,2,2]
# national dutch flag algorithm
def sort_color(arr):
    low = 0
    mid = 0
    high = len(arr) - 1

    while mid <= high:

        if arr[mid] == 0:
            arr[low] , arr[mid] = arr[mid] , arr[low]
            low += 1
            mid += 1

        elif arr[mid] == 1:
            mid += 1

        else:
            arr[mid] , arr[high] = arr[high] , arr[mid]
            high -= 1

    return arr
print(sort_color([2,0,1,2,0,1]))

# Container with most water: [1,8,6,2,5,4,8,3,7] → 49
# kya karana he container me pani bharana he jada se jada o depend karega jada width aur jada hight par 
# isliye hame hight aur width aur area (hight * width) chaiye 
def container_most_water(arr):
    left = 0
    right = len(arr) - 1
    max_area = 0

    while left < right:
        width = right - left
        height = min(arr[left] , arr[right])
        area = width * height
        max_area = max(area,max_area)

        if arr[left] < arr[right]:
            left += 1
        else:
            right -= 1

    return max_area
print(container_most_water([1,8,6,2,5,4,8,3,7]))

# 4. Hashing
# Two Sum (indices): [2,7,11,15], target=9 → [0,1]

def twi_sum_hash(arr,target):
    seen = {}
    for i in range(len(arr)):
        total = target - arr[i]
        if total in seen:
            return [seen[total],i]
        seen[arr[i]] = i
    return -1
print(twi_sum_hash([2,7,11,15],9))

# Contains duplicate: [1,2,3,1] → True
def contains_duplicate(arr):
    result = set()
    for i in range(len(arr)):
        if arr[i] not in result:
            result.add(arr[i])
        else:
            return True
    return False
print(contains_duplicate([1,2,3,1]))

# First non-repeating character: "swiss" → "w"
def non_repeat_char(str1):
    freq = {}
    for ch in str1:
        freq[ch] = freq.get(ch,0) + 1
    for ch in str1:
        if freq[ch] == 1:
            return ch
    return str1
print(non_repeat_char("swiss"))

# Frequency of each element: [1,2,2,3,3,3] → {1:1, 2:2, 3:3}
def frequency(arr):
    freq = {}
    for i in arr:
        freq[i] = freq.get(i,0) + 1
    return freq
print(frequency([1,2,2,3,3,3]))

# Find all duplicates: [1,2,3,2,4,1] → [1,2]
def find_duplicates(arr):
    freq = {}
    for i in arr:
        freq[i] = freq.get(i , 0) + 1
    result = []
    for i in freq:
        if freq[i] > 1:
            result.append(i)
    return result
print(find_duplicates([1,2,3,2,4,1]))

# Missing number (1 to N): [1,2,4,5], N=5 → 3
# n * (n + 1) / 2
def missing(arr,n):
    actual_num = sum(arr)
    expected_num = n * (n + 1) // 2
    predicted_num = expected_num - actual_num
    return predicted_num
print(missing([1,2,4,5],5))

# Majority element (> n/2 times): [2,2,1,1,1,2,2] → 2
# n / 2 se jyada wale n = 7 then 7/2 = 3.5 se jada = 2

def majority_element(arr):
    freq = {}
    n = len(arr)
    for i in arr:
        freq[i] = freq.get(i,0) + 1
    for i in arr:
        if freq[i] > n // 2:
            return i
    return -1
print(majority_element([2,2,1,1,1,2,2]))

# Group anagrams: ["eat","tea","tan","ate","nat","bat"] → [["eat","tea","ate"],["tan","nat"],["bat"]]
def group_anagram(words):
    group = {}

    for word in words:
        key = "".join(sorted(word))

        if key not in group:
            group[key] = []
        group[key].append(word)

    return list(group.values())

print(group_anagram(["eat","tea","tan","ate","nat","bat"]))

# Longest consecutive sequence: [100,4,200,1,3,2] → 4
def longest_seq(arr):
    nums = set(arr) #fast execution + not duplicate
    maxlen = 1

    for i in nums:
        if i-1 not in nums:
            curr = i
            length = 1

        while curr + 1 in nums:
            curr += 1
            length += 1

        maxlen = max(length,maxlen)

    return maxlen
print(longest_seq([100,4,200,1,3,2]))

# Sorting 
# Bubble sort: [5,1,4,2,8] → [1,2,4,5,8]  O(n*2) , O(1)
def bubble_sort(arr):
    n = len(arr)

    for i in range(n):
        for j in range(n-i-1):
            if arr[j] > arr[j+1]:
                arr[j] , arr[j+1] = arr[j+1] , arr[j]
    return arr
print(bubble_sort([2,3,1,4,6,5]))

# Selection sort: [64,25,12,22,11] → [11,12,22,25,64] O(n),O(n)
def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_index = i
        for j in range(i+1,n):
            if arr[j] < arr[min_index]:
                min_index = j 
        arr[i] , arr[min_index] = arr[min_index] , arr[i]
    return arr
print(selection_sort([64,25,12,22,11])) 

# Insertion sort: [12,11,13,5,6] → [5,6,11,12,13] O(n),O(n)
def insertion_sort(arr):
    n = len(arr)
    for i in range(1,n):
        key = arr[i]
        j = i-1

        while j >= 0 and key < arr[j]:
            arr[j+1] = arr[j]
            j -= 1
        arr[j+1] = key 
    return arr
print(insertion_sort([12,11,13,5,6]))

# Merge sort: [38,27,43,3,9,82,10] → [3,9,10,27,38,43,82]
# time: O(n log n) space : O(n)
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    m = len(arr) // 2
    l = merge_sort(arr[:m])
    r = merge_sort(arr[m:])
    result = []
    i= 0
    j= 0

    while i < len(l) and j < len(r):
        if l[i] <= r[j]:
            result.append(l[i])
            i+= 1
        else:
            result.append(r[j])
            j+= 1
    return result + l[i:] + r[j:]
print(merge_sort([38,27,43,3,9,82,10]))

# Merge two unsorted arrays and sort: [5,1,9], [4,8,2] → [1,2,4,5,8,9] time O(N log N) aur space O(N)

def merge_unsorted_arr(arr1,arr2):
    arr = []
    for x in arr1:
        arr.append(x)
    for x in arr2:
        arr.append(x)
    return merge_sort(arr)


def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    
    m = len(arr) // 2
    l = merge_sort(arr[:m])
    r = merge_sort(arr[m:])
    result = []
    i = 0
    j = 0

    while i < len(l) and j < len(r):
        if l[i] <= r[j]:
            result.append(l[i])
            i+=1
        else:
            result.append(r[j])
            j+=1
    return result + l[i:] + r[j:]

print(merge_unsorted_arr([5,1,9], [4,8,2]))

# Check if array is sorted: [1,2,2,3] → True
def is_sorted(arr):

    for fast in range(len(arr) - 1):
        if arr[fast] > arr[fast+1]:
            return False
    return True
print(is_sorted([1,9,2,3]))
print(is_sorted([1,2,2,3]))

# Sort 0s and 1s: [0,1,0,1,1,0] → [0,0,0,1,1,1]
def sort_zeros_ones(arr):
    left = 0
    right = len(arr) - 1

    while left < right:
        if arr[left] == 0:
            left += 1
        elif arr[right] == 1:
            right -= 1
        else:
            arr[left] ,arr[right] = arr[right] , arr[left]
            left += 1
            right -= 1
    return arr
print(sort_zeros_ones([0,1,0,1,1,0])) 

    
# Sort in descending order: [3,1,4,1,5] → [5,4,3,1,1]
# i am doing it by using merge sort
def descending_merge_sort(arr):
    if len(arr) <= 1:
        return arr
    
    m = len(arr) // 2
    l = descending_merge_sort(arr[:m])
    r = descending_merge_sort(arr[m:])
    result = []
    i = 0 
    j = 0
    while i < len(l) and j < len(r):
        if l[i] >= r[j]:
            result.append(l[i])
            i+= 1
        else:
            result.append(r[j])
            j+=1
    return result + l[i:] + r[j:]
print(descending_merge_sort([3,1,4,1,5]))


# 6. Sliding Window
# Max sum of subarray of size K: [2,1,5,1,3,2], k=3 → 9
def max_sumarray(arr,k):
    n = len(arr)
    if n < k:
        return 0

    window_sum = sum(arr[:k])
    max_sum = window_sum

    for i in range(k,n):
        window_sum += arr[i]
        window_sum -= arr[i-k]
        max_sum = max(window_sum,max_sum)
    return max_sum
print(max_sumarray([2,1,5,1,3,2],3))

# Min sum of subarray of size K: [4,2,1,7,8,1,2,8,1,0], k=3 → 7
def min_sumarray(arr,k):
    n = len(arr)
    if n < k:
        return 0

    window_sum = sum(arr[:k])
    min_sum = window_sum

    for i in range(k,n):
        window_sum += arr[i]
        window_sum -= arr[i-k]
        min_sum = min(window_sum,min_sum)
    return min_sum
print(min_sumarray([4,2,1,7,8,1,2,8,1,0],3))

# Maximum average subarray: [1,12,-5,-6,50,3], k=4 → 12.75
def max_avgarray(arr,k):
    n = len(arr)
    if n < k:
        return 0

    window_sum = sum(arr[:k]) 
    avg_sum = window_sum / k

    for i in range(k,n):
        window_sum += arr[i]
        window_sum -= arr[i-k]
        avg_sum = max(avg_sum,window_sum / k)
    return avg_sum
print(max_avgarray([1,12,-5,-6,50,3],4))


# Variable sliding window start ***********
# Max vowels in substring of size K: "abciiidef", k=3 → 3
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

# Contains duplicate within K distance: [1,2,3,1], k=3 → True
def dist(arr,k):
    seen = {}

    for i in range(len(arr)):
        if arr[i] in seen and i - seen[arr[i]] <= k:
            return True
        seen[arr[i]] = i
    return False

print(dist([1,2,3,1],3))

# Longest substring without repeating characters: "abcabcbb" → 3
# very important Q **********
# variable sliding window problem 
def longest_substring(str1):
    seen = set()
    left = 0
    best = 0

    for right in range(len(str1)):
        if str1[right] in seen:
            seen.remove(str1[left])
            left += 1

        seen.add(str1[right])
        best = max(best,right - left + 1)

    return best 

print(longest_substring("abcabcbb"))

# Minimum size subarray sum: target=7, [2,3,1,2,4,3] → 2
# subarray ka sum target ke >= wala size return katana he o bhi minimum size hi return karana he 
# sliding window 

def min_sum_subarray_size(arr,target):
    left = 0
    sum = 0
    best = float("inf")

    for right in range(len(arr)):
        sum += arr[right]

        while sum >= target:
            best = min(best , right - left + 1)
            sum -= arr[left]
            left += 1
            
    return 0 if best == float("inf") else best

print(min_sum_subarray_size([2,3,1,2,4,3],7))

# Longest subarray with sum ≤ S (positives): [2,1,3,1,1], S=5 → 3
# subarray ka sum target ke <= s wala size return katana he o bhi maximum size hi return karana he 
def max_subarray_size_sum(arr,target):
    left = 0
    best = 0
    sum = 0

    for right in range(len(arr)):
        sum += arr[right]

        while sum > target:
            sum -= arr[left]
            left += 1
        best = max(best,right-left+1)
    return best
print(max_subarray_size_sum([2,1,3,1,1],5))

# fixed sized sliding window 
# longest consecutive sequence III o(n) o(1)
# maz k zero ko swap karke max 1 ki len retuen karana he 
def longest_ones(arr, k):
    left = 0
    zeros = 0          # window me abhi kitne zeros hain
    best = 0

    for right in range(len(arr)):
        if arr[right] == 0:
            zeros += 1                      # naya zero window me aaya

        while zeros > k:                    # zeros zyada ho gaye, window galat hai
            if arr[left] == 0:
                zeros -= 1                  # jo zero bahar ja raha hai
            left += 1                       # window chhoti karo

        best = max(best, right - left + 1)  # window sahi hai, length note karo

    return best

print(longest_ones([1,1,1,0,0,0,1,1,1,1,0], 2))   # 6
print(longest_ones([1,0,1,1,0], 1))               # 4
print(longest_ones([0,0,0], 0))                   # 0

# 7 . Binary Search 
# Binary search algorithm 
# approach : arr ko 2 part me divide karo mid se 
            #  agar mid == he to return element  
            # agar mid  se < less he left += 1
            # agar mid  se > greater he right -= 1 
# Q : search / first / last / inseart / maximum / minimum type

def binary_search(arr,target):
    left = 0
    right = len(arr) - 1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return mid
print(binary_search([2,4,5,7,7,9],7))

# Search insert position: [1,3,5,6], target=2 → 1 
def search_insert_pos(arr,target):
    left = 0
    right = len(arr) - 1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return left

print(search_insert_pos([1,3,5,7],2))

# Square root (integer): 8 → 2
def square_root(no):
    left = 0
    right = no
    ans = 0

    while left <= right:
        mid = (left + right) // 2
        if mid * mid <= no:
            ans = mid 
            left = mid + 1
        else:
            right = mid - 1
    return ans

print(square_root(8))

# Perfect square check: 16 → True
def perfect_square(no):
    left = 1
    right = no
    ans = 0

    while left <= right:
        mid = (left + right) // 2

        if mid * mid <= no:
            ans = mid
            left = mid + 1
        else:
            right = mid - 1

    return ans * ans == no

print(perfect_square(8))
print(perfect_square(16))

# Count occurrences in sorted array: [1,2,2,2,3], target=2 → 3
# no need binary search
def count_occurance(arr,target):

    count = 0
    for i in arr:
        if i == target:
            count += 1
    return count

print(count_occurance([1,2,2,2,3],2))

# First and last position: [5,7,7,8,8,10], target=8 → [3,4]
# Haan, optimal hai. Time O(log n), space O(1).
# Time O(log n): do binary search hain, aur har ek O(log n) hai
# Space O(1): sirf left, right, mid, first, last, koi extra array nahi.
def first_last_pos(arr,target):
    left = 0
    right = len(arr) - 1
    first = 0
    last = 0

    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            first = mid #binary search last element search karata he isliye 
            right = mid - 1 # left me search karne bola agar aur element hua to o store hoga 
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    left = 0
    right = len(arr) - 1 
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            last = mid
            left = mid + 1
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return [first,last]
# 2 search ke liye 2 loop use kiye he
print(first_last_pos([5,7,7,8,8,10],8))

# Floor of x in sorted array: [1,2,8,10], x=5 → 2
# Sorted array me sabse bada element dhundo jo x ke barabar ya usse chhota ho.

def floorX(arr,x):
    left = 0
    right = len(arr) - 1
    ans = 0

    while left <= right:
        mid = (left + right) - 1
        if arr[mid] <= x:
            ans = arr[mid]
            left = mid + 1
        else:
            right = mid - 1
    return ans
print(floorX([1,2,8,10],5))

# Peak element index: [1,2,3,1] → 2
# Array me wo index dhundo jahan ka element apne dono padosiyon (left aur right) se bada ho. Index batao, value nahi.
def peak_element(arr):
    left = 0
    right = len(arr) - 1
    ans = 0

    while left <= right:
        mid = (left + right) // 2
        if arr[mid] < arr[mid + 1]:
            left = mid + 1
        else:
            right = mid - 1

    return left

print(peak_element([1,2,3,1]))


# Minimum in rotated sorted array: [3,4,5,1,2] → 1
# original arr after rotation [1,2,3,4,5]
# mid ko hamesha right se compare karo 
# agar mid bada he right se mtlb mid bade wale hisse me he aur minimum right me he to left = mid + 1 karo
# agar nahi he to mtlb minimum left me he aur right me mid daaldo 

def rotate_arr_min(arr):
    left = 0
    right = len(arr) - 1

    while left < right:
        mid = (left + right) // 2
        if arr[mid] > arr[right]:
            left = mid + 1
        else:
            right = mid
    return arr[left]

print(rotate_arr_min([3,4,5,1,2])) 

# Search in rotated sorted array: [4,5,6,7,0,1,2], target=0 → 4
# TC = O(log n)
# SC = O(1)
def search_sorted_arr(arr, target):
    left = 0
    right = len(arr) - 1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            return mid

        if arr[left] <= arr[mid]:                       # left hissa sorted hai
            if arr[left] <= target <= arr[mid]:
                right = mid - 1                         # target left me hai
            else:
                left = mid + 1
        else:                                           # right hissa sorted hai
            if arr[mid] <= target <= arr[right]:
                left = mid + 1                          # target right me hai
            else:
                right = mid - 1

    return -1                                           # loop ke bahar

print(search_sorted_arr([4, 5, 6, 7, 0, 1, 2], 0))   # 4
print(search_sorted_arr([4, 5, 6, 7, 0, 1, 2], 3))   # -1

            











        
