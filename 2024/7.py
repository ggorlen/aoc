pt1_total = 0
pt2_total = 0

with open("7.txt") as f:
    lines = f.readlines()

for line in lines:
    target, nums = [x.strip() for x in line.split(":")]
    target = int(target)
    nums = [int(x) for x in nums.split()]

    def r(nums, concat=False, i=1, curr_total=nums[0]):
        if target == curr_total and i == len(nums):
            return True
        elif i >= len(nums):  
            return False
        elif concat and r(nums, concat, i + 1, int(str(curr_total) + str(nums[i]))):
            return True
        elif r(nums, concat, i + 1, curr_total * nums[i]):
            return True
        elif r(nums, concat, i + 1, curr_total + nums[i]):
            return True
        return False

    if r(nums):
        pt1_total += target

    if r(nums, concat=True):
        pt2_total += target

print(pt1_total)
print(pt2_total)
