class FuzzySet:
    def __init__(self, name, a, b, c, d):
        self.name = name
        self.a = a
        self.b = b
        self.c = c
        self.d = d

    def calculate_membership(self, x):
        if self.b <= x <= self.c:
            return 1.0

        if x <= self.a or x >= self.d:
            return 0.0

        if self.a < x < self.b:
            return (x - self.a) / (self.b - self.a)

        return (self.d - x) / (self.d - self.c)