class Solution(object):
    def hammingWeight(self, n):
        """
        :type n: int
        :rtype: int
        """
        binary = format(n,'b')
        temp = binary
        toString = str(temp)
        count = 0
        for i in toString:
            if i == '1':
                count += 1
        return count

        