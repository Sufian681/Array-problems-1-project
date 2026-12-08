def reverse(arr, l, r):
    while l < r:
        arr[l], arr[r] = arr[r], arr[l]
        l, r = l + 1, r - 1
    return arr


def reverse_groups(arr, k):
    a = arr[:]
    for i in range(0, len(a), k):
        reverse(a, i, min(i + k - 1, len(a) - 1))
    return a


def leaders(arr):
    res, max_r = [], float('-inf')
    for x in reversed(arr):
        if x > max_r:
            res.append(x)
            max_r = x
    return res[::-1]


scores = [16, 17, 4, 3, 5, 2]

print("Two Pointers:", reverse(scores[:], 0, len(scores) - 1))
print("Groups of 3:", reverse_groups(scores, 3))
print("Leaders:", leaders(scores))