import re

with open("5.txt", "r") as file:
    ops = file.readline().strip().split()
    nums = {0}
    while True:
        new_nums = set()
        for num in nums:
            for op in ops:
                new_num = None
                if match := re.fullmatch(r"\[(\d+)\]", op):
                    a = match.groups()[0]
                    new_num = (int(str(num)+a))
                elif match := re.fullmatch(r"\[\*(\d+)\]", op):
                    a = int(match.groups()[0])
                    new_num = (num*a)
                elif match := re.fullmatch(r"\[/(\d+)\]", op):
                    a = int(match.groups()[0])
                    new_num = (num//a)
                elif match := re.fullmatch(r"\[(\d+)->(\d+)\]", op):
                    a,b = match.groups()
                    new_num = (int(str(num).replace(a,b)))
                elif match := re.fullmatch(r"\[oct\]", op):
                    new_num = (int(oct(num)[2:]))
                elif match := re.fullmatch(r"\[bksp\]", op):
                    val = str(num)[:-1]
                    if len(val)>0: new_num = (int(val))
                
                if new_num and new_num <= 9999:
                    new_nums.add(new_num)
        
        union = nums.union(new_nums)
        if len(nums) == len(union):
            break
        nums = union
        
    print(sum(nums))