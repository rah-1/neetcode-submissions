"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:

        clonesmap = {}

        if not node:
            return None

        clonesmap[node] = Node(node.val)
        q = deque()
        q.append(node)

        while q:
            curr = q.popleft()
            for neigh in curr.neighbors:

                if neigh not in clonesmap:
                    clonesmap[neigh] = Node(neigh.val)
                    q.append(neigh)

                clonesmap[curr].neighbors.append(clonesmap[neigh])

        return clonesmap[node]

