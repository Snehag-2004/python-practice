
n = int(input("Enter a number: "))

binary = bin(n)[2:]

count = 0

for bit in reversed(binary):
    if bit == '0':
        count += 1
    else:
        break

print("Trailing Zeros:", count)
