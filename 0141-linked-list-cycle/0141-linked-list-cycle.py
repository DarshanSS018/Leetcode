# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution(object):
    def hasCycle(self, head):
        """
        :type head: ListNode
        :rtype: bool
        """

        cur = head
        seen = set()
        while cur:
            if cur in seen:
                return True
            seen.add(cur)
            cur = cur.next
        return False



        # slow = head
        # fast = head
        # while head:
        #     slow = slow.next
        #     fast = fast.next.next
        #     if slow == fast:
        #         return True
        #     head = head.next
        # return False

        