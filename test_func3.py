from file2 import func3

test_cases = [
    ([2, 7, 11, 15], 9, (0, 1)),      # Found at start
    ([1, 2, 3, 4], 7, (2, 3)),        # Found at end
    ([1, 2, 3], 10, ()),              # Not found
    ([2, 2], 4, (0, 1)),              # Duplicates
    ([5], 10, ()),                    # Single element
    ([], 5, ()),                      # Empty list
]

print("Testing func3 optimization:")
all_pass = True
for nums, target, expected in test_cases:
    result = func3(nums, target)
    passed = result == expected
    all_pass = all_pass and passed
    status = "✓" if passed else "✗"
    print(f"{status} func3({nums}, {target}) = {result} (expected {expected})")

print(f"\n{'All tests passed!' if all_pass else 'Some tests failed!'}")
