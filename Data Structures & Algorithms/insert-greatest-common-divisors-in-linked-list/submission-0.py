from typing import Optional
from math import gcd

class Solution:
    def insertGreatestCommonDivisors(self, head: Optional[ListNode]) -> Optional[ListNode]:

        curr = head

        while curr and curr.next:
            next_node = curr.next

            gcd_value = gcd(curr.val, next_node.val)

            new_node = ListNode(gcd_value)

            curr.next = new_node
            new_node.next = next_node

            curr = next_node

        return head