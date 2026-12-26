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
