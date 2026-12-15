class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # A window of len(s1) can't fit inside a shorter s2
        if len(s1) > len(s2):
            return False

        # Counter makes a dict of letter -> how many times it appears
        need = Counter(s1)

        # Letter counts for the first window (first len(s1) chars of s2)
        window = Counter(s2[:len(s1)])

        # Check the first window before sliding
        if window == need:
            return True

        # Slide the window one step at a time
        for right in range(len(s1), len(s2)):
            # Add the new letter entering on the right
            window[s2[right]] += 1

            # Remove the letter leaving on the left
            left_char = s2[right - len(s1)]
            window[left_char] -= 1
            if window[left_char] == 0:
                del window[left_char]  # keep counts clean so == works

            # If counts match, this window is a permutation of s1
            if window == need:
                return True

        return False