from collections import Counter
from typing import List

class Solution:
    def findPairs(self, nums: List[int], k: int) -> int:
        # handling the negative value first of target k
        if k < 0:
            return 0
        count = 0
        freq = Counter(nums)
        # handling the k=0 case for target
        if k == 0:
            # handling if k > freq
            for i in freq:
                if freq[i]>1:
                    count+=1
        #handling freq[num] + k      
        else:
            for i in freq:
                if i+k in freq:
                    count += 1

        return count

        