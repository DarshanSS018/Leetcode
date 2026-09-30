# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def mergeKLists(self, lists):
        """
        :type lists: List[Optional[ListNode]]
        :rtype: Optional[ListNode]
        """
        l= []
        for i in range(len(lists)):
            cur = lists[i]
            while cur:
                l.append(cur.val)
                cur = cur.next
        l.sort()
        dup = ListNode(0)
        cur = dup
        for n in l:
            cur.next = ListNode(n)
            cur = cur.next
        return dup.next

        
        