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





