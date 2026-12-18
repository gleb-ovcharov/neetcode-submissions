# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def hasCycle(self, head: ListNode | None) -> bool:
        hashes = set()
        while head:
            h = hash(head)
            if h in hashes:
                return True
            
            hashes.add(h)
            head = head.next

        return False


if __name__ == "__main__":
    s = Solution()

    l = t = ListNode()
    values = [1,2,3,4]

    for x in values:
        t.next = ListNode(x, None)
        t = t.next

    # t.next = l.next.next

    print(s.hasCycle(l.next))
