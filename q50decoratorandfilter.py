
def myDecorator(func):

    def wrapper(nums):
        result = func(nums)
        print(result)

    return wrapper


@myDecorator
def filterNumbers(nums):
    return list(filter(lambda x: x <= 20, nums))


nums = [5, 10, 23, 40, 8]

filterNumbers(nums)
