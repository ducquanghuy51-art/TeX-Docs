"""Generate reference-commands.tex (Part IV of the manual) from tools/reference_data.py and examples/mini/*.tex.

    python tools/make_reference.py --write    write reference-commands.tex
    python tools/make_reference.py --check    fail if the file is out of date

Every example in the manual is the body of a mini example; qa/qa.py compiles all of them and compares what they print
with values computed independently (qa/mini_oracle.py).  Nothing in the generated file is typed twice.
"""
from __future__ import annotations
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import reference_data as D            # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
MINI = ROOT / "examples" / "mini"
OUT = ROOT / "manuals" / "reference-commands.tex"
EXPECT = re.compile(r"^%\s*expect:\s*(\S+)\s*=\s*(\S+)(?:\s+tol=\S+)?\s*$")


def tex_text(s: str) -> str:
    """Escape a plain string (key names, values) for use inside \\texttt."""
    for a, b in (("\\", "\\textbackslash{}"), ("_", "\\_"), ("%", "\\%"), ("#", "\\#"), ("&", "\\&"), ("{", "\\{"), ("}", "\\}")):
        s = s.replace(a, b)
    return s


INLINE = re.compile(r"\\(Geo[A-Za-z]+)\{([^{}]*)\}")


def inline_fix(text: str) -> str:
    """A command written with an argument in running text (\\GeoSetup{tol=...}) must be typeset, not executed."""
    def rep(m):
        arg = m.group(2).replace("_", "\\_")
        return "\\texttt{\\textbackslash %s\\{%s\\}}" % (m.group(1), arg)
    return INLINE.sub(rep, text)


def mini_source(name: str):
    text = (MINI / (name + ".tex")).read_text(encoding="utf-8").replace("\r\n", "\n")
    body, _, rest = text.partition("% BEGIN EXPECT")
    expects = []
    for line in rest.splitlines():
        m = EXPECT.match(line)
        if m:
            expects.append((m.group(1), m.group(2)))
    lines = body.rstrip("\n").splitlines()
    title = lines[0].lstrip("% ").strip()
    code = [l for l in lines[1:]]
    return title, code, expects


LIMITS = r"""
\section{Limits and cautions}
\label{sec:limits}
Everything here was measured or read from the code; the references are to the files of the repository.

\subsection*{Accuracy}
\begin{itemize}
  \item Values are decimal floating-point numbers with 16 significant digits (\texttt{l3fp}). On the test suite (\texttt{docs/accuracy.md},
        \texttt{python qa/accuracy.py}) the median relative error against exact references is $0$, the 90th percentile $4\cdot10^{-16}$;
        the scale sweep from $10^{-9}$ to $10^{9}$ never exceeds $1.1\cdot10^{-15}$. These configurations are well conditioned:
        almost parallel lines, almost collinear points and very flat triangles lose digits in proportion to their condition number.
  \item The perimeter of an ellipse is computed with the arithmetic-geometric mean and agrees with the exact value to $10^{-15}$
        (releases before 2.2 used Ramanujan's approximation, off by up to $2.4\cdot10^{-4}$). The Fermat points
        \texttt{<T>\_fermat}, \texttt{<T>\_fermat2} had wrong weights before 2.2 and now agree with the construction by equilateral triangles.
  \item The suite has no registered known failure left; the limits of this section are limits of the method, not open bugs.
\end{itemize}

\subsection*{Tolerances and undefined values}
\begin{itemize}
  \item Tests that decide whether a configuration is degenerate (collinear, parallel, concyclic, tangent, concurrent) are
        \emph{relative}: default $10^{-9}$, \GeoSetup{tol=...} or \texttt{[tol=...]} per call; \cmd{GeoAssert...} use $10^{-7}$. Sixty-two
        absolute thresholds remain in the code (\texttt{docs/thresholds.md}, 28 of them on areas); objects far smaller than $10^{-6}$ or
        far larger than $10^{6}$ may be judged wrongly by those.
  \item A quantity that cannot be determined (parallel lines meeting, a missing object, weights summing to $0$, a tangent from a point
        inside a circle) is \texttt{nan}, with one warning; the old behaviour (silently $0$) is \GeoSetup{legacy-zero=true}.
  \item A point at infinity (the external centre of similitude of equal circles, the harmonic conjugate of a midpoint, \cmd{GeoDivideSegment} with
        ratio $1$) is stored with coordinates $10^{12}$ and a warning.
\end{itemize}

\subsection*{Writing expressions}
\begin{itemize}
  \item \cmd{GeoVal} pastes text: for $x=-0.5$, \texttt{\textbackslash GeoVal\{P.x\}\textasciicircum 2} is $-0.5^2=-0.25$. Use \cmd{GeoValP} (value in parentheses)
        inside expressions: \texttt{\textbackslash GeoValP\{P.x\}\textasciicircum 2} is $0.25$. For example, a distance written
        \texttt{sqrt(\textbackslash GeoVal\{L.a\}\textasciicircum 2+\textbackslash GeoVal\{L.b\}\textasciicircum 2)} is wrong whenever $a$ or $b$ is negative.
  \item A zero is printed \texttt{0}; the sign of a line equation $ax+by+c=0$ is not specified (print $a/c$, $b/c$ to compare lines).
\end{itemize}

\subsection*{Conventions that are easy to get wrong}
\begin{itemize}
  \item \cmd{GeoDivideSegment}: ratio $r$ means $\overrightarrow{PA}=r\overrightarrow{PB}$; $r<0$ is inside the segment.
  \item Pascal line: the hexagon is given in the order $P_1\dots P_6$ of the conic. Pappus: the hexagon $A_1B_2A_3B_1A_2B_3$; use
        \cmd{GeoPappusLine} with the semicolon form to avoid ordering it by hand.
  \item Droz-Farny line: it depends on the angle of the first perpendicular line (default $30^\circ$).
  \item Apollonius circle of two points: the ratio is $|PB|/|PA|$ by default; \key{convention}=\val{pa-pb} gives $|PA|/|PB|$.
  \item 3D projection: $x$ is the depth axis by default; \key{axes}=\val{x-horizontal} puts $x$ to the right.
\end{itemize}

\subsection*{Memory and speed}
\begin{itemize}
  \item TeX never forgets the \emph{name} of a register: creating objects with new identifiers uses the string pool for the rest of the
        run (about 190 characters per point, 460 per line); reusing an identifier does not. Loops, \cmd{GeoSweep}, \cmd{GeoOptimize} and
        \cmd{GeoLocusPlot} should use fixed identifiers (\texttt{docs/performance.md}).
  \item \cmd{GeoTriangle} builds 37 objects at once and the rest on demand; \cmd{GeoVal} of an unbuilt sub-object such as \texttt{T\_Ha}
        is \texttt{nan} until \cmd{GeoRealize}, a command that needs it, or \texttt{objects=all}.
  \item Each irrational number that \texttt{format=surd} cannot write as a surd costs about 18\,ms (\GeoSetup{surd-search=false} skips it).
\end{itemize}

\subsection*{Printing}
\begin{itemize}
  \item \texttt{format=surd} accepts a fraction within $10^{-8}$ (absolute), so values typed with 8 digits are recognised; about one
        random 12-digit decimal in 400 is therefore printed as a wrong fraction. The quadratic surd search is much stricter
        ($5\cdot10^{-12}$ relative). \texttt{format=frac} uses $10^{-12}$ and never prints a surd.
  \item Surds recognised: $c\sqrt n/d$, $(a+b\sqrt n)/d$ with $d\le12$, $|b|\sqrt n\le20$, $n$ one of $2,3,5,6,7,10,11,13,14,15,17,19,21,22,23,
        26,29,30,33,34,35,37,41$, and $\sqrt m\pm\sqrt k$ when the square of the number is of the previous form.
\end{itemize}
"""


def build() -> str:
    out = []
    out.append("% Generated by tools/make_reference.py from tools/reference_data.py and examples/mini/*.tex. Do not edit.")
    out.append("\\clearpage")
    out.append("\\phantomsection\n\\label{part:reference}")
    out.append("\\part{Complete Command Reference and Limits}")
    out.append("\\selectlanguage{english}")
    out.append("\\renewcommand{\\keyhead}{\\textbf{Key} & \\textbf{Status} & \\textbf{Meaning}}")
    out.append(
        "This part lists every command of the package that is not described in Part~II, grouped by use. For each command: the syntax, "
        "the mathematical convention, the output, and the known limits. Every example is the source of a file in "
        "\\texttt{examples/mini/}; \\texttt{python qa/qa.py run} compiles all of them and compares the printed values with values computed "
        "independently (\\texttt{qa/mini\\_oracle.py}), and \\texttt{python tools/coverage.py --check} verifies that no command is missing "
        "(\\texttt{manuals/coverage.md}). The values listed under each example are those expected results.\n"
        "\\par\\smallskip\\noindent\\textbf{Vietnamese summary / Tóm tắt:} Phần này liệt kê toàn bộ các lệnh chưa có trong Phần~II "
        "(88 lệnh): cú pháp, quy ước toán học, trường đầu ra và giới hạn đã biết; mỗi ví dụ là một tệp trong "
        "\\texttt{examples/mini/} được biên dịch và đối chiếu tự động với giá trị tính độc lập.")
    out.append(inline_fix(LIMITS.strip("\n")))
    for title, mini, intro, entries in D.GROUPS:
        out.append("\\section{%s}" % title)
        out.append(inline_fix(intro))
        for name, syntax, desc, outputs, notes in entries:
            # "GeoSolve type=tangent-points": a command and one of its modes (type=...) get one box
            head = name.split(" ", 1)
            title = "\\cmd{%s}" % head[0] + (" \\texttt{%s}" % tex_text(head[1]) if len(head) > 1 else "")
            box = ["\\begin{cmdmode}{%s}" % title, "\\begin{geosyntax}"]
            box += syntax
            box.append("\\end{geosyntax}")
            box.append(inline_fix(desc))
            if outputs:
                box.append("\\par\\smallskip\\noindent\\textbf{Output:} %s." % inline_fix(outputs))
            if notes:
                box.append("\\par\\noindent\\textbf{Notes:} %s" % inline_fix(notes))
            box.append("\\end{cmdmode}")
            out.append("\n".join(box))
        if mini:
            ttl, code, expects = mini_source(mini)
            ttl = re.sub(r"\\(Geo[A-Za-z]+)", r"\\cmd{\1}", ttl.rstrip("."))      # the title line names commands
            out.append("\\paragraph{Example \\texttt{examples/mini/%s.tex}} %s." % (tex_text(mini), ttl))
            out.append("\\begin{lstlisting}[language={[LaTeX]TeX},basicstyle=\\ttfamily\\scriptsize,breaklines=true,columns=fullflexible,"
                       "keepspaces=true,frame=single,framerule=0.3pt,rulecolor=\\color{gray!50}]")
            out.append("\n".join(code))
            out.append("\\end{lstlisting}")
            if expects:
                items = ", ".join("\\texttt{%s}=\\texttt{%s}" % (tex_text(k), tex_text(v)) for k, v in expects)
                out.append("\\par\\noindent{\\footnotesize\\textbf{Expected (independent oracle):} %s.}" % items)
    return "\n\n".join(out) + "\n"


def main():
    text = build()
    if "--check" in sys.argv:
        cur = OUT.read_text(encoding="utf-8").replace("\r\n", "\n") if OUT.exists() else ""
        if cur != text:
            print("reference-commands.tex is out of date (python tools/make_reference.py --write)")
            return 1
        print("reference-commands.tex is current")
        return 0
    OUT.write_bytes(text.encode("utf-8"))
    print("wrote", OUT.name, len(text.splitlines()), "lines")
    return 0


if __name__ == "__main__":
    sys.exit(main())
