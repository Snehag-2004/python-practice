
def wordBreak(s, wordDict):
    wordSet = set(wordDict)
    result = []

    def backtrack(start, path):
        if start == len(s):
            result.append(" ".join(path))
            return

        for end in range(start + 1, len(s) + 1):
            word = s[start:end]

            if word in wordSet:
                path.append(word)
                backtrack(end, path)
                path.pop()

    backtrack(0, [])

    if result:
        print("Can Segment: true")
        print("Segmentations:")
        for pattern in result:
            print(pattern)
    else:
        print("Can Segment: false")
        print("Segmentations: None")


# Example input
s = "catsanddog"
wordDict = ["cat", "cats", "and", "sand", "dog"]

wordBreak(s, wordDict)
