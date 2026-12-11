class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        if len(s) > len(t):
            return False

        left_matches = [0]

        for c in t:
            i = left_matches[-1]
            if i < len(s) and s[i] == c:
                i += 1
            left_matches.append(i)

        right_match = 0

        for i in range(len(t)):
            c = t[-i - 1]

            if right_match + left_matches[-i - 2] + 1 >= len(s):
                return True

            if right_match < len(s) and s[-right_match - 1] == c:
                right_match += 1
            

        return False