class Solution(object):
    def searchMatrix(self, matrix, target):
        """
        :type matrix: List[List[int]]
        :type target: int
        :rtype: bool
        """
        # m*n complexity

        # for i in range(len(matrix)):
        #     for j in range(len(matrix[0])):
        #         if matrix[i][j] == target:
        #             return True
        # return False

        # m*(log n) complexity

        # for i in range(len(matrix)):
        #     l = 0
        #     r = len(matrix[0]) - 1
        #     while l <= r:
        #         mid = (l+r)//2
        #         if matrix[i][mid] == target:
        #             return True
        #         elif matrix[i][mid] > target:
        #             r = mid - 1
        #         else:
        #             l = mid + 1
        # return False

        # this is [log(m) * log(n)]  complexity again failed, cmon u can do it
        # l1 = 0
        # r1 = len(matrix)-1
        # while l1 <= r1:
        #     mid1 = (l1+r1)//2
        #     l2 = 0
        #     r2 = len(matrix[0])-1
        #     while(l2 <= r2):
        #         mid2 = (l2+r2)//2
        #         if matrix[mid1][mid2] == target:
        #             return True
        #         elif matrix[mid1][mid2] > target:
        #             r2 = mid2 - 1
        #         else:
        #             l2 = mid2 + 1
        #     if matrix[mid1][mid2] > target:
        #         r1 = mid1 - 1
        #     else:
        #         l1 = mid1 + 1
        # return False

        # attempt 4 ;)..hopefully log(m*n)

        rows = len(matrix)
        cols = len(matrix[0])
        l = 0
        r = (rows * cols) - 1
        while l <= r:
            mid = (l+r)//2
            row = mid // cols
            col = mid % cols
            if matrix[row][col] == target:
                return True
            elif matrix[row][col] > target:
                r = mid - 1
            else:
                l = mid + 1
        return False

         