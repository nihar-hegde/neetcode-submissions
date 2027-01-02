class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # if length is not equal then no way they are anagrams
        if len(s) != len(t):
            return False

        # need a array of 26 length for a to z (we know this is only small letter english alphabets )
        count = [0] * 26

        for i in range(len(s)):
            # if we find a letter in string s then increment its pos
            count[ord(s[i]) - ord('a')] += 1 
            # if we find the same letter in string t then decrment its pos by 1
            count[ord(t[i]) - ord('a')] -= 1 

# if we find any value in array that is not 0 then it is false
        for val in count:
            if val != 0:
                return False
        return True
        
        