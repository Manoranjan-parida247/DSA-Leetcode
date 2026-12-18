class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        map = {}

        for s in strs:
            freq = [0] * 26

            for c in s:
                idx = ord(c) - ord('a')
                freq[idx] += 1

            key = tuple(freq)

            if key not in map:
                map[key] = [s]
            else:
                map[key].append(s)

        return list(map.values())