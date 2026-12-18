class pair_elements:
    def Twosums(self, nums, target):
        lookup = {}

        for i, num in enumerate(nums):
            if target - num in lookup:
                return (lookup[target - num], i)
            lookup[num] = i

value = int(input("Enter the target value: "))

print("Index1=%d, Index2=%d" % pair_elements().Twosums((10, 20, 10, 40, 50, 60, 70), value))