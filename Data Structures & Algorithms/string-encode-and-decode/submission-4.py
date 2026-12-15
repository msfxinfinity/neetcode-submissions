class Solution:

    def encode(self, strs: List[str]) -> str:
        en = ""
        for i in range(len(strs)):
            en += str(len(strs[i]))
            en += '$'
            en += strs[i]

        return en

    def decode(self, s: str) -> List[str]:
        de = []
        i=0
        while i<len(s):
            u = i
            c = ''
            while (s[u]!='$'):
                c += s[u]
                u += 1

            count = int(c)
            x = ""
            for j in range(u+1, u+count+1):
                x += s[j]
            de.append(x)
            i = u+count+1
        return de

