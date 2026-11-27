class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        hash_map ={}
        for i,num in enumerate(nums):
            complement=target-num
            if complement in hash_map:
                return[hash_map[complement],i]
            hash_map[num]=i
        return[]

if __name__=="__main__":
    sol=Solution()
    nums = [2,7,11,15]
    target = 9
    res=sol.twoSum(nums,target)
    print(res)