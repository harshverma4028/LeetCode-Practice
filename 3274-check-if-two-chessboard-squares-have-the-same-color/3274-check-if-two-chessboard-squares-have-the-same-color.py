class Solution:
    def checkTwoChessboards(self, coordinate1: str, coordinate2: str) -> bool:
        
        col1 = coordinate1[0]
        row1 = coordinate1[1]

        col2 = coordinate2[0]
        row2 = coordinate2[1]

        col1 = ord(col1)  - ord('a') + 1
        col2  = ord(col2) - ord('a') + 1

        row1 = int(row1)
        row2 = int(row2)

        sum1 = col1 + row1
        sum2 = col2 + row2

        return sum1 % 2 == sum2 % 2