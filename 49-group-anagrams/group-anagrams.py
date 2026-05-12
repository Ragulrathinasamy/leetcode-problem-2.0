class Solution:
    def groupAnagrams(self, strs):
        anagram_map = {}

        for s in strs:
            # Sort the string to create a key
            key = "".join(sorted(s))
            
            if key not in anagram_map:
                anagram_map[key] = []
            anagram_map[key].append(s)

        return list(anagram_map.values())
