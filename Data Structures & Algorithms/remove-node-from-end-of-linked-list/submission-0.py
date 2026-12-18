# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        count = 0
        cur = head
        while cur:
            cur = cur.next
            count += 1

        cur = head
        deleted = count - n
        i = 0

        if deleted == 0:
            head = head.next
        
        while i < deleted:
            if i == deleted - 1:
                cur.next = cur.next.next

            i += 1
            cur = cur.next

        return head


if __name__ == "__main__":
    s = Solution()

    l = t = ListNode()
    values = [1, 2]
    for x in values:
        t.next = ListNode(x)
        t = t.next

    head = s.removeNthFromEnd(l.next, 2)
    while head:
        print(head.val)
        head = head.next

        