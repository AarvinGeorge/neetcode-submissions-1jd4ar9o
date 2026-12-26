#Intuitive solution for minimum window substring: In this solution we define the window and using pointers first expand the window on the right end and look for character number match within s with the countT for string s update the variable keeping track of the shortest length substring whenever there is a match (have == need) and keep going for every valid substring. This way we go through the entire string and would go over each character atmost 2 times this way the solution is more optimized

#Time Complexity : O(m + n) n is the length of s and m is the length of t
#Space complexity : O(k) k is the total number of uniques characters stored in counT and window 

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t=="":
            return ""
        
        countT, window = {}, {}
        for c in t:
            countT[c] = 1 + countT.get(c, 0)

        have, need = 0, len(countT)
        res, resLen = [-1, -1], float("infinity")
        l = 0

        for r in range(len(s)):
            c = s[r]
            window[c] = 1 + window.get(c, 0)

            if c in countT and window[c] == countT[c]:
                have += 1

            while have == need:
                if (r - l + 1) < resLen:
                     res = [l, r]
                     resLen = r - l + 1

                window[s[l]] -= 1
                if s[l] in countT and window[s[l]] < countT[s[l]]:
                    have -= 1
                l += 1
            
        l, r = res
        return s[l : r + 1] if resLen != float("infinity") else ""