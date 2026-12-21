"""Đối chiếu số nguyên lớn và phân số của tccore với Python (T4)."""
import math
from fractions import Fraction

OPTIONS = ""


def integer(rng):
    digits = rng.choice([1, 2, 4, 5, 9, 10, 13, 20])
    return rng.randint(-10**digits, 10**digits)


def pair(value):
    return f"{{{value.numerator}}}{{{value.denominator}}}"


def decimal(value, places):
    """Làm tròn nửa ra xa 0, bỏ số 0 thừa ở cuối."""
    scaled = math.floor(abs(value) * 10**places + Fraction(1, 2))
    if not scaled:
        return "0"
    whole, rest = divmod(scaled, 10**places)
    digits = f"{rest:0{places}d}".rstrip("0") if places else ""
    return ("-" if value < 0 else "") + str(whole) + ("." + digits if digits else "")


def cases(rng, count):
    found = []
    for _ in range(count // 2):
        a, b = integer(rng), integer(rng)
        op = rng.choice(["add", "sub", "mul", "udiv", "umod", "gcd", "cmp"])
        if op in ("udiv", "umod") and b == 0:
            b = 7
        want = {
            "add": lambda: a + b, "sub": lambda: a - b, "mul": lambda: a * b,
            "udiv": lambda: abs(a) // abs(b), "umod": lambda: abs(a) % abs(b),
            "gcd": lambda: math.gcd(a, b), "cmp": lambda: (a > b) - (a < b),
        }[op]()
        found.append((f"\\tc_bigint_{op}:nn {{{a}}}{{{b}}}", str(want)))
    for _ in range(count - count // 2):
        a = Fraction(integer(rng), abs(integer(rng)) or 1)
        b = Fraction(integer(rng), abs(integer(rng)) or 1)
        op = rng.choice(["add", "sub", "mul", "div", "cmp"])
        if op == "div" and b == 0:
            b = Fraction(-3, 7)
        if op == "cmp":
            want = str((a > b) - (a < b))
        else:
            want = pair({"add": lambda: a + b, "sub": lambda: a - b,
                         "mul": lambda: a * b, "div": lambda: a / b}[op]())
        found.append((f"\\tc_rat_{op}:nn {{{pair(a)}}}{{{pair(b)}}}", want))
    for _ in range(40):
        value = Fraction(integer(rng), abs(integer(rng)) or 1)
        places = rng.randint(0, 6)
        found.append((f"\\tc_number_round:nn {{{pair(value)}}}{{{places}}}",
                      decimal(value, places)))
        value = Fraction(rng.randint(0, 5000), rng.randint(1, 60))
        out, rest = 1, value.numerator * value.denominator
        for k in range(math.isqrt(rest), 1, -1):
            while rest % (k * k) == 0:
                out, rest = out * k, rest // (k * k)
        coefficient = Fraction(out if rest else 0, value.denominator)
        found.append((f"\\tc_surd_sqrt:n {{{pair(value)}}}",
                      pair(coefficient) + f"{{{rest or 1}}}"))
    return found + expression_cases(rng, 500, 500)


# --- biểu thức (plan-007, đợt 5.0c) ----------------------------------------
# Cây biểu thức ngẫu nhiên: ("n", văn bản) | ("v", tên) | ("neg", a) |
# (phép, a, b) với phép trong + - * / ^ | ("f", hàm, a). Cùng một cây được in
# ra thành chuỗi và tính bằng Python, nên chuỗi và giá trị luôn cùng nghĩa.

PRECEDENCE = {"+": 1, "-": 1, "*": 2, "/": 2, "neg": 3, "^": 4}


def render(node, implicit=True):
    kind = node[0]
    if kind in ("n", "v"):
        return node[1], 5
    if kind == "f":
        return f"{node[1]}({render(node[2])[0]})", 5
    if kind == "neg":
        text, prec = render(node[1])
        return "-" + (f"({text})" if prec < 3 else text), 3
    op, left, right = node
    own = PRECEDENCE[op]
    a, pa = render(left)
    b, pb = render(right)
    if op == "^":
        if pa <= own:
            a = f"({a})"
        if pb < 3 or (pb == 3 and not right[1][0] == "n"):
            b = f"({b})"
        return f"{a}^{b}", own
    if pa < own:
        a = f"({a})"
    # vế phải của phép trừ và chia chặt hơn một bậc
    if pb < own or (pb == own and op in "-/"):
        b = f"({b})"
    if op == "*" and implicit and a[-1] in ")0123456789" and b[0] in "(abcdefghijklmnopqrstuvwxyz":
        return a + b, own
    return f"{a}{op}{b}", own


def random_tree(rng, depth, leaves, functions):
    if depth == 0 or rng.random() < 0.25:
        return rng.choice(leaves)(rng)
    roll = rng.random()
    if roll < 0.12:
        return ("neg", random_tree(rng, depth - 1, leaves, functions))
    if roll < 0.25 and functions:
        return ("f", rng.choice(functions), random_tree(rng, depth - 1, leaves, functions))
    if roll < 0.37:
        return ("^", random_tree(rng, depth - 1, leaves, functions),
                ("n", str(rng.choice([2, 2, 3, 4, 0, 1]))) if rng.random() < 0.8
                else ("neg", ("n", str(rng.choice([1, 2, 3])))))
    return (rng.choice("+-*/+*"), random_tree(rng, depth - 1, leaves, functions),
            random_tree(rng, depth - 1, leaves, functions))


class Reject(Exception):
    pass


def evaluate(node, env, exact):
    kind = node[0]
    if kind == "n":
        return Fraction(node[1]) if exact else float(node[1])
    if kind == "v":
        if node[1] in env:
            return env[node[1]]
        return {"pi": math.pi, "e": math.e}[node[1]]
    if kind == "neg":
        return -evaluate(node[1], env, exact)
    if kind == "f":
        a = evaluate(node[2], env, exact)
        if exact:
            if node[1] != "abs":
                raise Reject
            return abs(a)
        if node[1] in ("ln", "log") and a < 1e-6 or node[1] == "sqrt" and a < 0 or abs(a) > 30:
            raise Reject
        if node[1] in ("tan", "cot") and abs(math.cos(a) if node[1] == "tan" else math.sin(a)) < 1e-3:
            raise Reject
        value = {"sin": math.sin, "cos": math.cos, "tan": math.tan, "cot": lambda t: 1 / math.tan(t),
                 "exp": math.exp, "abs": abs, "ln": math.log, "log": math.log10, "sqrt": math.sqrt}[node[1]](a)
    else:
        op, left, right = node
        a, b = evaluate(left, env, exact), evaluate(right, env, exact)
        try:
            if op == "+":
                value = a + b
            elif op == "-":
                value = a - b
            elif op == "*":
                value = a * b
            elif op == "/":
                value = a / b
            else:
                if b != int(b) or (a == 0 and b < 0):
                    raise Reject
                value = a ** int(b)
        except (ZeroDivisionError, OverflowError):
            raise Reject
    if not exact and (abs(value) > 1e7 or value != value):
        raise Reject
    if exact and (abs(value.numerator) > 10**40 or value.denominator > 10**40):
        raise Reject
    return value


def decimal_text(value, places=8):
    text = f"{value:.{places}f}".rstrip("0").rstrip(".")
    return "0" if text in ("", "-0") else text


def expression_cases(rng, exact_count, float_count):
    found = []
    number = lambda rng: ("n", rng.choice(["0", "1", "2", "3", "5", "7", "10", "0.5", "1.25", "2.5", "0.2"]))
    for exact in (True, False):
        leaves = [number, number, lambda rng: ("v", rng.choice("xy")), lambda rng: ("v", rng.choice("xy"))]
        functions = ["abs"] if exact else ["sin", "cos", "tan", "cot", "exp", "abs", "ln", "log", "sqrt"]
        if not exact:
            leaves.append(lambda rng: ("v", rng.choice(["pi", "e"])))
        while len([c for c in found if c[0].startswith("\\tc_expr_" + ("rat" if exact else "fp"))]) < (exact_count if exact else float_count):
            tree = random_tree(rng, rng.randint(1, 4), leaves, functions)
            if exact:
                env = {k: Fraction(rng.randint(-6, 6), rng.randint(1, 4)) for k in "xy"}
                bind = ",".join(f"{k}={v.numerator}/{v.denominator}" for k, v in env.items())
            else:
                env = {k: round(rng.uniform(-4, 4), rng.randint(0, 2)) for k in "xy"}
                bind = ",".join(f"{k}={v}" for k, v in env.items())
            text = render(tree, implicit=rng.random() < 0.6)[0]
            try:
                value = evaluate(tree, env, exact)
            except Reject:
                continue
            if exact:
                setup = f"\\tc_expr_rat:nnN {{{text}}}{{{bind}}}\\l_tmpa_tl"
                found.append((setup, "\\l_tmpa_tl", pair(value)))
            else:
                setup = f"\\tc_expr_fp:nnN {{{text}}}{{{bind}}}\\l_tmpa_tl"
                found.append((setup, "\\fp_to_decimal:n { round ( \\l_tmpa_tl , 8 ) + 0 }",
                              decimal_text(value)))
    return found
