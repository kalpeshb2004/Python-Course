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