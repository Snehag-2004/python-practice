
s = input("Enter string: ")
sub = input("Enter substring: ")

index = s.find(sub)

result = ""

for i in range(len(sub)):
    ch = sub[i]

    if ch == 'a':
        result += 'z'
    else:
        result += chr(ord(ch) - 1)

s = s[:index] + result + s[index + len(sub):]

print("Result:", s)
