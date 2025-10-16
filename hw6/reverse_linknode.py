class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def isPalindrome(self, head) -> bool:
        if not head:
            return True

        fs = head
        sl = head
        while fs.next and fs.next.next:
            fs = fs.next.next
            sl = sl.next

        if fs.next:
            half_end = sl
            half_start = sl.next
        else:
            half_end = sl
            half_start = sl

        prev = None
        cur = head
        nex = cur.next
        while cur != half_end:
            cur.next = prev
            prev = cur
            cur = nex
            nex = cur.next
        le = half_end
        ri = half_start

        while ri:
            if le.val != ri.val:
                return False
            else:
                le = le.next
                ri = ri.next
        return True
    
print(Solution.isPalindrome(input()))