

# Question 2: Two Sum 
# Given an array of integers nums and an integer target, return the indices i and j such that nums[i] + nums[j] == target and i != j.

# You may assume that every input has exactly one pair of indices i and j that satisfy the condition.

# Return the answer with the smaller index first.

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        dict1 = {}
        for idx,val in enumerate(nums):
            diff = target - val
            if diff in dict1:
                return [dict1[diff],idx]
            dict1[val]=idx
    
s = Solution()
print("Test Case 1 - [3,4,5,6] ,7")
print("Two numbers index that sum up 7: ",s.twoSum([3,4,5,6],7))
print("Test Case 2 - [4,5,6] ,10")
print("Two numbers index that sum up 10: ",s.twoSum([4,5,6],10))

#Time Complexity - O(n+m)=o(n)
#Space Complexity - O(1)

    
    