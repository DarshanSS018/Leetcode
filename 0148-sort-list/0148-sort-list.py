# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def sortList(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        # l =[]
        # cur = head
        # while cur:
        #     l.append(cur.val)
        #     cur = cur.next
        # l.sort()
        # dum = ListNode(0)
        # cur = dum
        # for n in l:
        #     cur.next = ListNode(n)
        #     cur = cur.next
        # return dum.next


        if not head or not head.next:
            return head
        prev = None
        slow = head
        fast = head

        while fast and fast.next:
            prev = slow
            slow = slow.next
            fast = fast.next.next

        prev.next = None

        left = self.sortList(head)
        right = self.sortList(slow)

        return self.merge(left,right)
    
    def merge(slef,left,right):
        dum = ListNode(0)
        cur = dum
        while left and right:
            if left.val <= right.val:
                cur.next = left
                left = left.next
            else:
                cur.next = right
                right = right.next
            cur = cur.next
        if left:
            cur.next = left
        else:
            cur.next = right
        return dum.next