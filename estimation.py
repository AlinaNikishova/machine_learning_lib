def mae(a, p): return sum(abs(x - y) for x, y in zip(a, p)) / len(a)
def mse(a, p): return sum((x - y) ** 2 for x, y in zip(a, p)) / len(a)
