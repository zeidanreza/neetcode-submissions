class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #contains key is a O(n)
        #strat: check target - nums, check if contain in dict, then place if not already there, but if there then return 
        seen = {}
        for i, x in enumerate(nums): #also gives index
            diff = target - x
            if diff in seen:
                return [seen[diff], i]
            
            seen[x] = i 
        return []

        

