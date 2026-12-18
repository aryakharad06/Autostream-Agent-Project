class Solution:
    def rowAndMaximumOnes(self, mat: list[list[int]]) -> list[int]:
        max_ones = 0
        row_index = 0

        for i in range(len(mat)):
            count = mat[i].count(1)

            if count > max_ones:
                max_ones = count
                row_index = i

        return [row_index, max_ones]