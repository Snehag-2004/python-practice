
def palindrome_decorator(func):

    def wrapper(num):
        result = func(num)

        if result:
            print(num, "is a Palindrome")
        else:
            print(num, "is Not a Palindrome")

    return wrapper


@palindrome_decorator
def checkPalindrome(num):
    return str(num) == str(num)[::-1]


num = int(input("Enter number: "))
checkPalindrome(num)
