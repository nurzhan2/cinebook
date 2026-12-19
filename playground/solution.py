class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        word = ""
        for i in words:
            if len(s) > len(word):
                word += i
                continue
            break
        print(word)

        return word == s
