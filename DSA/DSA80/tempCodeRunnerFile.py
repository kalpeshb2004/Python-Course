def solution(arr,k):
    if len(arr) < k:
        return 0
    count = 0
    best = 0
    window_sum = 0
    for i in range(len(arr)):
        window_sum += arr[i]
        best = max(window_sum , best)
        count += 1
        if best == k:
            return count
        elif best > k:
            window_sum -= arr[0]
            count -= 1

    return -1
print(solution([1,2,3,2,1],5))
