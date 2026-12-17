"""M3 · Do three directions for green take the same path?"""


def todo(name):
    raise NotImplementedError(f"Complete {name} in lab.py · 请在 lab.py 补全 {name}")


def M3():
    # M3 · Do three directions for green take the same path?

    from math import exp, log1p

    def loss(m):
        return log1p(exp(-m))

    def pair(v):
        # TODO pair · See README.md for the exercise.
        return todo("pair")

    writes = {"N": (1, 1, 0), "F": (1, -1, 0), "Q": (1, 0, 1)}
    for name, (target, code, plant) in writes.items():
        assert target**2 + code**2 + plant**2 == 2
        plus, minus = pair(code)
        print(name, target, f"{plus:+.3f} {minus:+.3f}",
              f"{(plus+minus)/2:.3f} {sum(pair(plant))/2:.3f}")


if __name__ == "__main__":
    M3()
