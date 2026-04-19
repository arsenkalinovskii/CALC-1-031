from collections.abc import Callable

import timeit

def integrate_fn_lebesgue_stieltjes(n : int, f : Callable[[float], float], F : Callable[[float], float], diap : [float, float]) -> float:
    result = 0.0
    a, b = diap
    delta = (b - a) / n
    for k in range(n):
        x1 = a + delta * k
        x2 = a + delta * (k + 1)
        measure = F(x2) - F(x1)
        result += measure * f(x1)
    return result


ident = lambda x: x
f = lambda x : x**3
F = lambda x : x**2

def integrate_fn(n : int) -> float:
    return integrate_fn_lebesgue_stieltjes(n, f, ident, (0, 4))

def main():
    ns = [1, 2, 5, 10, 20, 100, 500, 1_000, 10_000, 1_000_000]
    print("Lebesgue integral:")
    for n in ns:
        integral = integrate_fn(n)
        t = timeit.timeit(lambda : integrate_fn(n), globals=globals(), number=100)
        print(f"{n} & {integral:.4f} & {(64 - integral):.4e} & {(t / 100 * 1_000):.4e}\\\\")
    print("Lebesgue-Stieltjes integral:")
    for n in ns:
        integral = integrate_fn_lebesgue_stieltjes(n, f, F, (0, 4))
        t = timeit.timeit(lambda : integrate_fn_lebesgue_stieltjes(n, f, F, (0, 4)), globals=globals(), number=100)
        print(f"{n} & {integral:.4f} & {(409.6 - integral):.4e} & {(t / 100 * 1_000):.4e}\\\\")

if __name__ == '__main__':
    main()
