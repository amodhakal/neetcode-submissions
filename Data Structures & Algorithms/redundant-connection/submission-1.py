class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        found_vt = set()
        for e1, e2 in edges:
            found_vt.add(e1)
            found_vt.add(e2)

        for e1, e2 in edges:
            if e1 not in found_vt and e2 not in found_vt:
                return [e1, e2]
            
            found_vt.discard(e1)
            found_vt.discard(e2)
            