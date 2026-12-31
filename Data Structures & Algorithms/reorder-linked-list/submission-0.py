# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        
        fast = head.next
        slow = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        list1 = head
        list2 = slow.next
        slow.next = None
        prev = None

        while list2:
            tmp = list2.next
            list2.next = prev
            prev = list2
            list2 = tmp
        
        list2 = prev
        res = ListNode()
        cur = res
        while list1 and list2:
            cur.next = list1
            list1 = list1.next
            cur = cur.next
            cur.next = list2
            list2 = list2.next
            cur = cur.next

        cur.next = list1 or list2
            
            

        




# [2,4,6,8,10]
# 2 - 10 - 8 - 6 - 4
# 2 4 6 8 10

# 2
# 
# 4 6 8 10