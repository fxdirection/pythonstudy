class Calculator:
    def __init__(self,num): # 初始化，必须传参数num
        self.num = num

    def sum(self):
        total = 0
        for i in self.num:
            total += i
        return total

    def avg(self):
        return self.sum() / len(self.num)

nums = [1, 2, 3, 4, 5]
calc = Calculator(nums) # 类的实例

print(calc.sum())
print(calc.avg())