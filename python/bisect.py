import bisect

"""
# find idx of the first element >= x
bisect.bisect_left(a, x, lo=0, hi=len(a), *, key=None)

# find idx of the first element > x
bisect.bisect_right(a, x, lo=0, hi=len(a), *, key=None)
"""

# Example usage

arr = [1, 2, 3, 3, 4, 5]

assert(bisect.bisect_left(arr, 3) == 2)
assert(bisect.bisect_right(arr, 3) == 4)

assert(bisect.bisect_left(arr, 5) == 5)
assert(bisect.bisect_right(arr, 5) == 6)

# find idx of the last element < x
assert(bisect.bisect_left(arr, 3) - 1 == 1)
# find idx of the last element <= x
assert(bisect.bisect_right(arr, 3) - 1 == 3)

# rotated sorted array
arr = [4, 5, 6, 7, 0, 1, 2]
#     [0, 0, 0, 0, 1, 1, 1]
# find the first "right element"
assert(bisect.bisect_left(arr, True, key=lambda x: x <= arr[-1]) == 4)
assert(bisect.bisect_right(arr, False, key=lambda x: x <= arr[-1]) == 4)
