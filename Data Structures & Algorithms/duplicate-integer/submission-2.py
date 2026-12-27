class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        '''
        input - nums = [1,2,3,3]
        output - True
        

        - code -
        h = []
        loop i 0..n
            if i in h: return True
            else:
                h.append(i) 
        return False
        '''    

        h = set()

        for i in nums:
            if i in h: return True
            else: h.add(i)
        return False
