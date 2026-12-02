class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stack = [] # (temp, index)

        for i, temp in enumerate(temperatures):
            # check last item in stack
            while len(stack) != 0 and stack[-1][0] < temp:
                last_temp, last_temp_indx = stack.pop()
                res[last_temp_indx] = i - last_temp_indx

            stack.append((temp, i))

        return res

        # Time: O(n)
        # Space: O(n) worst case all temp are decreasing left to right and we store all of them in the stack