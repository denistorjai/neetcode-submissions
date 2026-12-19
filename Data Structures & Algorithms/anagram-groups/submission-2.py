class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        anagrams = {}

        for i in strs:

            if str(sorted(i)) not in anagrams:
                anagrams[str(sorted(i))] = {
                    "array": [i]
                }
                continue

            anagrams[str(sorted(i))]["array"].append(i)

        toappend = []
        for i in anagrams:
            toappend.append(anagrams[i]["array"])

        return toappend