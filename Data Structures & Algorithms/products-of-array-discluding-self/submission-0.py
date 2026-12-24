class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        #initial: create array of the same size of nums, then store the entire thing in all of them, then go through and divide by nums[i] 
        #for without division, think everthing to left x right 

        n = len(nums)
        left = [1] * n 
        right = [1] * n 
        for i in range(1, n):
           left[i] = left[i - 1] * nums[i - 1]
        
        for i in range(n-2, -1, -1):
            right[i] = right[i + 1] * nums[i + 1]

        output = [1] * n
        for i in range(n):
            output[i] = left[i] * right[i]

        return output


#the pattern i need to remember from this one is that i can avoid division by making the arrays of everything multiplied to the right and left, and then multiplying those two together.
