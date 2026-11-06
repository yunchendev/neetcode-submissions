class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        # always do binary search on the smaller arr
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1

        m, n = len(nums1), len(nums2)
        total_len = m + n
        # add 1 to total_len to ensure middle element is on left if odd
        half_len = (total_len + 1) // 2

        l, r = 0, m

        while l <= r:
            # cut in nums1
            i = (l + r) // 2
            # cut in nums2
            j = half_len - i

            left1 = nums1[i - 1] if i > 0 else float('-inf')
            right1 = nums1[i] if i < m else float('inf')
            left2 = nums2[j - 1] if j > 0 else float('-inf')
            right2 = nums2[j] if j < n else float('inf')

            # check if we have a valid partition
            if left1 <= right2 and left2 <= right1:
                if total_len % 2: # if odd
                    return max(left1, left2)
                else:
                    return (max(left1, left2) + min(right1, right2)) / 2
            elif left1 > right2:
                r = i - 1
            else:
                l = i + 1
   


        