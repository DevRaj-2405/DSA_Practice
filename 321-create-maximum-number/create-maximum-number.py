
class Solution:
    def maxNumber(self, nums1, nums2, k):

        def getMax(nums, k):
            stack = []
            drop = len(nums) - k

            for num in nums:
                while stack and drop > 0 and stack[-1] < num:
                    stack.pop()
                    drop -= 1

                stack.append(num)

            return stack[:k]

        def merge(a, b):
            result = []

            while a or b:
                if a > b:
                    result.append(a.pop(0))
                else:
                    result.append(b.pop(0))

            return result

        best = []

        start = max(0, k - len(nums2))
        end = min(k, len(nums1))

        for i in range(start, end + 1):
            a = getMax(nums1, i)
            b = getMax(nums2, k - i)

            candidate = merge(a[:], b[:])

            if candidate > best:
                best = candidate

        return best

        