"""ProbSolveCount: the counts of TeX against Python integers (plan-008, step 8b).

Defines cases(rng, count) in the form of fastprob.py; fastprob.py collects it."""
from math import comb, factorial, perm


def stirling2(n, k):
    row = [1] + [0] * k
    for i in range(1, n + 1):
        for j in range(min(i, k), 0, -1):
            row[j] = j * row[j] + row[j - 1]
        row[0] = 0
    return row[k]


def derangement(n):
    d = 1
    for i in range(1, n + 1):
        d = i * d + (-1) ** i
    return d


def multinomial(parts):
    total, rest = 1, sum(parts)
    for part in parts:
        total *= comb(rest, part)
        rest -= part
    return total


def cases(rng, count):
    result = []
    n_cases = max(count // 4, 8)

    def add(i, define, value, formula):
        setup = f"\\ProbDefineCount{{id=sc{i}, {define}}}\\ProbSolveCount{{id=sc{i}}}"
        result.append((setup, f"\\tc_store_item:nn {{sc{i}}} {{value}}", str(value)))
        result.append(("", f"\\tl_to_str:e {{ \\tc_store_item:nn {{sc{i}}} {{formula}} }}", formula))

    for i in range(n_cases):
        kind = i % 8
        if kind == 0:
            n = rng.randint(0, 200)
            add(i, f"op=fact, n={n}", factorial(n), f"{n}!")
        elif kind == 1:
            n = rng.randint(0, 200)
            k = rng.randint(0, n)
            add(i, f"op=perm, n={n}, k={k}", perm(n, k), f"A_{{{n}}}^{{{k}}}")
        elif kind == 2:
            n = rng.randint(0, 200)
            k = rng.randint(0, n)
            add(i, f"op=comb, n={n}, k={k}", comb(n, k), f"C_{{{n}}}^{{{k}}}")
        elif kind == 3:
            n = rng.randint(0, 100)
            k = rng.randint(0, 100)
            value = 1 if k == 0 else (0 if n == 0 else comb(n + k - 1, k))
            add(i, f"op=comb-rep, n={n}, k={k}", value, f"\\overline {{C}}_{{{n}}}^{{{k}}}")
        elif kind == 4:
            n = rng.randint(0, 70)
            k = rng.randint(0, n)
            add(i, f"op=stirling2, n={n}, k={k}", stirling2(n, k), f"S_{{{n}}}^{{{k}}}")
        elif kind == 5:
            n = rng.randint(0, 200)
            add(i, f"op=derangement, n={n}", derangement(n), f"D_{{{n}}}")
        elif kind == 6:
            n = rng.randint(0, 100)
            add(i, f"op=catalan, n={n}", comb(2 * n, n) // (n + 1), f"C_{{{n}}}")
        else:
            parts = [rng.randint(1, 40) for _ in range(rng.randint(2, 5))]
            text = ",".join(map(str, parts))
            add(i, f"op=multinomial, parts={{{', '.join(map(str, parts))}}}",
                multinomial(parts), f"\\binom {{{sum(parts)}}}{{{text}}}")
    return result
