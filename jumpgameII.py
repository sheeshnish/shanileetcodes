def jump(self, nums):
        n = len(nums)
        left = right = res = 0
        while right < (n - 1):          # right pointer marks farthest jump possible, left is min jump possible
            farthest = 0
            for i in range(left,right + 1):
                farthest = max(farthest, i + nums[i])       # sets farthest to whichever nums[i] gives largest leap
            left = right + 1
            right = farthest
            res += 1                    # loop should stop as farthest becomes last index
        return res
        
