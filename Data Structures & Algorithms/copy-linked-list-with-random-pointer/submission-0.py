"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None
        m = {}
        newHead = Node(head.val)
        m[head] = newHead
        oldtemp = head.next
        newtemp = newHead
        while oldtemp:
            copyNode = Node(oldtemp.val)
            newtemp.next = copyNode
            m[oldtemp] = copyNode
            newtemp = newtemp.next
            oldtemp = oldtemp.next
        oldtemp = head
        newtemp = newHead    
        while oldtemp:
            newtemp.random = m.get(oldtemp.random)
            newtemp = newtemp.next
            oldtemp = oldtemp.next
        return newHead    