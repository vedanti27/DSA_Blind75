# Question 2: Valid Anagram 
# Given two strings s and t, return true if the two strings are anagrams of each other, otherwise return false.
# An anagram is a string that contains the exact same characters as another string, but the order of the characters 
# can be different.

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if (len(s)!= len(t)):
            return False
        else:
            dict1 ={}
            dict2={}
            for i in range (len(s)):
                if s[i] not in dict1: dict1[s[i]] = 1
                else: dict1[s[i]] += 1

                if t[i] not in dict2: dict2[t[i]] = 1
                else: dict2[t[i]] += 1
            if (dict1 == dict2): return True
            else : return False
    
s = Solution()
print("Test Case 1 - racecar and carrace")
print("Is anagram: ",s.isAnagram("racecar","carrace"))
print("Test Case 2 - jar and jam")
print("Is anagram: ",s.isAnagram("jar","jam"))

#Time Complexity - O(n+m)=o(n)
#Space Complexity - O(1)

    
    