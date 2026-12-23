class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        # Create bucket for frequencies
        Buckets = [[] for i in range(len(nums))]

        Freq = {}

        # Set Count for each element occurence
        for i in nums:
            Freq[i] = Freq.get(i,0) + 1

        for i,v in Freq.items():
            Buckets[v - 1].append(i)

        ToReturn = []
        KToAdd = k
        for i in range(len(nums) - 1, -1, -1):
            if Buckets[i]:
                ToReturn.extend(Buckets[i])
                KToAdd = KToAdd - len(Buckets[i])
            if KToAdd == 0:
                break
        
        return ToReturn
