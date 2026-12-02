
s = input("Enter string: ")

visited = [False] * 26

left = 0
maximum = 0

for right in range(len(s)):

    index = ord(s[right]) - ord('a')

    while visited[index]:
        old_index = ord(s[left]) - ord('a')
        visited[old_index] = False
        left += 1

    visited[index] = True

    maximum = max(maximum, right - left + 1)

print("Length of longest unique substring:", maximum)
