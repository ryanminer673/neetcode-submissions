class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        # for each str convert to a sorted string O(klogk)
        #
        # make a dict
        # for each key, check the dict 
        # if that key exists add it to value list
        # if not add new key and list of that value O(N)
        #
        # returned all values as a list O(N)

        anagrams = dict()
        for string in strs:
            sorted_string = sorted(string) # not in place

            sorted_string = "".join(sorted_string)

            if sorted_string in anagrams:
                anagrams[sorted_string].append(string)
            else:
                anagrams[sorted_string] = [string]
        
        result = []
        for key, value in anagrams.items():
            result.append(value)

        return result
