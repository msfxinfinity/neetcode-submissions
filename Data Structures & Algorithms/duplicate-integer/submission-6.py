class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        z = set()
        for i in range(len(nums)):
            if nums[i] in z:
                return True
            z.add(nums[i])

        return False