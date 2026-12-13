class Solution:
    def replaceDigits(self, s: str) -> str:
        s = list(s)

        for i in range(int(len(s) / 2)):
            s[2 * i + 1] = chr(ord(s[2*i]) + int(s[2*i+1]))
            
        return "".join(s)