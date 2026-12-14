class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        if digits == "":
            return []

        ans = []

        letter_dict = {
            "2": ["a", "b", "c"],
            "3": ["d", "e", "f"],
            "4": ["g", "h", "i"],
            "5": ["j", "k", "l"],
            "6": ["m", "n", "o"],
            "7": ["p", "q", "r", "s"],
            "8": ["t", "u", "v"],
            "9": ["w", "x", "y", "z"],
        }

        def backtrack(path, remain):
            if len(path) == len(digits):
                ans.append(path)
                return
            for ch in letter_dict[remain[0]]:
                new_path = path + ch
                new_remain = remain[1:]
                backtrack(new_path, new_remain)

        backtrack("", digits)

        return ans
