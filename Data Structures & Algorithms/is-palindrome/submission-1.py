class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        # Strip Raw Characters
        RawI = ''.join(char for char in s if char.isalnum()).lower()

        # Set Pointers
        Pointer1 = 0
        Pointer2 = len(RawI) - 1

        # Result
        Pala = True

        while Pointer1 < Pointer2:
            print(RawI)
            if RawI[Pointer1] != RawI[Pointer2]:
                Pala = False
            Pointer1 += 1
            Pointer2 -= 1
        
        return Pala

