
def hammingWeight(n):
    count = 0

    binary = bin(n)[2:]

    for bit in binary:
        if bit == '1':
            count += 1

    return count


n = int(input("Enter a number: "))

print("Number of 1 Bits:", hammingWeight(n))
