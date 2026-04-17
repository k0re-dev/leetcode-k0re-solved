from typing import List

from numpy.ma.extras import median


def findMedianSortedArrays( nums1: List[int], nums2: List[int]) -> float:

    v = median( sorted( nums1 + nums2 ))

    return v

print(findMedianSortedArrays(nums1 = [1,3], nums2 = [2]))