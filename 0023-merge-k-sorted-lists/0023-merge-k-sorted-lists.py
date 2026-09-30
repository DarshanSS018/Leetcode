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
        # l= []
        # for i in range(len(lists)):
        #     cur = lists[i]
        #     while cur:
        #         l.append(cur.val)
        #         cur = cur.next
        # l.sort()
        # dup = ListNode(0)
        # cur = dup
        # for n in l:
        #     cur.next = ListNode(n)
        #     cur = cur.next
        # return dup.next

        if not lists:
            return None
        
        def merge_lists(l1,l2):
            dup = ListNode(0)
            cur = dup
            while l1 and l2:
                if l1.val <= l2.val:
                    cur.next = l1
                    l1 = l1.next
                else:
                    cur.next = l2
                    l2 = l2.next
                cur = cur.next
            if l1:
                cur.next = l1
            else:
                cur.next = l2
            return dup.next
        
        while(len(lists)) > 1:
            merged = []
            for i in range(0,len(lists),2):
                l1 = lists[i]
                if i+1 < len(lists):
                    l2 = lists[i+1]
                else:
                    l2 = None
                merged.append(merge_lists(l1,l2))
            lists = merged

        return lists[0]

      


        