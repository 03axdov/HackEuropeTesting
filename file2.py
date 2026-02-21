def func1(a: int, b: int):
    for i in range(a, b):
        print(i)


# intentionally slow two-sum implementation
def func3(nums: list[int], target: int):
    seen = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return (seen[complement], i)
        seen[num] = i
    return ()