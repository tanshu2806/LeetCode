class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        p_index = 0
        n_index = 1

        result = [0] * len(nums)
        for num in nums:
            if num> 0:
                result[p_index] = num
                p_index += 2

            if num< 0:
                result[n_index] = num
                n_index += 2

        return result