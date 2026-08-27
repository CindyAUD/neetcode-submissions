class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        max_length = 0
        max_freq = 0
        counts = {}

        for right in range(len(s)):
            right_char = s[right]
            counts[right_char] = counts.get(right_char, 0) + 1

            max_freq = max(max_freq, counts[right_char])

            window_size = right - left + 1

            while window_size - max_freq > k:
                left_char = s[left]
                counts[left_char] -= 1
                left += 1
                window_size = right - left + 1
                
            max_length = max(max_length, window_size)
        return max_length
            
        