class Solution:
    def numTilePossibilities(self, tiles: str) -> int:
        ret = []
        visited = set()
        tiles = sorted(tiles)

        def backtrack(path):
            if len(path) > 0:
                ret.append(path[::])

            for i in range(len(tiles)):
                if i in visited:
                    continue
                if i > 0 and tiles[i] == tiles[i - 1] and (i-1) not  in visited:
                    continue
                
                path.append(tiles[i])
                visited.add(i)
                backtrack(path)
                path.pop()
                visited.remove(i)


        backtrack([])
        return len(ret)
