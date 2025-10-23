# Question 1: Contains 
# Given an integer array nums, return true if any value appears more than once in the array, otherwise return false.

# Aim for a solution with O(n) time and O(n) space, where n is the size of the input array.

class Solution:
    def hasDuplicate(self, nums: list[int]) -> bool:
        dict1 = {}
        for i in nums:
            if i not in dict1:
                dict1[i] = 1
                continue
            else:
                return True
        return False
    
s = Solution()
print("Test Case 1 - [1,2,3,3]")
print("Has Duplicates: ",s.hasDuplicate([1,2,3,3]))
print("Test Case 2 - [1,2,3,4]")
print("Has Duplicates: ",s.hasDuplicate([1,2,3,4]))


    
    