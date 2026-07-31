class Solution(object):
    def plusOne(self, digits):
        """
        :type digits: List[int]
        :rtype: List[int]
        """
        num =0
        for digit in digits:
            num = num*10 + digit
        num +=1    
        digits = [int(d) for d in str(num)]
        return digits
