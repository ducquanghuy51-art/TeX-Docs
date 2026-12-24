"""Oracle của Pair (fastsample). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli, rat_text, rat_val  # noqa: E402

OBJECT = "Pair"
COMMAND = "SampleSolvePair"
FIELDS = ["sum", "product", "quotient"]


def solve(a, b):
    """Trả {trường: dạng Val}; vô nghiệm thì raise Fail(<tên thông báo>)."""
    if b == 0:
        raise Fail("no-solution")
    return {"sum": rat_val(a + b), "product": rat_val(a * b), "quotient": rat_val(a / b)}


def keys(inputs):
    """Chữ của các khóa nhập, như người dùng viết."""
    return f"a = {rat_text(inputs['a'])}, b = {rat_text(inputs['b'])}"


# Ca biên: luôn chạy, trước ca ngẫu nhiên.
EDGE = [
    {"a": Fraction(0), "b": Fraction(1)},
    {"a": Fraction(1), "b": Fraction(0)},
    {"a": Fraction(-7, 3), "b": Fraction(-7, 3)},
    {"a": Fraction(10**12), "b": Fraction(1, 10**12)},
]

# Ví dụ tính tay: --self-test so solve() với chúng.
EXAMPLES = [
    ({"a": Fraction(3, 4), "b": Fraction(-2)}, {"sum": "-5/4", "product": "-3/2", "quotient": "-3/8"}),
]


def cases(rng, count):
    def number():
        return Fraction(rng.randint(-50, 50), rng.randint(1, 12))
    return EDGE + [{"a": number(), "b": number()} for _ in range(count - len(EDGE))]


if __name__ == "__main__":
    cli(sys.modules[__name__])
