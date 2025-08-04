class pair_elements :
    def twosums(self, nums, target):
        Lookup = {}

        for i, num in enumerate(nums):
            if target - num in Lookup:
                return [Lookup[target - num], i]
            Lookup[num] = i

value = int(input("enterthe sum of which you want to make search of :"))            
print("index1%d index2%d" % 
      pair_elements().twosums([2, 7, 11, 15], value))