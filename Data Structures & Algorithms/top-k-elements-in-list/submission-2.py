class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        final = []
        freq = {}
        for i in range(len(nums)):
            if nums[i] in freq:
                freq[nums[i]] += 1
            else:
                freq[nums[i]] = 1

        buckets = [[] for i in range(len(nums)+1)]

        for i in freq:
            buckets[freq[i]].append(i) 

        count = 0
        m = len(nums)
        while (count < k):
            if buckets[m] == []:
                m -= 1
                continue
            else:
                for num in buckets[m]:
                    final.append(num)
                if len(final) == k:
                    return final
            count += 1
            m -= 1
        return final




        

        
        