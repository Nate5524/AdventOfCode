import re

with open("5.txt", "r") as file:
    ops = file.readline().strip().split()
    nums = {0}
    for _ in range(3):
        new_nums = set()
        for num in nums:
            for op in ops:
                if match := re.fullmatch(r"\[(\d+)\]", op):
                    a = match.groups()[0]
                    new_nums.add(int(str(num)+a))
                elif match := re.fullmatch(r"\[\*(\d+)\]", op):
                    a = int(match.groups()[0])
                    new_nums.add(num*a)
                elif match := re.fullmatch(r"\[/(\d+)\]", op):
                    a = int(match.groups()[0])
                    new_nums.add(num//a)
                elif match := re.fullmatch(r"\[(\d+)->(\d+)\]", op):
                    a,b = match.groups()
                    new_nums.add(int(str(num).replace(a,b)))
                elif match := re.fullmatch(r"\[oct\]", op):
                    new_nums.add(int(oct(num)[2:]))
                elif match := re.fullmatch(r"\[bksp\]", op):
                    val = str(num)[:-1]
                    if len(val)>0: new_nums.add(int(val))
        nums = nums.union(new_nums)
    print(sum(nums))