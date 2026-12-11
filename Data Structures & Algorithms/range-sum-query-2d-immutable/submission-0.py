class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        self.matrix = matrix

        row = [0] * (len(matrix[0]) + 1)
        self.prefix = []
        for i in range(len(matrix) + 1):
            self.prefix.append(row[::])


        '''
        - recurr = self.prefix[r][c] = self.prefix[r - 1] 

        [[0, 0, 0, 0, 0, 0], 
         [0, 3, 3, 4, 8, 10], 
         [0, 8, 14, 18, 24, 27], 
         [0, 9, 17, 21, 28, 36], 
         [0, 13, 22, 26, 34, 49], 
         [0, 14, 23, 30, 38, 58]]

        '''

        for i in range(1, len(self.prefix)):
            total = 0
            for j in range(1, len(self.prefix[0])):
                total += self.matrix[i - 1][j - 1]
                self.prefix[i][j] += total + self.prefix[i - 1][j]
            
    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        return self.prefix[row2 + 1][col2 + 1] - self.prefix[row1][col2 + 1] - self.prefix[row2 + 1][col1] + self.prefix[row1][col1]


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)