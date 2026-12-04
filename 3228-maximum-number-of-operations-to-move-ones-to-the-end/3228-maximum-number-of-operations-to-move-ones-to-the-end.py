class Solution(object):
    def maxOperations(self, s):
        result = 0
        ones = 0
        use = False
        
        for c in s:
            if c == '0':
                use = True
            else:
                if use:
                    result += ones
                ones += 1
                use = False
        
        if use:
            result += ones
        
        return result
        