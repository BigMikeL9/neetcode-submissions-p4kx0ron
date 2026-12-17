class Solution:
    def climbStairs(self, n: int) -> int:
        arr = [None] * (n + 1)

        arr[n] = 1
        arr[n - 1] = 1
        
        for i in range(n - 2, -1, -1):
            print(i)
            arr[i]  = arr[i + 1] + arr[i + 2]

        print(arr)
        
        return arr[0]
