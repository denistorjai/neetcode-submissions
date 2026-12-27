class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
        Pointer1 = 0
        Pointer2 = len(numbers) - 1

        while Pointer1 < Pointer2:
            if numbers[Pointer1] + numbers[Pointer2] > target:
                Pointer2 -= 1
                continue
            if numbers[Pointer1] + numbers[Pointer2] < target:
                Pointer1 += 1
                continue
            if numbers[Pointer1] + numbers[Pointer2] == target:
                return [Pointer1 + 1,Pointer2 + 1]