class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        hashmap = defaultdict(int)
        hashmap[0] = 1
        res = 0
        running_sum = 0

        for n in nums:
            running_sum += n
            lookup = running_sum - k
            if lookup in hashmap:
                res += hashmap[lookup]
            hashmap[running_sum] += 1

        return res

        # hashmap will store all the prefix sums prior to the current number
        # and will be used the get all the sums 

        # Time: O(n)
        # Space: O(n) worst every running sum is unique
            
