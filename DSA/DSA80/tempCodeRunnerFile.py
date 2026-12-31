def count_occurance(arr,target):

    count = 0
    for i in arr:
        if i == target:
            count += 1
    return count
print(count_occurance([1,2,2,2,3],2))