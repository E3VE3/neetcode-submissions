class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sor =sorted(s)

        sor2 =sorted(t)

        if sor == sor2:
            return True
        return False