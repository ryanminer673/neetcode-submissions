class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        freq_map = dict()
        for char in s:
            if char in freq_map:
                freq_map[char] += 1
            else:
                freq_map[char] = 1

        for char in t:

            if char not in freq_map:
                return False
            
            if freq_map[char] == 1:
                freq_map.pop(char)
            else:
                freq_map[char] -= 1
        
        return not freq_map

