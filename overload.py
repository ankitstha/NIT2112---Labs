class Calc:
    def add(self, a, b, *args):
        total = a + b
        for num in args:
            total += num
        return total

calc = Calc()
print(calc.add(1, 2))
print(calc.add(1, 2, 3, 9))
