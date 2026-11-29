class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> List[str]:

        words = set(wordDict)
        memo = {}

        def backtrack(start):

            if start == len(s):
                return [""]

            if start in memo:
                return memo[start]

            result = []

            for end in range(start + 1, len(s) + 1):

                word = s[start:end]

                if word in words:

                    remaining = backtrack(end)

                    for sentence in remaining:

                        if sentence:
                            result.append(word + " " + sentence)
                        else:
                            result.append(word)

            memo[start] = result
            return result

        return backtrack(0)