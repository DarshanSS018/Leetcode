# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def mergeTwoLists(self, list1, list2):
        """
        :type list1: Optional[ListNode]
        :type list2: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        l = []
        cur1 = list1
        cur2 = list2
        while cur1:
            l.append(cur1.val)
            cur1 = cur1.next
        while cur2:
            l.append(cur2.val)
            cur2 = cur2.next
        l.sort()

        tem = ListNode(0)
        cur = tem
        for n in l:
            cur.next = ListNode(n)
            cur = cur.next
        return tem.next
            