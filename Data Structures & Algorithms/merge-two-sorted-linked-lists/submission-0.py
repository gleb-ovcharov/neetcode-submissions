class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        cur1, cur2 = list1, list2
        if cur1 and not cur2:
            return cur1
        elif cur2 and not cur1:
            return cur2

        
        
        tail = cur = ListNode()
        while cur1 or cur2:
            if not cur1:
                tail.next = cur2
                cur2 = None
                break
            elif not cur2:
                tail.next = cur1
                cur1 = None
                break

            elif cur1.val < cur2.val:
                tail.next = ListNode(cur1.val, None)
                cur1 = cur1.next
                tail = tail.next
            else:
                tail.next = ListNode(cur2.val, None)
                cur2 = cur2.next
                tail = tail.next

        return cur.next