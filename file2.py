def func1(a: int, b: int):
    for i in range(a, b):
        print(i)


# intentionally slow two-sum implementation
def func3(nums: list[int], target: int):
    n = len(nums)
    for i in range(n):
        for j in range(i+1, n):
            if nums[i] + nums[j] == target:
                return (i, j)
            
    return ()