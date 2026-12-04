class FuzzyVariable:
    def __init__(self, name, min_val, max_val):
        self.name = name
        self.min_val = min_val
        self.max_val = max_val
        self.sets = []

    def add_set(self, fuzzy_set):
        self.sets.append(fuzzy_set)

    def fuzzify(self, value):
        clamped_value = max(self.min_val, min(value, self.max_val))
        results = {}

        for fuzzy_set in self.sets:
            results[fuzzy_set.name] = fuzzy_set.calculate_membership(clamped_value)

        return results