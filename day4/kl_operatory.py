from functools import total_ordering


class Number:
    def __init__(self, value):
        self.values = value


num1 = Number(5)
num2 = Number(10)

# print(num1 < num2)
# TypeError: '<' not supported between instances of 'Number' and 'Number'
print(num1.values < num2.values)


@total_ordering
class NumberDecimal:
    def __init__(self, value):
        self.values = value

    def __lt__(self, other):
        return self.values < other.values

    def __eq__(self, other) -> bool:
        return self.values == other.values

    def __add__(self, other):
        if isinstance(other, NumberDecimal):
            return self.values + other.values
        return NotImplemented


num3 = NumberDecimal(5)
num4 = NumberDecimal(10)
print(num3 < num4)  # True

num5 = NumberDecimal(10)
print(num5 == num4)  # True

print(num5 > num3)  # True

print(5 + 5)
# print(num3 + num5)
# TypeError: unsupported operand type(s) for +: 'NumberDecimal' and 'NumberDecimal'
# po dodaniu __add__ wynik -> 10
