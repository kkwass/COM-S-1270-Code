# Karlee Wasson   12-9-25
# COM S 1270
# Finds all indices


def twoSumLoops(nums, target):
    n = len(nums)
    for i in range(n):
        for j in range(i + 1, n):
            if nums[i] + nums[j] == target:
                return [i, j]
    return None

def twoSumDict(nums, target):
    value_to_index = {}  

    for i, num in enumerate(nums):
        complement = target - num
        if complement in value_to_index:
            return [value_to_index[complement], i]
        value_to_index[num] = i
    return None

def twoSumLoopsAll(nums, target):
    n = len(nums)
    all_pairs = []

    for i in range(n):
        for j in range(i + 1, n):
            if nums[i] + nums[j] == target:
                all_pairs.append([i, j])
    return all_pairs

def twoSumDictAll(nums, target):
    value_to_indices = {}  
    all_pairs = []

    for i, num in enumerate(nums):
        complement = target - num
        if complement in value_to_indices:
            for j in value_to_indices[complement]:
                all_pairs.append([j, i])

        if num not in value_to_indices:
            value_to_indices[num] = []
        value_to_indices[num].append(i)
    return all_pairs

def main():
    nums = [2, 7, 3, 6, 4, 8]
    target = 9

    print("Array:", nums)
    print("Target:", target)
    print()

    result_loops = twoSumLoops(nums, target)
    result_dict = twoSumDict(nums, target)

    print("Loops (one pair):", result_loops)
    print("Dict  (one pair):", result_dict)
    print()

    result_loops_all = twoSumLoopsAll(nums, target)
    result_dict_all = twoSumDictAll(nums, target)

    print("All Loops (all pairs):", result_loops_all)
    print("All Dict  (all pairs):", result_dict_all)

if __name__ == "__main__":
    main()
