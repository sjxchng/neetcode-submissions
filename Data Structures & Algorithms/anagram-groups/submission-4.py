class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # helper function
        def frequency_counter(word):
            res = [0] * 26
            for c in word:
                index = ord(c) - ord("a")
                res[index] += 1
            return tuple(res)
        
        h = {}
        for word in strs:
            key = frequency_counter(word)
            if key not in h:
                h[key] = [word]
            else:
                h[key].append(word)
        
        # convert it to a list
        return list(h.values())
