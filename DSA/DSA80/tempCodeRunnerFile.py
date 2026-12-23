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
