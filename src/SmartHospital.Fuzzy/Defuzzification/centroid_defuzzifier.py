class CentroidDefuzzifier:
    def __init__(self, resolution=1000):
        self.resolution = resolution

    def defuzzify(self, output_variable, clipped_degrees):
        min_val = output_variable.min_val
        max_val = output_variable.max_val
        step = (max_val - min_val) / self.resolution

        numerator = 0.0
        denominator = 0.0

        for i in range(self.resolution + 1):
            x = min_val + (i * step)
            max_membership = 0.0

            for fuzzy_set in output_variable.sets:
                clip_value = clipped_degrees.get(fuzzy_set.name, 0.0)
                if clip_value > 0.0:
                    membership = min(fuzzy_set.calculate_membership(x), clip_value)
                    if membership > max_membership:
                        max_membership = membership

            numerator += x * max_membership
            denominator += max_membership

        if denominator == 0.0:
            return 0.0

        return round(numerator / denominator, 2)