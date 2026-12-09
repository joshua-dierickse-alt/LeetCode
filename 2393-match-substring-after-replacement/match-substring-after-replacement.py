from collections import defaultdict

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        m = defaultdict(set)

        for old, new in mappings:
            m[old].add(new)

        def is_match(i):
            for j in range(len(sub)):
                if sub[j] != s[i + j] and s[i + j] not in m[sub[j]]:
                    return False
            return True

        for i in range(len(s) - len(sub) + 1):
            if is_match(i):
                return True
        return False

