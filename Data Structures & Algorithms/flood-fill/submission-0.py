class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        rows, cols = len(image), len(image[0])
        visited = set()
        dirs = [(1,0), (-1, 0), (0, -1), (0,1)]
        originalColor = image[sr][sc]
        def fill(r,c):
            
            if r < 0 or r >= rows or c < 0 or c >= cols or (r,c) in visited or image[r][c] != originalColor:
                return
            
            image[r][c] = color
            visited.add((r,c))

            for nr, nc in dirs:
                dr = nr + r
                dc = nc + c

                fill(dr,dc)

        fill(sr,sc)

        return image