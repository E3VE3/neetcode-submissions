class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        nu = set()
        
        for i, num in enumerate(nums):
            if i > 0 and num==nums[i-1]:
                continue
            left= i + 1
            right = len(nums)-1

            while left < right:
                sON = num + nums[left] + nums[right]
            
                if sON == 0:
                    nu.add((num, nums[left], nums[right]))
                    left+=1
                    right-=1
                elif sON < 0:
                    left += 1
                else:
                    right-=1
        return list(nu)
            