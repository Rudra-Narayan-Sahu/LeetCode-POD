class Solution(object):
    def isPrefixString(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: bool
        """
        build=""
        for ch in words:
            build+=ch
            if build==s:
                return True
        return False