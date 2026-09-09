class Solution(object):
    def twoSum(self, numbers, target):
        """
        :type numbers: List[int]
        :type target: int
        :rtype: List[int]
        """

        # for i in range(len(numbers)):
        #     for j in range(i):
        #         if numbers[j]  + numbers[i] == target:
        #             return [j+1,i+1]
        # return False

        seen = {}
        for i in range (len(numbers)):
            need = target - numbers[i]
            if need in seen:
                return [seen[need] + 1,i + 1]
            seen[numbers[i]] = i




        