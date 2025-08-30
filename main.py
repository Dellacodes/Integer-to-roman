class IntegerToRoman:
    def __init__(self, number):
        self.number = number

    def convert(self):
        vals = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
        syms = ["M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"]
        num = self.number
        res = ""
        for v, s in zip(vals, syms):
            while num >= v:
                res += s
                num -= v
        return res

# Example usage:
if __name__ == "__main__":
    print(IntegerToRoman(1994).convert())
