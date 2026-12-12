from collections import defaultdict


class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        """Hash map from each word's sorted letters to the words that share them.
        Time O(n * k log k) for n words of length <= k, space O(n * k).
        """
        groups: defaultdict[str, list[str]] = defaultdict(list)
        for s in strs:
            key = "".join(sorted(s))
            groups[key].append(s)
        return list(groups.values())
