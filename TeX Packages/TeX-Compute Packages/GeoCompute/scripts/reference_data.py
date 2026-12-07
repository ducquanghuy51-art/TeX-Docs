"""Text of the command reference (phase 9, task 9.2).  tools/make_reference.py turns it, together with the mini
examples in examples/mini/, into reference-commands.tex, which the manual includes as Part IV.

Entry: (name, [syntax lines], description incl. the mathematical convention, output fields, limits / notes).
Every example shown in the manual is the body of a mini example that qa/qa.py compiles and checks against values
computed independently (qa/mini_oracle.py), so the examples cannot go stale.
"""

GROUPS = [
    # ------------------------------------------------------------------------------------------------------------
    ("Reading values, scopes and versions", "01-values",
     "Objects live in numeric registers; these commands read them, check them or manage their lifetime. "
     "\\cmd{GeoVal}, \\cmd{GeoValP} and \\cmd{GeoPrint} are described in the sections above.",
     [
         ("GeoValCheck", ["\\GeoValCheck{<id>.<attr>}"],
          "Checks that the object and the attribute exist and prints nothing. A problem is reported with the message class "
          "chosen by \\GeoSetup{on-error=warning|error|silent}. A sub-object of a lean triangle that has not been built yet is "
          "built first. Use it before an expandable \\cmd{GeoVal}.",
          "none", "The check is not expandable: it cannot be used inside \\texttt{\\textbackslash edef}."),
         ("GeoValStrict", ["\\GeoValStrict{<id>.<attr>}"],
          "\\cmd{GeoValCheck} followed by the value, as text. A missing object or attribute is reported and the value is "
          "\\texttt{nan}.",
          "the value (text)", "Not expandable, unlike \\cmd{GeoVal}; use it while debugging."),
         ("GeoCalc", ["\\GeoCalc{<expression>}"],
          "Expandable evaluation of an \\texttt{l3fp} expression; \\cmd{GeoVal} may be used inside. The result has up to 16 "
          "significant digits; an undefined result is \\texttt{nan}; a zero is printed \\texttt{0}, never \\texttt{-0}.",
          "a number (text)",
          "Write \\cmd{GeoValP} instead of \\cmd{GeoVal} inside powers and products: \\texttt{\\textbackslash GeoVal\\{P.x\\}\\textasciicircum 2} is "
          "$-(0.5^2)$ when $P.x=-0.5$ because the sign belongs to the text."),
         ("GeoNum", ["\\GeoNum{<id>.<attr>}", "\\GeoNum{<expression>}"],
          "A number from either an object reference (same value as \\cmd{GeoVal}; the aliases \\texttt{.d}, \\texttt{.diam}, "
          "\\texttt{.diameter} mean $2r$ of a circle) or any \\texttt{l3fp} expression.",
          "a number (text)", "It is a reference when the object stores that attribute; otherwise the argument is an expression."),
         ("GeoRealize", ["\\GeoRealize{<name>, <name>, ...}"],
          "\\cmd{GeoTriangle} builds the numbers of the triangle and its classical centres at once and the remaining "
          "sub-objects (\\texttt{T\\_Ha}, circles, advanced centres) on demand. \\cmd{GeoRealize} builds named sub-objects, or all "
          "of a triangle, now.",
          "the sub-objects", "Before it, \\cmd{GeoVal} of an unbuilt sub-object is \\texttt{nan}; "
          "\\GeoSetup{triangle-objects=all} builds everything at once."),
         ("GeoClearWorkspace", ["\\GeoClearWorkspace"],
          "Forgets every object: afterwards each \\cmd{GeoVal} is \\texttt{nan} and the identifiers can be used again.",
          "none", "The TeX memory taken by the names is not released; reusing identifiers is what keeps memory flat."),
         ("GeoScopeBegin", ["\\GeoScopeBegin ... \\GeoScopeEnd", "\\begin{GeoScope} ... \\end{GeoScope}"],
          "Objects created between the two commands are forgotten at \\cmd{GeoScopeEnd}; objects created before stay. "
          "Scopes can be nested.",
          "none", "As for \\cmd{GeoClearWorkspace}, memory is not released; give loop bodies fixed identifiers."),
         ("GeoScopeEnd", ["\\GeoScopeEnd"], "Closes the innermost scope (see \\cmd{GeoScopeBegin}).", "none", ""),
         ("GeoSetupPush", ["\\GeoSetupPush ... \\GeoSetupPop"],
          "\\cmd{GeoSetupPush} saves the values that \\cmd{GeoSetup} sets (\\texttt{on-error}, \\texttt{overwrite}, \\texttt{legacy-zero}, \\texttt{tol}, \\texttt{assert-legacy}, "
          "\\texttt{snap-zero}, \\texttt{surd-search}, \\texttt{triangle-objects}, \\texttt{themes}; \\texttt{compat} is a mix of these); \\cmd{GeoSetupPop} restores the last saved set. Pairs nest, "
          "and a pop with nothing saved does nothing.", "none",
          "\\cmd{GeoSetup} is global, also inside a TeX group, so a figure that changes a setting changes the next one too: bracket the figure with these two commands "
          "(the environment \\texttt{geofigure} of \\texttt{fastgeo-draw.sty} does). The random seed and the key \\texttt{prefix} are not saved."),
         ("GeoVersionDate", ["\\GeoVersionDate"], "The release date of the package, as \\texttt{yyyy/mm/dd}; expandable. "
          "\\cmd{GeoVersion} gives the version number.", "text", ""),
         ("GeoRequireVersion", ["\\GeoRequireVersion{<major>[.<minor>[.<patch>]]}"],
          "For a package that draws with \\texttt{fastgeo} (a style package): called right after \\verb|\\RequirePackage{fastgeo}|, it gives one error when the loaded "
          "version is older than the one asked for, and nothing otherwise. Missing parts count as 0 (\\texttt{2.3} is \\texttt{2.3.0}).", "none",
          "The contract between the backend and a style package is in \\texttt{docs/api-conventions.md}, section ``Backend API''."),
     ]),
    # ------------------------------------------------------------------------------------------------------------
    ("Measurements and radical geometry", "11-measures",
     "Scalars computed from points and circles. The result is stored under \\key{id} (read it with \\cmd{GeoVal}{<id>}) "
     "or under the name given by \\key{out}.",
     [
         ("GeoDistance", ["\\GeoDistance{id=<d>, from=<A>, to=<B>}", "\\GeoDistance{id=<d>, points={<A>,<B>}}", "\\GeoDistance{<A>,<B>}"],
          "Euclidean distance $|AB|$ of two points (2D or 3D).", "\\attr{value}",
          "Without \\key{id} the distance is printed."),
         ("GeoAngle", ["\\GeoAngle{id=<a>, ray1=<A>, vertex=<O>, ray2=<B>}", "\\GeoAngle{id=<a>, of={<A>,<O>,<B>}}"],
          "The angle $\\angle AOB$ in degrees, between $0^\\circ$ and $180^\\circ$. \\key{unit} chooses the unit; "
          "\\key{directed}=true gives the signed angle, counter-clockwise from \\key{ray1} to \\key{ray2}, in $(-180^\\circ,180^\\circ]$.",
          "\\attr{value}", "The vertex is the middle point; \\key{unit}=\\val{rad} gives radians."),
         ("GeoPolygonArea", ["\\GeoPolygonArea{points={<P1>,...,<Pn>}, out=<a>}"],
          "Area of the polygon $P_1\\dots P_n$ by the shoelace formula, always $\\ge 0$.", "\\attr{value}",
          "Self-intersecting polygons give the sum of signed areas in absolute value."),
         ("GeoPolygonSignedArea", ["\\GeoPolygonSignedArea{id=<a>, points={<P1>,...,<Pn>}}"],
          "Signed shoelace area: positive when the vertices run counter-clockwise, negative otherwise.", "\\attr{value}", ""),
         ("GeoRadicalAxis", ["\\GeoRadicalAxis{id=<L>, circles={<K1>,<K2>}}", "\\GeoRadicalAxis{<L>}{<K1>,<K2>}", "\\GeoRadicalAxis{<L>}{<K1>}{<K2>}"],
          "The set of points with equal power with respect to two circles, a line perpendicular to the line of centres "
          "(\\texttt{type=radical-axis} of \\cmd{GeoLine}).", "line: \\attr{a} \\attr{b} \\attr{c}",
          "Concentric circles have no radical axis: the result is undefined (\\texttt{nan})."),
         ("GeoRadicalCenter", ["\\GeoRadicalCenter{id=<R>, circles={<K1>,<K2>,<K3>}}", "\\GeoRadicalCenter{<R>}{<K1>,<K2>,<K3>}", "\\GeoRadicalCenter{<R>}{<K1>}{<K2>}{<K3>}"],
          "The point with equal power with respect to three circles (\\texttt{type=radical-center} of \\cmd{GeoSolve}).",
          "point: \\attr{x} \\attr{y}", "Undefined when the centres are collinear."),
         ("GeoBitangents", ["\\GeoBitangents{circle1=<K1>, circle2=<K2>, external={<e1>,<e2>}, internal={<i1>,<i2>}}", "\\GeoBitangents{<K1>}{<K2>}{<e1>}{<e2>}"],
          "The common tangent lines of two circles: two external and two internal when they are disjoint. Each line is a "
          "line object.", "lines: \\attr{a} \\attr{b} \\attr{c}",
          "The external tangents pass through the external centre of similitude, the internal ones through the internal one. "
          "Fewer tangents exist when the circles touch or overlap."),
     ]),
    # ------------------------------------------------------------------------------------------------------------
    ("Tests and checks", "12-predicates",
     "\\cmd{GeoIf...} run one of two branches. \\cmd{GeoAssert...} print or store PASS or FAIL. Both compare with a "
     "\\emph{relative} tolerance (default $10^{-9}$ for \\cmd{GeoIf...}, set globally by \\GeoSetup{tol=...} or per call by "
     "[tol=...]; $10^{-7}$ for \\cmd{GeoAssert...}).",
     [
         ("GeoIfCollinear", ["\\GeoIfCollinear[tol=<t>]{A,B,C}{<then>}{<else>}"],
          "True when the sine of the angle at $A$ between $AB$ and $AC$ is below the tolerance.", "branch",
          "An undefined argument gives the \\emph{else} branch and a warning. From 2.3 every point of the list is tested (each further point with $A$ and $B$) and "
          "fewer than three points is a warning and the \\emph{else} branch, as for the \\cmd{GeoAssert...} commands; the same holds for \\cmd{GeoIfConcyclic} "
          "(four points or more), \\cmd{GeoIfConcurrent} (three lines or more), and exactly two objects for \\cmd{GeoIfParallel}, \\cmd{GeoIfPerpendicular}, \\cmd{GeoIfTangent}. "
          "\\texttt{compat=2.2} ignores the surplus objects again."),
         ("GeoIfParallel", ["\\GeoIfParallel[tol=<t>]{L1,L2}{<then>}{<else>}"], "True when two lines are parallel (or equal).", "branch", ""),
         ("GeoIfPerpendicular", ["\\GeoIfPerpendicular[tol=<t>]{L1,L2}{<then>}{<else>}"], "True when two lines are perpendicular.", "branch", ""),
         ("GeoIfConcurrent", ["\\GeoIfConcurrent[tol=<t>]{L1,L2,L3}{<then>}{<else>}"], "True when three lines pass through one point.", "branch",
          "Two equal lines and a third one count as concurrent."),
         ("GeoIfConcyclic", ["\\GeoIfConcyclic[tol=<t>]{A,B,C,D}{<then>}{<else>}"], "True when four points lie on a circle.", "branch",
          "Four collinear points are not concyclic."),
         ("GeoIfTangent", ["\\GeoIfTangent[tol=<t>]{L,K}{<then>}{<else>}"], "True when a line touches a circle (distance of the centre = radius).",
          "branch", ""),
         ("GeoAssertCollinear", ["\\GeoAssertCollinear[print=false, tol=<t>, status-out=<name>, error-out=<id>]{A,B,C,...}"],
          "Measures the same quantity as \\cmd{GeoIfCollinear} and prints \\textbf{PASS} or \\textbf{FAIL}. With "
          "\\key{status-out}=\\texttt{stA} the verdict is stored in the macro \\texttt{\\textbackslash stA}; \\key{error-out} stores the "
          "measured error as a scalar object. Three or more points: every point after the first two is tested against the line through "
          "them and the largest error is reported.", "\\texttt{PASS} / \\texttt{FAIL}, the error",
          "\\key{print}=false suppresses the printing. Fewer than three points is reported (a warning) as FAIL. "
          "Before 2.3 only the first three points were examined; \\texttt{compat=2.2} restores that."),
         ("GeoAssertConcyclic", ["\\GeoAssertConcyclic[...]{A,B,C,D,...}"], "As above for four or more points on a circle: the error is the relative difference between "
          "$|DO|$ and $R$ for the circle $(O,R)$ through $A,B,C$, the largest over all the points after the third.", "\\texttt{PASS} / \\texttt{FAIL}",
          "Fewer than four points is reported as FAIL. If $A,B,C$ are collinear the circle does not exist: the error is \\texttt{nan}, the result FAIL, with a warning; put three points that are not collinear first."),
         ("GeoAssertConcurrent", ["\\GeoAssertConcurrent[...]{L1,L2,L3,...}"], "As above for three or more concurrent lines (every line after the second against the "
          "intersection of the first two).", "\\texttt{PASS} / \\texttt{FAIL}", "Fewer than three lines is reported as FAIL."),
         ("GeoAssertOrthogonal", ["\\GeoAssertOrthogonal[...]{L1,L2}"], "As above for two perpendicular lines.", "\\texttt{PASS} / \\texttt{FAIL}",
          "Exactly two objects; any other number is reported as FAIL (before 2.3 a third object was ignored)."),
         ("GeoAssertTangent", ["\\GeoAssertTangent[...]{L,K}"], "As above for a line tangent to a circle.", "\\texttt{PASS} / \\texttt{FAIL}",
          "Exactly two objects; any other number is reported as FAIL."),
         ("GeoAssertParallel", ["\\GeoAssertParallel[...]{L1,L2}"], "Two lines (or two planes) with the same direction; equal lines pass. Error: $|\\vec u\\times\\vec v|/(|\\vec u||\\vec v|)$.", "\\texttt{PASS} / \\texttt{FAIL}", "Exactly two objects of the same kind."),
         ("GeoAssertMidpoint", ["\\GeoAssertMidpoint[...]{M,A,B}"], "$M$ is the midpoint of $AB$. Error: $|M-(A+B)/2|$ divided by the longest of $|AB|$, $|MA|$, $|MB|$ (0 if the three points coincide).", "\\texttt{PASS} / \\texttt{FAIL}", "Exactly three points."),
         ("GeoAssertEqualDistances", ["\\GeoAssertEqualDistances[...]{A,B,C,D,...}"], "$|AB|=|CD|=\\dots$ for an even number of points taken in pairs. Error: the largest $|d_i-d_1|/\\max(d_i,d_1)$.", "\\texttt{PASS} / \\texttt{FAIL}", "At least four points, an even number; any other count is reported as FAIL."),
         ("GeoAssertBisector", ["\\GeoAssertBisector[...]{P,A,B,C}"], "The line $AP$ bisects the angle $BAC$. Error: $|\\angle BAP-\\angle PAC|/\\pi$, so the external bisector gives $1/2$.", "\\texttt{PASS} / \\texttt{FAIL}", "The opposite ray of the bisector also passes. A zero arm gives \\texttt{nan}, FAIL and a warning."),
         ("GeoAssertSupplementary", ["\\GeoAssertSupplementary[...]{A,B,C,D,E,F}"], "$\\angle ABC+\\angle DEF=180^\\circ$. Error: $|\\angle ABC+\\angle DEF-\\pi|/\\pi$.", "\\texttt{PASS} / \\texttt{FAIL}", "Exactly six points; the vertices are the second and the fifth."),
         ("GeoAssertPower", ["\\GeoAssertPower[...]{P,K,value}"], "The power of $P$ with respect to the circle $K$ equals the number \\texttt{value}. Error: $|\\mathrm{pow}-v|/\\max(|\\mathrm{pow}|,|v|,r^2)$.", "\\texttt{PASS} / \\texttt{FAIL}", "Plane circles."),
         ("GeoAssertEqualPower", ["\\GeoAssertEqualPower[...]{P,K,Q,L}"], "The power of $P$ with respect to $K$ equals the power of $Q$ with respect to $L$.", "\\texttt{PASS} / \\texttt{FAIL}", "Plane circles."),
         ("GeoAssertBetween", ["\\GeoAssertBetween[...]{A,M,B}"], "$M$ lies on the segment $AB$. Error: $\\max(|AM\\times AB|/|AB|^2,\\,-t,\\,t-1,\\,0)$ with $t=AM\\cdot AB/|AB|^2$ (vectors).", "\\texttt{PASS} / \\texttt{FAIL}", "If $A=B$ the error is 0 when $M=A$ and 1 otherwise."),
         ("GeoIfInside", ["\\GeoIfInside[tol=<t>, strict=true|false]{<P>,<A>,<B>,<C>}{<then>}{<else>}", "\\GeoIfInside[tol=<t>, strict=true|false]{<P>}{<A>,<B>,<C>}{<then>}{<else>}"],
          "True when $P$ is inside the triangle $ABC$ (the boundary counts unless \\key{strict}=true): the barycentric coordinates of $P$ are all "
          "$\\ge -tol$ ($>tol$ if strict).", "branch", "A flat triangle gives the \\emph{else} branch and a warning."),
         ("GeoIfDefined", ["\\GeoIfDefined{<id>}{<then>}{<else>}", "\\GeoIfDefined{<id>.<attr>}{<then>}{<else>}"],
          "True when the object exists and the numbers that define it are finite (not \\texttt{nan}, not infinite); with \\texttt{<id>.<attr>}, when that attribute exists and is finite. "
          "It \\emph{never warns}: it is the test to make before a number is written into a \\verb|\\draw|, where \\texttt{nan} is the hard error \\texttt{Unknown function nan}. "
          "The defining numbers are: a number \\texttt{value}; a circle or sphere \\texttt{cx, cy, cz, r}; a plane \\texttt{a, b, c, d}; a 2D line and a triangle \\texttt{a, b, c}; "
          "a 3D line \\texttt{x0, y0, z0, ux, uy, uz}; a point \\texttt{x, y, z}; any other object only has to exist.", "branch",
          "A sub-object of a lean triangle that is not built yet is built when asked for. The stable attributes of each kind: \\texttt{docs/api-conventions.md}."),
         ("GeoAssertInside", ["\\GeoAssertInside[...]{P,A,B,C}"],
          "$P$ is inside (or on) the triangle $ABC$. Error: $\\max(0,-\\min\\lambda_i)$ for the barycentric coordinates $\\lambda_i$.",
          "\\texttt{PASS} / \\texttt{FAIL}", "Exactly four points."),
     ]),
    # ------------------------------------------------------------------------------------------------------------
    ("Points of a triangle", "02-triangle-points",
     "The triangle is a \\cmd{GeoTriangle} object (\\key{in}=\\texttt{T}); $a=|BC|$, $b=|CA|$, $c=|AB|$, $s=(a+b+c)/2$. "
     "Barycentric coordinates $(u:v:w)$ mean the point $(uA+vB+wC)/(u+v+w)$.",
     [
         ("GeoGergonnePoint", ["\\GeoGergonnePoint{id=<G>, in=<T>}"],
          "The Gergonne point: the cevians to the touch points of the incircle meet there; barycentric "
          "$(1/(s-a):1/(s-b):1/(s-c))$. Same as \\GeoPoint{type=gergonne}.", "point: \\attr{x} \\attr{y}", ""),
         ("GeoNagelPoint", ["\\GeoNagelPoint{id=<N>, in=<T>}"],
          "The Nagel point: the cevians to the touch points of the excircles; barycentric $(s-a:s-b:s-c)$.", "point: \\attr{x} \\attr{y}", ""),
         ("GeoSchifflerPoint", ["\\GeoSchifflerPoint{id=<S>, in=<T>}"],
          "The Schiffler point: the common point of the Euler lines of $ABC$, $IBC$, $ICA$, $IAB$ ($I$ the incentre).",
          "point: \\attr{x} \\attr{y}", ""),
         ("GeoPointBarycentric", ["\\GeoPointBarycentric{id=<P>, in={<A>,<B>,<C>}, barycentric={<u>,<v>,<w>}}"],
          "The point $(uA+vB+wC)/(u+v+w)$ (\\texttt{type=barycentric}); \\key{weights} is accepted for \\key{barycentric}.",
          "point: \\attr{x} \\attr{y}", "Exactly three weights are needed; with $u+v+w=0$ the point is undefined."),
         ("GeoPointTrilinear", ["\\GeoPointTrilinear{id=<P>, in={<A>,<B>,<C>}, trilinear={<x>,<y>,<z>}}"],
          "Trilinear coordinates $x:y:z$, that is barycentric $ax:by:cz$.", "point: \\attr{x} \\attr{y}", ""),
         ("GeoToBarycentric", ["\\GeoToBarycentric{point=<P>, triangle={<A>,<B>,<C>}, out={<u>,<v>,<w>}}"],
          "The normalised barycentric coordinates of a point ($u+v+w=1$), stored as three scalars.",
          "scalars \\texttt{u}, \\texttt{v}, \\texttt{w}", "Undefined for a degenerate triangle."),
     ]),
    # ------------------------------------------------------------------------------------------------------------
    ("Circles and points tied to a triangle and a point", "03-triangle-circles",
     "$P$ is a point of the plane (not on a side line); $A_1,B_1,C_1$ are the feet of the cevians $AP$, $BP$, $CP$.",
     [
         ("GeoTerquemCircle", ["\\GeoTerquemCircle{id=<K>, in=<T>, point=<P>}"],
          "The circle through $A_1,B_1,C_1$ (the circumcircle of the cevian triangle).", "circle: \\attr{cx} \\attr{cy} \\attr{r}", ""),
         ("GeoTerquemPoint", ["\\GeoTerquemPoint{id=<Q>, in=<T>, point=<P>}"],
          "Terquem's point: the circle meets each side again at $A_2,B_2,C_2$; the cevians $AA_2$, $BB_2$, $CC_2$ are concurrent at $Q$.",
          "point: \\attr{x} \\attr{y}", "\\cmd{GeoTerquemPoints} is the same command under a plural name."),
         ("GeoTerquemPoints", ["\\GeoTerquemPoints{id=<Q>, in=<T>, point=<P>}"], "Synonym of \\cmd{GeoTerquemPoint}.", "point: \\attr{x} \\attr{y}", ""),
         ("GeoHaggeCircle", ["\\GeoHaggeCircle{id=<K>, in=<T>, point=<P>}"],
          "The Hagge circle of $P$: the lines $AP$, $BP$, $CP$ meet the circumcircle again at $A',B',C'$; the circle passes through "
          "their reflections in $BC$, $CA$, $AB$.", "circle: \\attr{cx} \\attr{cy} \\attr{r}", ""),
         ("GeoExMixtilinearCircle", ["\\GeoExMixtilinearCircle{id=<K>, in=<T>, vertex=<A|B|C>}"],
          "The circle tangent to the lines $AB$ and $AC$ and externally tangent to the circumcircle (default vertex $A$); its "
          "centre is on the bisector of $A$.", "circle: \\attr{cx} \\attr{cy} \\attr{r}", ""),
         ("GeoOrthopole", ["\\GeoOrthopole{id=<O>, in=<T>, line=<L>}"],
          "The orthopole of a line $L$: project $A,B,C$ on $L$; the perpendiculars from the projections to $BC$, $CA$, $AB$ "
          "meet at the orthopole.", "point: \\attr{x} \\attr{y}", ""),
     ]),
    # ------------------------------------------------------------------------------------------------------------
    ("Lines of a triangle", "04-triangle-lines",
     "A line object stores $ax+by+c=0$ with $a^2+b^2=1$; the sign of $(a,b,c)$ is not specified, so the examples print $a/c$ and "
     "$b/c$.",
     [
         ("GeoLemoineAxis", ["\\GeoLemoineAxis{id=<L>, in=<T>}"],
          "The Lemoine (Lester) axis: it contains the points where the tangent to the circumcircle at a vertex meets the opposite "
          "side line.", "line: \\attr{a} \\attr{b} \\attr{c}", "For an isosceles triangle ($AB=AC$) the tangent at $A$ is parallel to $BC$ and the axis is parallel to $BC$."),
         ("GeoDrozFarnyLine", ["\\GeoDrozFarnyLine{id=<L>, in=<T>, angle=<deg>}"],
          "Two perpendicular lines through the orthocentre $H$ (the first at the angle \\key{angle}, default $30^\\circ$; "
          "\\key{line}=\\texttt{<L0>} takes the direction of an existing line) cut each side line; the three midpoints of the cut "
          "segments are collinear, on the Droz-Farny line.", "line: \\attr{a} \\attr{b} \\attr{c}",
          "The line depends on the chosen angle."),
         ("GeoSimsonLine", ["\\GeoSimsonLine{id=<L>, point=<P>, in=<T>}"],
          "The line through the feet of the perpendiculars from $P$ to the three side lines; they are collinear exactly when "
          "$P$ is on the circumcircle.", "line: \\attr{a} \\attr{b} \\attr{c}",
          "For a point off the circumcircle the three feet are not collinear and the returned line is not meaningful."),
         ("GeoSteinerLine", ["\\GeoSteinerLine{id=<L>, point=<P>, in=<T>}"],
          "The line through the reflections of $P$ in the three side lines; for $P$ on the circumcircle it passes through the "
          "orthocentre, parallel to the Simson line.", "line: \\attr{a} \\attr{b} \\attr{c}", ""),
     ]),
    # ------------------------------------------------------------------------------------------------------------
    ("Lines of classical theorems", "05-line-theorems",
     "Wrappers of \\cmd{GeoLine} with a fixed \\key{type}.",
     [
         ("GeoNewtonLine", ["\\GeoNewtonLine{id=<L>, through={<A>,<B>,<C>,<D>}}"],
          "Newton-Gauss line of the quadrilateral $ABCD$: through the midpoints of the diagonals $AC$ and $BD$ (the midpoint "
          "of the third diagonal lies on it). Four lines instead of four points are accepted too; a mixture is rejected.",
          "line: \\attr{a} \\attr{b} \\attr{c}", ""),
         ("GeoPascalLine", ["\\GeoPascalLine{id=<L>, through={<P1>,...,<P6>}, intersections={<X>,<Y>,<Z>}}"],
          "Pascal line of the hexagon $P_1\\dots P_6$ (in this order, on a conic): $X=P_1P_2\\cap P_4P_5$, "
          "$Y=P_2P_3\\cap P_5P_6$, $Z=P_3P_4\\cap P_6P_1$ are collinear. \\key{intersections} names them.",
          "line, and the three points", "The order of the six points matters; opposite parallel sides give a point at infinity "
          "(undefined)."),
         ("GeoPappusLine", ["\\GeoPappusLine[<keys>]{A1,A2,A3 ; B1,B2,B3}", "\\GeoPappusLine{id=<L>, through={<six points>}}"],
          "Pappus line of $A_1,A_2,A_3$ on one line and $B_1,B_2,B_3$ on another: $A_1B_2\\cap A_2B_1$, $A_2B_3\\cap A_3B_2$, "
          "$A_1B_3\\cap A_3B_1$ are collinear. It is the Pascal line of the hexagon $A_1B_2A_3B_1A_2B_3$, which the first form puts "
          "in order.", "line", ""),
         ("GeoDesarguesAxis", ["\\GeoDesarguesAxis{id=<L>, through={<T1>,<T2>}}"],
          "For two triangles in perspective, the line containing the intersections of corresponding sides.",
          "line: \\attr{a} \\attr{b} \\attr{c}", "The arguments are \\cmd{GeoTriangle} objects."),
         ("GeoMongeLine", ["\\GeoMongeLine{id=<L>, circles={<K1>,<K2>,<K3>}}"],
          "The line through the three external centres of similitude of three circles.", "line: \\attr{a} \\attr{b} \\attr{c}",
          "Circles of equal radius have an external centre at infinity: a warning, and a point with coordinates $10^{12}$."),
         ("GeoMiquelPoint", ["\\GeoMiquelPoint{id=<M>, of={<L1>,<L2>,<L3>,<L4>}}"],
          "The Miquel point of four lines in general position: the common point of the circumcircles of the four triangles they form.",
          "point: \\attr{x} \\attr{y}", "Same as \\GeoPoint{type=miquel}."),
     ]),
    # ------------------------------------------------------------------------------------------------------------
    ("Maps of the plane", "06-maps",
     "Wrappers of \\cmd{GeoPoint} and \\cmd{GeoSolve}: each makes a new point from an old one.",
     [
         ("GeoTranslation", ["\\GeoTranslation{id=<P'>, point=<P>, vector={<dx>,<dy>}}", "\\GeoTranslation{id=<L'>, line=<L>, vector={<dx>,<dy>}}",
          "\\GeoTranslation{id=<K'>, circle=<K>, vector={<dx>,<dy>}}"],
          "$P'=P+\\vec v$; \\key{vector} may also be a vector object. From 2.3 the object may also be a line or a circle of the plane "
          "(\\key{line}, \\key{circle}, or \\key{object} for either): the image of a line passes through the images of two of its points, "
          "the image of a circle has the image of its centre as centre and the same radius. This holds for every command of this group except "
          "\\cmd{GeoInversion}.", "point, line or circle", "A line or circle needs \\key{id}; objects of space give a warning and no image."),
         ("GeoHomothety", ["\\GeoHomothety{id=<P'>, center=<O>, point=<P>, ratio=<k>}", "\\GeoHomothety{id=<K'>, center=<O>, circle=<K>, ratio=<k>}"],
          "$P'=O+k(P-O)$; a circle of radius $r$ becomes a circle of radius $|k|r$.", "point, line or circle", "A ratio $0$ maps a line to a point: a warning."),
         ("GeoPointReflection", ["\\GeoPointReflection{id=<P'>, point=<P>, across=<L>}", "\\GeoPointReflection{id=<K'>, circle=<K>, across=<L>}"],
          "The mirror image of $P$ in a point, a line (2D or 3D) or a plane (\\texttt{type=reflection}); of a line or circle of the plane in a point or a line.",
          "point, line or circle", ""),
         ("GeoReflection", ["\\GeoReflection{id=<P'>, point=<P>, across=<L>}"], "Synonym of \\cmd{GeoPointReflection} (added in 2.3, because the mirror need not be a point).", "point, line or circle", ""),
         ("GeoPointReflect", ["\\GeoPointReflect{<P'>}{<P>}{<L>}"], "Positional form of \\cmd{GeoPointReflection}.", "point", ""),
         ("GeoRotation", ["\\GeoRotation{id=<P'>, point=<P>, center=<O>, angle=<deg>}", "\\GeoRotation{id=<K'>, circle=<K>, center=<O>, angle=<deg>}"],
          "Rotation by an angle in degrees about $O$ (the origin when \\key{center} is missing), counterclockwise; added in 2.3 as a command (it was \\texttt{type=rotation} of \\cmd{GeoPoint}). "
          "The 3D form with \\key{axis} is that of \\cmd{GeoPoint}.", "point, line or circle", ""),
         ("GeoGlideReflection", ["\\GeoGlideReflection{id=<P'>, point=<P>, across=<L>, vector={<dx>,<dy>}}", "\\GeoGlideReflection{id=<K'>, circle=<K>, across=<L>, vector={<dx>,<dy>}}"],
          "Reflect in the line $L$, then translate by the component of the vector along $L$.", "point, line or circle", ""),
         ("GeoSpiralCenter", ["\\GeoSpiralCenter{id=<S>, segment1={<A>,<B>}, segment2={<C>,<D>}}"],
          "The centre of the direct similitude (rotation and scaling) that maps $A\\to C$ and $B\\to D$.", "point",
          "Undefined when $\\vec{AB}=\\vec{CD}$ (a translation)."),
         ("GeoSimilarityCenter", ["\\GeoSimilarityCenter{id=<S>, segment1={<A>,<B>}, segment2={<C>,<D>}}"], "Synonym of \\cmd{GeoSpiralCenter}.", "point", ""),
         ("GeoHomothetyCenter", ["\\GeoHomothetyCenter{id=<X>, of={<K1>,<K2>}, branch=external|internal}"],
          "The centre of similitude of two circles: external (default) $(r_2O_1-r_1O_2)/(r_2-r_1)$, internal $(r_2O_1+r_1O_2)/(r_1+r_2)$.",
          "point", "Equal radii have no external centre: a warning, and a point with coordinates $10^{12}$."),
         ("GeoHomotheticCenter", ["\\GeoHomotheticCenter{id=<X>, of={<K1>,<K2>}, branch=external|internal}"], "Synonym of \\cmd{GeoHomothetyCenter}.", "point", ""),
         ("GeoInversion", ["\\GeoInversion{id=<P'>, point=<P>, circle=<K>}", "\\GeoInversion{id=<X'>, line=<L>, circle=<K>}",
          "\\GeoInversion{id=<X'>, object=<K1>, circle=<K>}"],
          "Inversion in the circle $(O,r)$: $P'$ on the ray $OP$ with $|OP|\\,|OP'|=r^2$. From 2.3 also a line or circle of the plane (a circle to invert is "
          "\\key{object}, since \\key{circle} is the circle of inversion): a line not through $O$ becomes a circle through $O$, a line through $O$ is its own image, "
          "a circle through $O$ becomes a line, any other circle becomes a circle. \\key{result} and \\key{point-out} are other names of \\key{id}.",
          "point, line or circle", "The centre has no image (undefined)."),
     ]),
    # ------------------------------------------------------------------------------------------------------------
    ("Poles and polars, power, harmonic division", "07-poles-ratios",
     "Circle $(O,r)$; the polar of $P=(x_0,y_0)$ (with $O$ the origin) is $x_0x+y_0y=r^2$.",
     [
         ("GeoPolarLine", ["\\GeoPolarLine{id=<L>, circle=<K>, point=<P>}"], "The polar of a point with respect to a circle.", "line", "The centre has no polar."),
         ("GeoPolePoint", ["\\GeoPolePoint{id=<P>, circle=<K>, line=<L>}"], "The pole of a line with respect to a circle (inverse of the polar).", "point",
          "A line through the centre has no pole."),
         ("GeoPower", ["\\GeoPower{id=<p>, point=<P>, circle=<K>}"], "The power $|PO|^2-r^2$ of a point (negative inside the circle). \\key{out} and \\key{result} are other names of \\key{id}.", "scalar", ""),
         ("GeoTangentLength", ["\\GeoTangentLength{id=<t>, point=<P>, circle=<K>}"],
          "The length $\\sqrt{|PO|^2-r^2}$ of a tangent from $P$.", "scalar", "Undefined (\\texttt{nan}) for a point inside the circle."),
         ("GeoHarmonicConjugate", ["\\GeoHarmonicConjugate{id=<D>, of={<A>,<B>}, point=<C>}"],
          "The harmonic conjugate $D$ of $C$ with respect to $A,B$ (all collinear): the cross ratio $(A,B;C,D)=-1$.", "point",
          "If $C$ is the midpoint of $AB$ the conjugate is at infinity: a warning and a very large point."),
         ("GeoHarmonicPoint", ["\\GeoHarmonicPoint{...}"], "Synonym of \\cmd{GeoHarmonicConjugate}.", "point", ""),
         ("GeoDivideSegment", ["\\GeoDivideSegment{id=<P>, of={<A>,<B>}, ratio=<r>}"],
          "The point $P$ with $\\overrightarrow{PA}=r\\,\\overrightarrow{PB}$, that is $P=(A-rB)/(1-r)$: $r<0$ puts $P$ inside the "
          "segment ($r=-3$: at $3/4$ from $A$), $r>0$ outside.", "point", "$r=1$ is the point at infinity: a warning, and a point with coordinates $10^{12}$."),
     ]),
    # ------------------------------------------------------------------------------------------------------------
    ("Construction shortcuts, conics and vectors", "08-constructions",
     "Older positional wrappers, kept because documents use them; each equals a \\cmd{GeoPoint} or \\cmd{GeoLine} call with keys.",
     [
         ("GeoMidpoint", ["\\GeoMidpoint{<M>}{<A>}{<B>}", "\\GeoMidpoint{id=<M>, points={<A>,<B>}}", "\\GeoMidpoint[points={<A>,<B>}]{id=<M>}"],
          "The midpoint of $AB$ (\\texttt{type=midpoint} of \\cmd{GeoPoint}), with positional arguments or with keys.", "point", ""),
         ("GeoOrthocenter", ["\\GeoOrthocenter{<H>}{<A>}{<B>}{<C>}", "\\GeoOrthocenter{id=<H>, of={<A>,<B>,<C>}}"],
          "The orthocentre of $ABC$.", "point", "From 2.3 every command of this group also takes keys; the first argument containing an \\texttt{=} selects them."),
         ("GeoCircumcenterFromPoints", ["\\GeoCircumcenterFromPoints{<O>}[<R>]{<A>}{<B>}{<C>}",
          "\\GeoCircumcenterFromPoints{id=<O>, of={<A>,<B>,<C>}, radius=<R>}"], "The circumcentre of $ABC$; the optional "
          "argument (key \\key{radius}) names the circumradius.", "point", "Collinear points are undefined."),
         ("GeoPerpendicularLineFromPoints", ["\\GeoPerpendicularLineFromPoints{<L>}{<P>}{<A>}{<B>}",
          "\\GeoPerpendicularLineFromPoints{id=<L>, through=<P>, perpendicular-to={<A>,<B>}}"],
          "The line through $P$ perpendicular to $AB$.", "line", ""),
         ("GeoAngleBisector", ["\\GeoAngleBisector{<L>}[<D>]{<A>}{<B>}{<C>}", "\\GeoAngleBisector{id=<L>, vertex=<A>, between={<B>,<C>}, foot=<D>}"],
          "The internal bisector of the angle $BAC$ (the vertex is the first point in the positional form; the key \\key{foot} names its "
          "intersection $D$ with $BC$).", "line", ""),
         ("GeoAngleBisectorEx", ["\\GeoAngleBisectorEx{<L>}[<D>]{<A>}{<B>}{<C>}", "\\GeoAngleBisectorEx{id=<L>, vertex=<A>, between={<B>,<C>}, foot=<D>}"],
          "The external bisector at $A$ (perpendicular to the internal one; parallel to $BC$ when $AB=AC$).", "line", ""),
         ("GeoIncenterAndContacts", ["\\GeoIncenterAndContacts{<I>}{<Ta>}{<Tb>}{<Tc>}[<r>]{<A>}{<B>}{<C>}",
          "\\GeoIncenterAndContacts{id=<I>, of={<A>,<B>,<C>}, contacts={<Ta>,<Tb>,<Tc>}, radius=<r>}"],
          "The incentre and the touch points of the incircle on $BC$, $CA$, $AB$: $|BT_a|=s-b$, $|AT_c|=s-a$. Without \\key{contacts} the touch points "
          "are called \\texttt{<id>\\_a}, \\texttt{<id>\\_b}, \\texttt{<id>\\_c}.", "points", ""),
     ]),
    # ------------------------------------------------------------------------------------------------------------
    ("More constructions: tangents, arcs, segments, mirrors, bisectors", "15-constructions-more",
     "Modes added to \\cmd{GeoSolve} (\\key{type}) and \\cmd{GeoPoint} for figures such as those of the IMO. Plane objects only. A quantity "
     "that does not exist (a point inside the circle has no tangent, parallel lines have no intersection) is \\texttt{nan} with one "
     "warning. No test uses an absolute threshold: all are relative to the size of the figure.",
     [
         ("GeoSolve type=tangent-points", ["\\GeoSolve{type=tangent-points, point=<P>, circle=<K>, points-out={<T1>,<T2>}, lines-out={<t1>,<t2>}}"],
          "The points of contact $T_1,T_2$ of the tangents from $P$ to the circle $K$, and the tangent lines. $T_1$ is the one reached by turning "
          "counterclockwise from the ray $CP$ ($C$ the centre).", "points, lines",
          "On the circle both points are $P$. Inside the circle, or with radius 0, everything is \\texttt{nan}."),
         ("GeoSolve type=arc-midpoint", ["\\GeoSolve{type=arc-midpoint, circle=<K>, from=<A>, to=<B>, ref-point=<C>, point-out=<M>}",
                                         "\\GeoSolve{type=arc-midpoint, circle=<K>, from=<A>, to=<B>, which=1|2, point-out=<M>}"],
          "The midpoint of the arc $AB$ that does \\emph{not} contain $C$. Without \\key{ref-point}, \\key{which}=1 (default) is the arc on the "
          "left of the direction $A\\to B$, 2 the one on the right.", "point",
          "$A$ and $B$ should be on the circle (not checked). $C$ on the line $AB$, or $A=B$: \\texttt{nan}. The perpendicular bisector of a "
          "chord meets the circle in the midpoints of the two arcs, so this also gives that intersection."),
         ("GeoSolve type=segment-segment-intersect", ["\\GeoSolve{type=segment-segment-intersect, segment1={<A>,<B>}, segment2={<C>,<D>}, domain=segment|ray|line, point-out=<X>}"],
          "The intersection of two segments. \\key{domain}=ray lets each segment extend from its first point through its second one without limit; "
          "\\key{domain}=line makes them lines.", "point",
          "Default \\key{domain}=segment. Parallel segments, or an intersection outside the domain, are \\texttt{nan} with a warning. "
          "Touching at an end point counts (relative tolerance $10^{-12}$ in the parameter)."),
         ("GeoSolve type=segment-circle-intersect", ["\\GeoSolve{type=segment-circle-intersect, segment1={<A>,<B>}, circle=<K>, domain=segment|ray|line, points-out={<X1>,<X2>}}",
                                                      "\\GeoSolve{type=segment-circle-intersect, ..., point-out=<X>, which=1|2}"],
          "The points of the segment (ray, line) $AB$ on the circle, the one nearer to $A$ first.", "points",
          "A point outside the domain is \\texttt{nan} (no warning unless there is no intersection at all). A tangent line gives the same point twice."),
         ("GeoSolve type=reflect (line)", ["\\GeoSolve{type=reflect, line=<L>, across=<M>, line-out=<L'>}"],
          "The image $L'$ of the line $L$ in the mirror line $M$ (the point version is \\texttt{point=}...).", "line",
          "$L'=L$ if $L=M$ or $L\\perp M$; $L'\\parallel L$ if $L\\parallel M$."),
         ("GeoSolve type=parallel-tangents", ["\\GeoSolve{type=parallel-tangents, line=<L>, circle=<K>, lines-out={<t1>,<t2>}}"],
          "The two tangents of the circle $K$ parallel to the line $L$; $t_1$ touches on the side of the normal $(a,b)$ of $L$.", "lines", ""),
         ("GeoSolve type=isogonal-line", ["\\GeoSolve{type=isogonal-line, line=<L>, points={<A>,<B>,<C>}, line-out=<L'>}"],
          "The reflection of the direction of $L$ in the bisector of the angle $BAC$, as a line through $A$.", "line",
          "Only the direction of $L$ is used. An arm of length 0 is \\texttt{nan}."),
         ("GeoSolve type=angle-copy", ["\\GeoSolve{type=angle-copy, between={<X>,<Y>,<Z>}, vertex=<V>, point=<P>, point-out=<Q>}"],
          "$P$ turned about $V$ by the \\emph{signed} angle from $YX$ to $YZ$ (counterclockwise positive).", "point", "An arm of length 0 is \\texttt{nan}."),
         ("GeoSolve type=line-bisector", ["\\GeoSolve{type=line-bisector, lines={<L1>,<L2>}, which=1|2, line-out=<B>}"],
          "The bisectors $(\\hat n_1\\pm\\hat n_2)\\cdot x+(c_1/|n_1|\\pm c_2/|n_2|)=0$ of two lines in unit-normal form: \\key{which}=1 the sum, 2 the "
          "difference.", "line",
          "Parallel lines have one bisector (half way between them): the other choice is \\texttt{nan} with a warning. Which of 1 and 2 is the "
          "bisector of the acute angle depends on the orientation of the two lines."),
         ("GeoPoint type=parallelogram", ["\\GeoPoint{id=<D>, type=parallelogram, of={<A>,<B>,<C>}}"],
          "The fourth vertex $D=A+C-B$ of the parallelogram $ABCD$ (2D or 3D).", "point", "Collinear $A,B,C$ give a flat parallelogram without a warning."),
         ("GeoPoint type=tangent-contact", ["\\GeoPoint{id=<T>, type=tangent-contact, of={<K1>,<K2>}}"],
          "The point where two tangent circles touch, outside or inside. The distance of the centres must equal $r_1+r_2$ or $|r_1-r_2|$ within "
          "the relative tolerance of \\GeoSetup{tol=...}.", "point", "Circles that do not touch, or concentric ones, give \\texttt{nan} and a warning."),
     ]),
    # ------------------------------------------------------------------------------------------------------------
    ("Drawing helpers", "09-drawing",
     "They write TikZ code, so they belong inside a \\texttt{tikzpicture} after \\cmd{GeoExportTikZ}. The test only checks that "
     "the example compiles without a message; the picture is part of the golden regression of the repository.",
     [
         ("GeoActivateLayers", ["\\GeoActivateLayers"], "Declares the TikZ layers \\texttt{geo-fill}, \\texttt{geo-grid}, \\texttt{main}, "
          "\\texttt{geo-main}, \\texttt{geo-nodes}.", "none", "Needs TikZ."),
         ("GeoActivatePrintStyles", ["\\GeoActivatePrintStyles"], "Calls \\cmd{GeoActivateLayers} and defines the TikZ styles "
          "\\texttt{geo primary}, ... for black-and-white printing.", "none", ""),
         ("GeoAutoClip", ["\\GeoAutoClip[padding=<p>, padding-x=<px>, padding-y=<py>]{<id>,<id>,...}", "\\GeoAutoClip[focus={...}, draw=true]"],
          "Clips the picture to the bounding box of the listed points, circles and triangles plus a padding (default 1). "
          "Without a list the clip is $[-6,6]^2$.", "a \\texttt{\\textbackslash clip}", "Before phase 9 the [keys] were ignored and a call without a list did not terminate."),
         ("GeoAutoLabel", ["\\GeoAutoLabel[distance=<d>, leader=true, avoid={<lines>}]{<A>,<B>,...}"],
          "Puts a node with the name of each point, pushed away from the centroid of the points, from the avoided lines and circles.",
          "TikZ nodes", ""),
         ("GeoDrawLine", ["\\GeoDrawLine[overshoot=<d>, style=<tikz>]{<A>,<B>}"], "Draws the line $AB$, extended by \\key{overshoot} beyond $A$ and $B$.", "a path", ""),
         ("GeoMarkRightAngle", ["\\GeoMarkRightAngle[size=<s>, style=<tikz>, fill=<colour>]{<A>,<B>,<C>}"],
          "A small square at $B$ for the angle $ABC$.", "a path", ""),
         ("GeoMarkAngle", ["\\GeoMarkAngle[radius=<r>, arcs=<n>, label=<text>, style=<tikz>]{<B>,<A>,<C>}"],
          "One or more arcs at the vertex $A$ between $AB$ and $AC$ (middle point is the vertex), with an optional label.", "a path", ""),
         ("GeoMarkEqualSegments", ["\\GeoMarkEqualSegments[ticks=<n>, size=<s>]{<A>,<B>,<C>,<D>,...}"],
          "\\key{ticks} small strokes on the middle of each segment: the points are taken in pairs ($AB$, $CD$, ...).", "paths", ""),
     ]),
    # ------------------------------------------------------------------------------------------------------------
    ("Figure layout: strokes, layers and the scale of a figure", "16-figure-layout",
     "How to lay out a figure with several circles and lines so that it prints legibly in black and white and fits the page. "
     "\\cmd{GeoActivatePrintStyles} (which calls \\cmd{GeoActivateLayers}) defines four \\emph{stroke families} that differ by line width "
     "\\emph{and} dash pattern, so that they stay distinguishable without colour: "
     "\\texttt{geo primary} (1.0\\,pt, solid), \\texttt{geo secondary} (0.7\\,pt, dashed), \\texttt{geo auxiliary} (0.5\\,pt, dotted), "
     "\\texttt{geo locus} (0.9\\,pt, dash-dotted); and three point markers: \\texttt{geo point} (black disc with a white rim), "
     "\\texttt{geo aux point} (white square), \\texttt{geo locus point} (grey diamond). The layers, from back to front, are "
     "\\texttt{geo-fill}, \\texttt{geo-grid}, \\texttt{main}, \\texttt{geo-main}, \\texttt{geo-nodes}; put fills in \\texttt{geo-fill} and points in "
     "\\texttt{geo-nodes} with \\verb|\\begin{pgfonlayer}{...}|. "
     "Advice for a figure with many circles: give the stroke by the \\emph{role} of the object (given figure, constructed, auxiliary, "
     "locus), not by the object; with more than four roles combine a family with a colour, which is lost in grayscale, or change the "
     "line width. This text states what the styles are; it does not claim that a given figure is legible, which depends on its density "
     "and has not been measured.",
     [
         ("GeoAutoClip fit-width, fit-height", ["\\GeoAutoClip[fit-width=<dim>, fit-height=<dim>]{<id>,<id>,...}"],
          "Sets the unit of the picture (\\texttt{x} and \\texttt{y}, equal) so that the clipped box, including the padding, is \\key{fit-width} wide "
          "(\\key{fit-height} high). With both, the smaller unit is used, so the box fits in the rectangle.", "the \\texttt{x} and \\texttt{y} "
          "vectors of the picture, then a \\texttt{\\textbackslash clip}",
          "Call it before anything is drawn in the picture: what was drawn earlier keeps its scale. It overrides \\texttt{scale=}, \\texttt{x=} and "
          "\\texttt{y=} given earlier. A dimension such as \\texttt{0.9\\textbackslash linewidth} is accepted."),
         ("GeoAutoClip outlier-factor", ["\\GeoAutoClip[outlier-factor=<f>, outlier-arrows=true, outlier-style=<tikz>]{<id>,<id>,...}"],
          "The \\emph{points} of the list farther than $f$ times the median distance from the median point are left out of the box "
          "(circles and triangles always count). With \\key{outlier-arrows}, an arrow at the border of the box points towards each point "
          "left out (style \\key{outlier-style}, default \\texttt{->, thick}).", "a \\texttt{\\textbackslash clip}, arrows",
          "Needs at least 3 points; nothing is left out when the median distance is 0. A point left out is outside the clip, so it is not "
          "drawn. $f=3$ to $5$ is a reasonable start."),
     ]),
    # ------------------------------------------------------------------------------------------------------------
    ("Legends and listings", "10-legend",
     "Text helpers for the manual and for exercise sheets.",
     [
         ("GeoPrintLegend", ["\\GeoPrintLegend[format=surd|dec, precision=<n>, lang=en|vi, header=true, align=<cols>]{<id>,...}"],
          "A table with one row per object: name, type and value or coordinates, formatted like \\cmd{GeoPrint}.", "a table", ""),
         ("GeoLegendBox", ["\\GeoLegendBox[<keys>]{<id>,...}"], "\\cmd{GeoPrintLegend} with a predefined column layout.", "a table", ""),
         ("GeoCodeRule", ["\\GeoCodeRule[<colour>]"], "A thin horizontal rule between a figure and its source listing.", "a rule", ""),
         ("GeoVerbatimSetup", ["\\GeoVerbatimSetup"], "Sets numbered lines for \\texttt{fancyvrb} listings (\\texttt{\\textbackslash fvset}).", "none", "Needs fancyvrb."),
     ]),
    # ------------------------------------------------------------------------------------------------------------
    ("Loops over a parameter", "13-analysis",
     "These commands run code for many values of a parameter; the body usually creates objects with fixed identifiers.",
     [
         ("GeoSweep", ["\\GeoSweep{var=\\t, from=<a>, to=<b>, step=<h>}{<code>}", "\\GeoSweep{var=\\t, from=<a>, to=<b>, steps=<n>}{<code>}"],
          "Runs the code for $t=a, a+h, \\dots$ up to and including $b$ (floating-point steps); with \\key{steps} $=n$, for $n+1$ equally spaced values "
          "(\\key{step} is the size of an interval, \\key{steps} their number; the same pair is understood by \\cmd{GeoOptimize} and \\cmd{GeoLocusPlot}).",
          "the code's own",
          "Every call starts from the defaults ($a=0$, $h=1$) --- before 2.3 a key left out kept the value of the previous call. A missing \\key{to} is a warning "
          "and one value (at $a$); a negative \\key{step} counts down, a positive one with $a>b$ runs nothing."),
         ("GeoOptimize", ["\\GeoOptimize{var=\\t, from=<a>, to=<b>, steps=<n>, mode=max|min, target=<id.attr>, opt-var-out=<name>, opt-val-out=<name>}{<code>}",
          "\\GeoOptimize{var=\\t, from=<a>, to=<b>, step=<h>, mode=max|min, target=<id.attr>}{<code>}"],
          "Evaluates \\key{target} (an \\texttt{id.attr}) at $n+1$ equally spaced values of the parameter, then refines around the best "
          "one, within one grid step on each side, by golden-section search until the interval is shorter than \\key{tol} (default "
          "$10^{-7}$).", "scalars \\key{opt-var-out}, \\key{opt-val-out}",
          "The body is run $n+3$ times plus at most \\key{max-iter} times (default 40): use \\texttt{objects=core} triangles in it; "
          "a body that builds a full triangle takes about a minute (\\texttt{tests/correctness/c07\\_optimize\\_slow.tex}). "
          "A maximum that is narrower than one grid step can be missed. The result is also kept in the macros "
          "\\texttt{\\textbackslash <name>}."),
         ("GeoLocusPlot", ["\\GeoLocusPlot[<tikz options>]{var=\\u, from=<a>, to=<b>, steps=<n>, point=<id>, cycle=true, path-out=<name>}{<code>}"],
          "Runs the code for $n+1$ parameter values and draws a curve through the successive positions of the point.", "a TikZ path, \\key{path-out}",
          "Inside \\texttt{tikzpicture}; the curve is a polyline (use \\texttt{smooth} for curved)."),
     ]),
    # ------------------------------------------------------------------------------------------------------------
    ("Settings: all keys of \\cmd{GeoSetup}", None,
     "One command sets the global behaviour; every key can be set at any time and holds until it is changed.",
     [
         ("GeoSetup", ["\\GeoSetup{<key>=<value>, ...}"],
          "Keys: \\key{seed}=<n> (seed of the random generators, same as \\cmd{GeoSetSeed}); \\key{on-error}=warning|error|silent (how a missing object, a degenerate "
          "construction or a wrong kind of argument is reported; default warning); \\key{overwrite}=allow|warn|error (what happens when an identifier is "
          "defined twice; default allow); \\key{legacy-zero}=true|false (an undefined value reads 0 as in the "
          "releases before 2.0; default false: it is \\texttt{nan}); \\key{tol}=<number> (relative tolerance of the \\cmd{GeoIf...} tests, default $10^{-9}$); "
          "\\key{triangle-objects}=lean|all (\\cmd{GeoTriangle} builds 37 objects and the rest on demand, or everything; default lean); \\key{surd-search}=true|false "
          "(look for $(a+b\\sqrt n)/d$ and $\\sqrt m\\pm\\sqrt k$ when printing; default true); \\key{compat}=2.1|2.2|2.3 (2.1 sets legacy-zero=true, triangle-objects=all, "
          "surd-search=false, assert-legacy=true and snap-zero=false; 2.2 sets the 2.2 behaviour: the defaults except assert-legacy=true and snap-zero=false; 2.3 sets the defaults); "
          "\\key{themes}=true|false (false: the drawing commands ignore the themes of \\texttt{fastgeo-draw.sty}; default true; set false by compat=2.1 and 2.2); "
          "\\key{assert-legacy}=true|false (\\cmd{GeoAssertCollinear}, \\cmd{GeoAssertConcyclic}, \\cmd{GeoAssertConcurrent} ignore the objects after the first 3/4/3, "
          "as before 2.3; default false); \\key{snap-zero}=true|false (a coordinate of a line-circle or circle-circle intersection that is below $10^{-13}$ of the size of the figure is 0; default true); \\key{preamble-commands}=true (defines \\cmd{GeoMidpoint}, \\cmd{GeoPointReflect}, \\cmd{GeoPerpendicularLineFromPoints}, \\cmd{GeoCircumcenterFromPoints}, \\cmd{GeoOrthocenter}, \\cmd{GeoAngleBisector}, \\cmd{GeoAngleBisectorEx}, \\cmd{GeoIncenterAndContacts} now; by default they exist only from \\verb|\\begin{document}|, and only if the document has not defined them itself, so that preambles that do (the VMO examples) keep working)." , "none", "\\texttt{UPGRADING.md} lists what each setting changes and what has no way back. The key \\key{prefix} is accepted but is not used by the package (it has no effect)."),
     ]),
]
