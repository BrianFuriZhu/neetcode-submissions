class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #combine the strings
        #put into a dict
        #check if theres character appears only once at the end
        count_s = {}
        count_t = {}
        if len(s) != len(t):
            return False

        for i in s:
            count_s[i] = count_s.get(i,0)+1
        for i in t:
            count_t[i] = count_t.get(i,0)+1

        if count_s != count_t:
            return False
        return True