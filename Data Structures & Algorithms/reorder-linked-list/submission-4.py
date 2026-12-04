# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        nodes = [] # [2, 4, 6, 8]
        test = []

        curr = head
        while curr:
            nodes.append(curr)
            test.append(curr.val)
            curr = curr.next

        print(test)

        curr = head
        print(curr.val)
        l = 1
        r = len(nodes) - 1

        while l <= r:
            print(curr.next.val)
            curr.next = nodes[r]
            curr.next.next = nodes[l]

            l += 1
            r -= 1
            curr = curr.next.next

        curr.next = None

        # Time: O(n)
        # Space: O(n)
        