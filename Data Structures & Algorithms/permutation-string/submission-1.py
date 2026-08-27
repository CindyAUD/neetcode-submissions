class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2): return False
        
        s1_counts = {}
        window_counts = {}
        
        # 1. Fill the target counts for s1
        for char in s1:
            s1_counts[char] = s1_counts.get(char, 0) + 1
            
        left = 0
        for right in range(len(s2)):
            # 2. Add the right character to the window
            right_char = s2[right]
            window_counts[right_char] = window_counts.get(right_char, 0) + 1
            
            # 3. If the window is too big, shrink it from the left
            if (right - left + 1) > len(s1):
                left_char = s2[left]
                window_counts[left_char] -= 1
                if window_counts[left_char] == 0:
                    del window_counts[left_char]
                left += 1
                
            # 4. Check if our fixed-size window matches the target
            if window_counts == s1_counts:
                return True
                
        return False


        