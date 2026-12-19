def mae(a, p): return sum(abs(x - y) for x, y in zip(a, p)) / len(a)
