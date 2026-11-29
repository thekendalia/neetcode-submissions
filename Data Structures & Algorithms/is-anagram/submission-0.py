class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_d = {}
        t_d = {}
        for letter in s:
            if letter in s_d:
                s_d[letter] += 1
            else:
                s_d[letter] = 1
        for letters in t:
            if letters in t_d:
                t_d[letters] += 1
            else:
                t_d[letters] = 1
        print(s_d)
        print(t_d)
        if s_d == t_d:
            return True
        else:
            return False
