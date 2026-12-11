class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        rank = [0] * (len(nums) + 1)
        parent = []
        size = [1] * len(nums)

        for i in range(len(nums) + 1):
            parent.append(i)
        
        # method to return the parent of a given node
        def find(x):
            # if this node is a parent of itself
            if x == parent[x]:
                return x
            else:
                parent[x] = find(parent[x])
                return parent[x]
        
        # method to join the two trees
        def union(x, y):
            # find the parent of the two
            p1, p2 = find(x), find(y)

            # if the two have the same parent, return False since this is not possible
            if p1 == p2:
                return False

            # if they can be joined, join according to rank. smaller rank get attached to larger rank
            if rank[p1] > rank[p2]:
                parent[p2] = p1
                size[p1] += size[p2]
            elif rank[p1] < rank[p2]:
                parent[p1] = p2
                size[p2] += size[p1]
            elif rank[p1] == rank[p2]:
                parent[p2] = p1
                rank[p1] += 1 
                size[p1] += size[p2]
            return True

        ''' 
        - for each num, check if num + 1 is there, if it is, set num + 1 to parent
        '''

        numDict = dict()

        for i in range(len(nums)):
            numDict[nums[i]] = i

        for num in numDict:
            if num + 1 in numDict:
                union(numDict[num], numDict[num + 1])
        
        if not size:
            return 0
        return max(max(size),0)

            
