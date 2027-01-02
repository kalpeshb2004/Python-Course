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

            