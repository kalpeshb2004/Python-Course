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