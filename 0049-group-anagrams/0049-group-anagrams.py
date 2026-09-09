class Solution(object):
    def groupAnagrams(self, strs):
        """
        :type strs: List[str]
        :rtype: List[List[str]]
        """
        d ={}
        for s in strs:
            k = "".join(sorted(s))
            if k in d:
                d[k].append(s)
            else:
                d[k]=[s]
        return list(d.values())

        