MAX = 10 ** 5

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        m1 = 0
        m2 = 0

        for num in nums:
            num = abs(num)
            if num >= m1:
                m1, m2 = num, m1
            elif num > m2:
                m2 = num

        return m1 * m2 * MAX