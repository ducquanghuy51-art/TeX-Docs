"""Kiểm kê lệnh người dùng của các gói cũ (plan-010, thẻ R4.x-A).

Chạy: python docs/plans/plan-010/inventory.py
Ghi: docs/plans/plan-010/legacy-<gói>.md, mỗi dòng một lệnh cũ, kèm tệp, chữ ký và
cách xử lý theo luật đặt tên (mục 4 của plan-010). Chỉ đọc gói cũ, không sửa gì.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OLD = ROOT / "TeX Packages" / "TeX-Compute Packages"
PACKAGES = ["LinAlg", "Prob", "Set", "Seq", "Trig", "Stat", "Graph", "Func", "Geo"]
DECL = re.compile(r"\\(NewDocumentCommand|DeclareDocumentCommand|NewExpandableDocumentCommand"
                  r"|newcommand|renewcommand|ProvideDocumentCommand)\s*\{?\s*\\([A-Z][A-Za-z]*)\s*\}?\s*"
                  r"(\{[^{}]*\}|\[\d\])?")
# Luật theo tên, xét từ trên xuống, dừng ở luật khớp đầu tiên.
RULES = [
    (r"(Version|VersionDate|RequireVersion)$", "BỎ", "phiên bản do lõi quản lý"),
    (r"(ScopeBegin|ScopeEnd|SetupPush|SetupPop|ClearWorkspace|ValStrict)$", "LÕI", "thay bằng lệnh chung Scope, Setup, Clear, Val"),
    (r"^[A-Z][a-z]+(Setup|Val|Get|Print|Clear|Show)$", "LÕI", "lệnh chung do lõi sinh"),
    (r"(Explain|Exam|TrueFalse|ShortAnswer|Steps|Report|ProofBox|Trace)", "BỎ", "lời giải, đề thi: không còn trong thư viện"),
    (r"(Table|Matrix)$", "XÉT", "bảng: bỏ, trừ khi là phép tính (ví dụ ma trận)"),
    (r"^[A-Z][a-z]+Print", "BỎ", "trình bày dạng bảng, chữ: không còn trong thư viện"),
    (r"^[A-Z][a-z]+Draw", "N5", "giữ: Draw<Đối tượng>"),
    (r"^[A-Z][a-z]+Export", "N8", "giữ: Export<Đối tượng>"),
    (r"^[A-Z][a-z]+(Theme|Style|Legend)", "LÕI", "theme chung của lõi"),
    (r"(Assert|Clone|Copy|Loud|Quiet|Delete|Record|Field$|FormatNumber|SetLocale|SetParams|Set$|Count[A-Z][a-z]*s$)",
     "LÕI", "lệnh chung (Clear, Setup, Show) hoặc khóa chung"),
    (r"^[A-Z][a-z]+(Get|Query)|(At|Of)$", "TRƯỜNG", "thành trường của đối tượng, đọc bằng Val/Print"),
    (r"^[A-Z][a-z]+(Create|New|Define|Add|Append)", "N2", "Define<Đối tượng>; các biến thể thành khóa `form`"),
    (r"^[A-Z][a-z]+(Solve|Compute|Find|Eval|Verify|Reduce|Convert|Transform|Combine|Filter|Exclude)", "N3",
     "Solve<Đối tượng>; các biến thể thành khóa `method` hoặc `op`"),
]


def classify(name):
    for pattern, verdict, why in RULES:
        if re.search(pattern, name):
            return verdict, why
    return "TÍNH", "tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3)"


def main():
    out = Path(__file__).parent
    total = {}
    for package in PACKAGES:
        folder = OLD / f"{package}Compute"
        seen = {}
        for path in sorted(folder.rglob("*")):
            if path.suffix not in (".sty", ".tex", ".dtx") or "build" in path.parts:
                continue
            if any(part.lower() in ("test", "tests", "testfiles", "examples", "demo", "doc", "docs", "qa", "gate")
                   for part in path.relative_to(folder).parts[:-1]):
                continue
            text = path.read_text(encoding="utf-8", errors="replace")
            for match in DECL.finditer(text):
                name = match.group(2)
                if name not in seen:
                    seen[name] = (path.relative_to(folder).as_posix(), (match.group(3) or "").strip())
        lines = [f"# Lệnh của `{package}Compute` cũ ({len(seen)} lệnh)", "",
                 "Sinh bởi `inventory.py`; không sửa tay. Cột *Xử lý*: BỎ, LÕI (lệnh chung),",
                 "N5 (Draw), N8 (Export), N2, N3, TRƯỜNG, XÉT (bảng hay phép tính), TÍNH (tách Define/Solve, mục 4.3).", "",
                 "| Lệnh cũ | Tệp | Chữ ký | Xử lý | Lý do |", "| :--- | :--- | :--- | :--- | :--- |"]
        counts = {}
        for name in sorted(seen):
            source, signature = seen[name]
            verdict, why = classify(name)
            counts[verdict] = counts.get(verdict, 0) + 1
            signature = signature.replace("|", "\\|")
            lines.append(f"| `\\{name}` | `{source}` | `{signature}` | {verdict} | {why} |")
        lines += ["", "Tổng: " + ", ".join(f"{k} {v}" for k, v in sorted(counts.items()))]
        (out / f"legacy-{package.lower()}.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
        total[package] = (len(seen), counts)
    for package, (n, counts) in total.items():
        print(package, n, counts)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
