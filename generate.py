#!/usr/bin/env python3
"""Generate the euclid/ repo source tree. Source of truth = the .md files + figures.
Run build.py afterwards to derive data/manifest.json and standalone.html."""
import os, sys, textwrap

ROOT = "/home/claude/euclid"

def w(path, text, binary=False):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"  [+] {path:<34} {len(text):>6} B")

# ----------------------------------------------------------------------------
BOOKS = [
 (1,"I","Plane geometry · congruence · Pythagoras",48),
 (2,"II","Geometric algebra",14),
 (3,"III","Circles",37),
 (4,"IV","Inscribed & circumscribed figures",16),
 (5,"V","Theory of proportion (Eudoxus)",25),
 (6,"VI","Similar figures",33),
 (7,"VII","Number theory I",39),
 (8,"VIII","Continued proportions",27),
 (9,"IX","Number theory II",36),
 (10,"X","Incommensurables — the monster",115),
 (11,"XI","Solid geometry",39),
 (12,"XII","Method of exhaustion",18),
 (13,"XIII","The five Platonic solids",18),
]

DEFS = [
 "A point is that which has no part.",
 "A line is length without breadth.",
 "The extremities of a line are points.",
 "A straight line lies evenly with the points on itself.",
 "A surface is that which has length and breadth only.",
 "The extremities of a surface are lines.",
 "A plane surface lies evenly with the straight lines on itself.",
 "A plane angle is the inclination to one another of two lines in a plane that meet and do not lie in a straight line.",
 "When the lines containing the angle are straight, the angle is called rectilineal.",
 "When a straight line set up on another makes the adjacent angles equal, each is a right angle, and the standing line is a perpendicular.",
 "An obtuse angle is one greater than a right angle.",
 "An acute angle is one less than a right angle.",
 "A boundary is an extremity of anything.",
 "A figure is that which is contained by a boundary or boundaries.",
 "A circle is a plane figure bounded by one line such that all straight lines drawn to it from one interior point (the centre) are equal.",
 "That point is the centre of the circle.",
 "A diameter is a straight line through the centre terminated both ways by the circle; it bisects the circle.",
 "A semicircle is the figure bounded by a diameter and the arc it cuts off; its centre is that of the circle.",
 "Rectilineal figures are bounded by straight lines: trilateral by three, quadrilateral by four, multilateral by more than four.",
 "Among trilaterals: equilateral has three equal sides, isosceles two equal, scalene three unequal.",
 "Among trilaterals: right-angled has a right angle, obtuse-angled an obtuse, acute-angled three acute angles.",
 "Among quadrilaterals: a square is equilateral and right-angled; an oblong right-angled but not equilateral; a rhombus equilateral but not right-angled; a rhomboid has equal opposite sides and angles but is neither; others are trapezia.",
 "Parallel straight lines are those in the same plane which, produced indefinitely both ways, never meet.",
]
POSTULATES = [
 "To draw a straight line from any point to any point.",
 "To produce a finite straight line continuously in a straight line.",
 "To describe a circle with any centre and radius.",
 "That all right angles are equal to one another.",
 "That if a straight line falling on two straight lines makes the interior angles on the same side together less than two right angles, the two lines, produced indefinitely, meet on that side.",
]
COMMON = [
 "Things equal to the same thing are equal to one another.",
 "If equals are added to equals, the wholes are equal.",
 "If equals are subtracted from equals, the remainders are equal.",
 "Things that coincide with one another are equal to one another.",
 "The whole is greater than the part.",
]

# (num, type, title, deps, statement)
PROPS = [
 (1,"problem","Construct an equilateral triangle",[], "On a given finite straight line, construct an equilateral triangle."),
 (2,"problem","Copy a segment to a point",["I-1"], "At a given point, place a straight line equal to a given straight line."),
 (3,"problem","Cut off a lesser from a greater",["I-2"], "Given two unequal straight lines, cut off from the greater a part equal to the lesser."),
 (4,"theorem","SAS congruence",[], "If two triangles have two sides and the included angle equal, then their bases, areas, and remaining angles are equal."),
 (5,"theorem","Pons asinorum (base angles)",["I-3","I-4"], "In an isosceles triangle the base angles are equal, and the angles below the base are equal."),
 (6,"theorem","Converse of the base-angles theorem",["I-4"], "If two angles of a triangle are equal, the sides opposite them are equal."),
 (7,"theorem","Uniqueness of triangle on a base",["I-5"], "On the same base and on the same side, two pairs of equal lines cannot meet at two different points."),
 (8,"theorem","SSS congruence",["I-7"], "If two triangles have all three sides equal respectively, their corresponding angles are equal."),
 (9,"problem","Bisect an angle",["I-1","I-3","I-8"], "Bisect a given rectilineal angle."),
 (10,"problem","Bisect a segment",["I-1","I-4","I-9"], "Bisect a given finite straight line."),
 (11,"problem","Erect a perpendicular",["I-1","I-3","I-8"], "Draw a straight line at right angles to a given line from a given point on it."),
 (12,"problem","Drop a perpendicular",["I-8","I-10"], "From a given point not on a given infinite line, draw a perpendicular to it."),
 (13,"theorem","Angles on a straight line",["I-11"], "If a straight line stands on another, the adjacent angles are either two right angles or together equal two right angles."),
 (14,"theorem","Converse: lines in a straight line",["I-13"], "If two lines at a point make adjacent angles equal to two right angles, the two lines are in a straight line."),
 (15,"theorem","Vertical angles are equal",["I-13"], "If two straight lines cut one another, the vertically opposite angles are equal."),
 (16,"theorem","Exterior angle inequality",["I-3","I-4","I-10","I-15"], "An exterior angle of a triangle is greater than either of the remote interior angles."),
 (17,"theorem","Two angles less than two right angles",["I-13","I-16"], "Any two angles of a triangle are together less than two right angles."),
 (18,"theorem","Greater side, greater angle",["I-5","I-16"], "In a triangle the greater side is opposite the greater angle."),
 (19,"theorem","Greater angle, greater side",["I-5","I-18"], "In a triangle the greater angle is opposite the greater side."),
 (20,"theorem","Triangle inequality",["I-5","I-19"], "In any triangle, any two sides are together greater than the third."),
 (21,"theorem","Interior point: shorter but wider",["I-16","I-20"], "Lines drawn to an interior point from the ends of a side are shorter than the other two sides but contain a greater angle."),
 (22,"problem","Triangle from three segments",["I-3","I-20"], "Construct a triangle whose sides equal three given lines (any two together exceeding the third)."),
 (23,"problem","Copy an angle",["I-8","I-22"], "At a given point on a line, construct an angle equal to a given rectilineal angle."),
 (24,"theorem","Greater included angle, greater base",["I-4","I-5","I-19","I-23"], "Two triangles with two sides equal but the included angle greater have the greater base."),
 (25,"theorem","Greater base, greater angle",["I-4","I-24"], "Two triangles with two sides equal but the base greater have the greater included angle."),
 (26,"theorem","ASA and AAS congruence",["I-4","I-16"], "If two triangles have two angles and a corresponding side equal, the triangles are congruent."),
 (27,"theorem","Alternate angles ⇒ parallel",["I-16"], "If a transversal makes the alternate angles equal, the two lines are parallel."),
 (28,"theorem","Corresponding angles ⇒ parallel",["I-13","I-15","I-27"], "If corresponding angles are equal, or same-side interior angles sum to two right angles, the lines are parallel."),
 (29,"theorem","Alternate angles & the parallel postulate",["I-13","I-15"], "A straight line falling on parallel lines makes the alternate angles equal, the exterior angle equal to the opposite interior angle, and the same-side interior angles equal to two right angles."),
 (30,"theorem","Transitivity of parallels",["I-29"], "Straight lines parallel to the same straight line are parallel to one another."),
 (31,"problem","Parallel through a point",["I-23","I-27"], "Through a given point, draw a straight line parallel to a given straight line."),
 (32,"theorem","Angle sum of a triangle",["I-13","I-29","I-31"], "If one side of a triangle is produced, the exterior angle equals the sum of the two remote interior angles; and the three interior angles together equal two right angles."),
 (33,"theorem","Equal & parallel joins",["I-4","I-27","I-29"], "Lines joining the ends of equal and parallel segments on the same side are themselves equal and parallel."),
 (34,"theorem","Parallelogram properties",["I-4","I-26","I-29"], "In a parallelogram opposite sides and angles are equal, and a diagonal bisects it."),
 (35,"theorem","Parallelograms, same base",["I-4","I-34"], "Parallelograms on the same base and in the same parallels are equal in area."),
 (36,"theorem","Parallelograms, equal bases",["I-33","I-34","I-35"], "Parallelograms on equal bases and in the same parallels are equal in area."),
 (37,"theorem","Triangles, same base",["I-31","I-34","I-35"], "Triangles on the same base and in the same parallels are equal in area."),
 (38,"theorem","Triangles, equal bases",["I-31","I-34","I-36"], "Triangles on equal bases and in the same parallels are equal in area."),
 (39,"theorem","Equal triangles ⇒ same parallels",["I-31","I-37"], "Equal triangles on the same base and on the same side lie in the same parallels."),
 (40,"theorem","Equal triangles, equal bases ⇒ same parallels",["I-31","I-38"], "Equal triangles on equal bases and on the same side lie in the same parallels."),
 (41,"theorem","Parallelogram double triangle",["I-34","I-37"], "A parallelogram and a triangle on the same base and in the same parallels: the parallelogram is double the triangle."),
 (42,"problem","Parallelogram equal to a triangle",["I-10","I-23","I-31","I-38","I-41"], "Construct a parallelogram equal to a given triangle in a given angle."),
 (43,"theorem","Complements are equal",["I-34"], "In any parallelogram the complements of the parallelograms about the diagonal are equal."),
 (44,"problem","Apply a parallelogram to a line",["I-15","I-29","I-31","I-42","I-43"], "To a given line, apply a parallelogram equal to a given triangle in a given angle."),
 (45,"problem","Parallelogram equal to a figure",["I-14","I-29","I-30","I-42","I-44"], "Construct a parallelogram equal to a given rectilineal figure in a given angle."),
 (46,"problem","Construct a square",["I-3","I-11","I-29","I-31","I-34"], "Describe a square on a given straight line."),
 (47,"theorem","Pythagoras",["I-4","I-14","I-41","I-46"], "In a right triangle the square on the hypotenuse equals the sum of the squares on the other two sides."),
 (48,"theorem","Converse of Pythagoras",["I-3","I-8","I-11","I-47"], "If the square on one side equals the sum of the squares on the other two, the angle between them is right."),
]

# fully-worked propositions: proof, notes, figure-file
WORKED = {1, 29, 32}
STATUS = {1:"done", 29:"done", 32:"done"}

PROOF = {
 1: r"""Let $AB$ be the given segment.

1. With centre $A$ and radius $AB$, describe a circle (Post. 3).
2. With centre $B$ and radius $BA$, describe a circle (Post. 3).
3. Let the circles meet at $C$; join $CA$ and $CB$ (Post. 1).

$A$ is the centre of the first circle, so $AC = AB$ (Def. 15). $B$ is the centre of the second, so $BC = BA$ (Def. 15). Things equal to the same thing are equal to one another (C.N. 1), so $CA = CB = AB$. Hence $\triangle ABC$ is equilateral. $\blacksquare$""",
 29: r"""Let $AB \parallel CD$ be cut by transversal $EF$ at $G$ and $H$. Claim: $\angle AGH = \angle GHD$.

Suppose not; say $\angle AGH > \angle GHD$. Add $\angle BGH$ to both:
$$\angle AGH + \angle BGH > \angle GHD + \angle BGH.$$
The left side is the straight angle on $AB$ at $G$, i.e. two right angles (I.13), so $\angle GHD + \angle BGH$ is **less than** two right angles.

These are the same-side interior angles, so by **Postulate 5** the lines meet toward $B,D$ — contradicting $AB \parallel CD$. The reverse inequality forces a meeting on the other side. Hence equality. $\blacksquare$""",
 32: r"""Let $\triangle ABC$ have side $BC$ produced to $D$. Through $C$ draw $CE \parallel BA$ (I.31).

1. $AC$ cuts the parallels, so the alternate angles are equal: $\angle ACE = \angle BAC$ (I.29).
2. $BD$ cuts the parallels, so the corresponding angles are equal: $\angle ECD = \angle ABC$ (I.29).
3. Adding gives the exterior angle: $\angle ACD = \angle BAC + \angle ABC$.
4. Add $\angle ACB$ to both sides:
$$\angle ACD + \angle ACB = \angle BAC + \angle ABC + \angle ACB.$$
The left side is the straight angle on $BD$ at $C$ = two right angles (I.13). Hence the interior angles sum to two right angles. $\blacksquare$""",
}
NOTES = {
 1: r"""- The famous first gap: that the two circles actually **intersect** (that $C$ exists) is read off the figure. Euclid has no continuity / intersection axiom. Hilbert's continuity axioms (Archimedes + line-completeness), or Dedekind cuts, close it.
- Pure neutral geometry — no Postulate 5.""",
 29: r"""- First proposition in the *Elements* to use **Postulate 5**. Everything before it is neutral geometry.
- The argument is just P5 plus its contrapositive: not-meeting (parallel) forces the same-side interior angles to sum to exactly two right angles.
- Fails in hyperbolic geometry → alternate angles unequal → triangle angle deficit.""",
 32: r"""- The "add $\angle ACB$ to both sides" step is **Common Notion 2** (equals added to equals) — not a geometric proposition.
- Tacit gap: forming $\angle ACD + \angle ACB$ assumes $CA$ lies *between* rays $CB$ and $CD$ (betweenness / angle addition). Euclid reads this off the figure; Hilbert (1899) axiomatizes it.
- Whole result rests on I.29 → Postulate 5. Hyperbolic: sum $< \pi$, deficit $\propto$ area.

**TODO:** trace the full dependency chain back to the postulates.""",
}
FIGCAP = {
 1: "two circles of radius AB meet at C — triangle ABC is equilateral",
 29: "transversal EF on parallels AB, CD — alternate interior angles α",
 32: "BC produced to D; CE ∥ BA — exterior angle ACD = 1 + 2",
}
FIG = {
 1: """<svg width="100%" viewBox="0 0 680 520" role="img"><title>I.1 equilateral triangle</title>
<circle cx="240" cy="300" r="200" fill="none" stroke="#5f7d8a" stroke-width="1.2" stroke-dasharray="4 6"/>
<circle cx="440" cy="300" r="200" fill="none" stroke="#5f7d8a" stroke-width="1.2" stroke-dasharray="4 6"/>
<line x1="240" y1="300" x2="440" y2="300" stroke="var(--color-text-primary)" stroke-width="2"/>
<line x1="240" y1="300" x2="340" y2="126.8" stroke="#22e0ff" stroke-width="2"/>
<line x1="440" y1="300" x2="340" y2="126.8" stroke="#22e0ff" stroke-width="2"/>
<circle cx="240" cy="300" r="3.5" fill="var(--color-text-primary)"/>
<circle cx="440" cy="300" r="3.5" fill="var(--color-text-primary)"/>
<circle cx="340" cy="126.8" r="3.5" fill="#22e0ff"/>
<text class="th" x="218" y="324">A</text>
<text class="th" x="452" y="324">B</text>
<text class="th" x="332" y="112">C</text></svg>""",
 29: """<svg width="100%" viewBox="0 0 680 350" role="img"><title>I.29 alternate interior angles</title>
<line x1="120" y1="120" x2="560" y2="120" stroke="var(--color-text-primary)" stroke-width="1.5"/>
<line x1="120" y1="260" x2="560" y2="260" stroke="var(--color-text-primary)" stroke-width="1.5"/>
<line x1="230" y1="70" x2="430" y2="320" stroke="#22e0ff" stroke-width="1.5"/>
<path d="M456 114 L 462 120 L 456 126" fill="none" stroke="var(--color-text-secondary)" stroke-width="1.2"/>
<path d="M456 254 L 462 260 L 456 266" fill="none" stroke="var(--color-text-secondary)" stroke-width="1.2"/>
<path d="M240 120 A 30 30 0 0 0 288.7 143.4" fill="none" stroke="#ff8c1a" stroke-width="2"/>
<path d="M300 120 A 30 30 0 0 1 288.7 143.4" fill="none" stroke="#37f0a0" stroke-width="2"/>
<path d="M412 260 A 30 30 0 0 0 363.3 236.6" fill="none" stroke="#ff8c1a" stroke-width="2"/>
<text class="ts" x="252" y="160" fill="#ff8c1a">α</text>
<text class="ts" x="306" y="150" fill="#37f0a0">β</text>
<text class="ts" x="392" y="238" fill="#ff8c1a">α</text>
<circle cx="270" cy="120" r="3" fill="var(--color-text-primary)"/>
<circle cx="382" cy="260" r="3" fill="var(--color-text-primary)"/>
<text class="th" x="102" y="124">A</text><text class="th" x="566" y="124">B</text>
<text class="th" x="102" y="264">C</text><text class="th" x="566" y="264">D</text>
<text class="th" x="218" y="62">E</text><text class="th" x="434" y="332">F</text>
<text class="th" x="252" y="112">G</text><text class="th" x="388" y="278">H</text></svg>""",
 32: """<svg width="100%" viewBox="0 0 680 360" role="img"><title>I.32 exterior angle</title>
<line x1="160" y1="320" x2="520" y2="320" stroke="var(--color-text-primary)" stroke-width="1.5"/>
<line x1="260" y1="80" x2="160" y2="320" stroke="var(--color-text-primary)" stroke-width="1.5"/>
<line x1="260" y1="80" x2="400" y2="320" stroke="var(--color-text-primary)" stroke-width="1.5"/>
<line x1="400" y1="320" x2="455" y2="188" stroke="#5f7d8a" stroke-width="1.5" stroke-dasharray="5 5"/>
<path d="M248.5 107.7 A 30 30 0 0 0 275.1 105.9" fill="none" stroke="#ff8c1a" stroke-width="2"/>
<path d="M171.5 292.3 A 30 30 0 0 1 190 320" fill="none" stroke="#37f0a0" stroke-width="2"/>
<path d="M370 320 A 30 30 0 0 1 384.9 294.1" fill="none" stroke="#5f7d8a" stroke-width="2"/>
<path d="M384.9 294.1 A 30 30 0 0 1 411.5 292.3" fill="none" stroke="#ff8c1a" stroke-width="2"/>
<path d="M411.5 292.3 A 30 30 0 0 1 430 320" fill="none" stroke="#37f0a0" stroke-width="2"/>
<text class="ts" x="262" y="126" fill="#ff8c1a">1</text>
<text class="ts" x="394" y="278" fill="#ff8c1a">1</text>
<text class="ts" x="195" y="298" fill="#37f0a0">2</text>
<text class="ts" x="435" y="298" fill="#37f0a0">2</text>
<text class="ts" x="357" y="301" fill="#5f7d8a">3</text>
<circle cx="260" cy="80" r="3" fill="var(--color-text-primary)"/>
<circle cx="160" cy="320" r="3" fill="var(--color-text-primary)"/>
<circle cx="400" cy="320" r="3" fill="var(--color-text-primary)"/>
<circle cx="520" cy="320" r="3" fill="var(--color-text-primary)"/>
<circle cx="455" cy="188" r="3" fill="var(--color-text-primary)"/>
<text class="th" x="248" y="70">A</text><text class="th" x="146" y="338">B</text>
<text class="th" x="396" y="340">C</text><text class="th" x="516" y="338">D</text>
<text class="th" x="462" y="186">E</text>
<text class="ts" x="540" y="120" fill="#ff8c1a">1 = ∠BAC = ∠ACE</text>
<text class="ts" x="540" y="142" fill="#37f0a0">2 = ∠ABC = ∠ECD</text>
<text class="ts" x="540" y="164" fill="#5f7d8a">3 = ∠ACB</text></svg>""",
}

# ----------------------------------------------------------------------------
def build_prop_md(num, ptype, title, deps, statement):
    worked = num in WORKED
    status = STATUS.get(num, "todo")
    pid = f"I-{num}"
    fm = ["---", f"id: {pid}", f"title: {title}", f"type: {ptype}",
          f"status: {status}", f"deps: [{', '.join(deps)}]"]
    if worked:
        fm.append(f"figure: {pid}.svg")
        fm.append(f"figcap: {FIGCAP[num]}")
    fm.append("---")
    proof = PROOF.get(num, "_To be worked out together._")
    notes = NOTES.get(num, "_(empty)_")
    body = ["", "## Statement", "", statement, "", "## Proof", "", proof, "", "## Notes", "", notes, ""]
    return "\n".join(fm + body)

def build_foundations_md():
    out = ["# Foundations of Book I", "",
           "The definitions, postulates, and common notions on which the whole *Elements* is built. "
           "The postulates and common notions are stated only here, in Book I.", "",
           "## Definitions", ""]
    out += [f"{i+1}. {d}" for i, d in enumerate(DEFS)]
    out += ["", "## Postulates", ""]
    out += [f"{i+1}. {p}" for i, p in enumerate(POSTULATES)]
    out += ["", "## Common Notions", ""]
    out += [f"{i+1}. {c}" for i, c in enumerate(COMMON)]
    out += ["", "## Notes", "", "_(empty)_", ""]
    return "\n".join(out)

# ---- static shell files (CSS / JS / HTML / README) -------------------------
THEME_CSS = r""":root{
  --bg:#04070b; --bg2:#070d13; --panel:#0a1219; --panel2:#0c1620;
  --line:#143140; --line2:#1d4456;
  --text:#cfe9f0; --dim:#5f7d8a; --faint:#33505d;
  --cyan:#22e0ff; --orange:#ff8c1a; --green:#37f0a0; --red:#ff5b6e;
  --color-text-primary:var(--text); --color-text-secondary:var(--dim);
}
*{box-sizing:border-box}
html,body{margin:0;height:100%}
body{background:
  radial-gradient(900px 500px at 80% -10%, rgba(34,224,255,.06), transparent 60%),
  repeating-linear-gradient(0deg, transparent 0 2px, rgba(34,224,255,.012) 2px 3px),
  var(--bg);
  color:var(--text); font-family:'Exo 2',system-ui,sans-serif; font-size:15px; line-height:1.55;}
.mono{font-family:'Share Tech Mono',monospace}
a{color:var(--cyan);text-decoration:none}
header{display:flex; align-items:center; gap:18px; padding:14px 22px; border-bottom:1px solid var(--line);
  background:linear-gradient(180deg,var(--bg2),transparent); position:sticky; top:0; z-index:20; backdrop-filter:blur(4px);}
.brand{font-family:'Orbitron',sans-serif; font-weight:900; letter-spacing:.32em; font-size:20px;
  background:linear-gradient(90deg,var(--cyan),var(--orange)); -webkit-background-clip:text; background-clip:text; color:transparent;}
.tag{font-family:'Share Tech Mono',monospace; color:var(--dim); font-size:12px; letter-spacing:.18em; text-transform:uppercase}
.spacer{flex:1}
.toggle{display:flex; border:1px solid var(--line2); border-radius:2px; overflow:hidden}
.toggle button{background:transparent; color:var(--dim); border:0; padding:7px 16px; cursor:pointer;
  font-family:'Share Tech Mono',monospace; font-size:12px; letter-spacing:.12em; text-transform:uppercase}
.toggle button.on{background:var(--cyan); color:#021016}
main{display:grid; grid-template-columns:240px minmax(0,1fr) 340px; height:calc(100vh - 59px)}
@media(max-width:980px){ main{grid-template-columns:1fr} .nav,.notes{display:none} }
.nav{border-right:1px solid var(--line); overflow:auto; padding:14px 0; background:var(--bg2)}
.bookpick{margin:0 14px 10px; width:calc(100% - 28px); background:var(--panel); color:var(--text);
  border:1px solid var(--line2); padding:8px; font-family:'Share Tech Mono',monospace; font-size:12px; border-radius:2px}
.foundlink{margin:0 14px 12px; display:flex; align-items:center; gap:9px; padding:8px 10px; cursor:pointer;
  border:1px solid var(--line2); border-radius:2px; color:var(--orange); font-family:'Share Tech Mono',monospace; font-size:12px; letter-spacing:.08em}
.foundlink:hover{background:var(--panel2)} .foundlink.active{background:var(--panel2); border-color:var(--orange)}
.navhead{font-family:'Share Tech Mono',monospace; font-size:10px; letter-spacing:.2em; color:var(--faint); text-transform:uppercase; padding:6px 16px}
.plist{list-style:none; margin:0; padding:0}
.plist li{display:flex; align-items:center; gap:9px; padding:5px 16px; cursor:pointer; font-size:13px; color:var(--dim); border-left:2px solid transparent}
.plist li:hover{background:var(--panel); color:var(--text)}
.plist li.active{background:var(--panel2); color:var(--text); border-left-color:var(--cyan)}
.dot{width:8px; height:8px; border-radius:50%; flex:none; box-shadow:0 0 6px currentColor}
.st-todo{color:var(--faint)} .st-wip{color:var(--orange)} .st-review{color:var(--cyan)} .st-done{color:var(--green)}
.pid{font-family:'Share Tech Mono',monospace; min-width:42px}
.content{overflow:auto; padding:26px 38px 80px}
.kicker{font-family:'Share Tech Mono',monospace; color:var(--orange); letter-spacing:.2em; font-size:12px; text-transform:uppercase}
h1.title{font-family:'Orbitron',sans-serif; font-weight:700; font-size:26px; margin:6px 0 4px; letter-spacing:.02em}
.meta{display:flex; gap:14px; flex-wrap:wrap; align-items:center; color:var(--dim); font-family:'Share Tech Mono',monospace; font-size:12px; margin-bottom:22px}
.chip{border:1px solid var(--line2); padding:2px 9px; border-radius:2px; letter-spacing:.08em}
.chip.dep{color:var(--cyan); cursor:pointer} .chip.dep:hover{background:var(--panel2)}
.sec{margin:0 0 26px}
.sec h2{font-family:'Share Tech Mono',monospace; font-size:12px; letter-spacing:.24em; text-transform:uppercase; color:var(--cyan); border-bottom:1px solid var(--line); padding-bottom:7px; margin:0 0 14px}
.prose{font-size:15.5px} .prose ol,.prose ul{padding-left:22px} .prose li{margin:6px 0} .prose p{margin:10px 0}
.prose h1{font-family:'Orbitron',sans-serif; font-size:22px} .prose em{color:var(--dim)}
.katex-display{margin:14px 0; overflow-x:auto; overflow-y:hidden}
.figwrap{border:1px solid var(--line); border-radius:3px; background:radial-gradient(700px 300px at 50% 0,rgba(34,224,255,.05),transparent), var(--panel); padding:10px 14px}
.figcap{font-family:'Share Tech Mono',monospace; font-size:11px; color:var(--faint); letter-spacing:.14em; text-transform:uppercase; margin-top:4px}
svg text.th{font-family:'Share Tech Mono',monospace; font-size:17px; fill:var(--text); font-weight:700}
svg text.ts{font-family:'Share Tech Mono',monospace; font-size:14px; fill:var(--dim)}
.blank{color:var(--faint); font-style:italic; border:1px dashed var(--line2); padding:26px; border-radius:3px; text-align:center}
.notes{border-left:1px solid var(--line); background:var(--bg2); display:flex; flex-direction:column; overflow:hidden}
.ntop{display:flex; align-items:center; gap:8px; padding:12px 14px; border-bottom:1px solid var(--line)}
.ntop .navhead{padding:0; flex:1}
select.status{background:var(--panel); color:var(--text); border:1px solid var(--line2); font-family:'Share Tech Mono',monospace; font-size:11px; padding:4px 6px; border-radius:2px}
.ntabs{display:flex; padding:0 14px; border-bottom:1px solid var(--line)}
.ntabs button{background:none; border:0; border-bottom:2px solid transparent; color:var(--dim); padding:8px 10px; cursor:pointer; font-family:'Share Tech Mono',monospace; font-size:11px; letter-spacing:.12em; text-transform:uppercase}
.ntabs button.on{color:var(--cyan); border-bottom-color:var(--cyan)}
#noteEdit{flex:1; resize:none; background:var(--panel); color:var(--text); border:0; padding:14px; font-family:'Share Tech Mono',monospace; font-size:13px; line-height:1.65}
#notePrev{flex:1; overflow:auto; padding:14px; display:none} #notePrev.show{display:block} #noteEdit.hide{display:none}
.nbtns{display:flex; gap:8px; padding:12px 14px; border-top:1px solid var(--line)}
.nbtns button{flex:1; background:var(--panel); color:var(--cyan); border:1px solid var(--line2); padding:9px; cursor:pointer; font-family:'Share Tech Mono',monospace; font-size:11px; letter-spacing:.1em; text-transform:uppercase; border-radius:2px}
.nbtns button:hover{background:var(--panel2); box-shadow:0 0 10px rgba(34,224,255,.2)}
.pathhint{font-family:'Share Tech Mono',monospace; font-size:10px; color:var(--faint); padding:0 14px 10px}
.map{display:none; padding:28px 38px 80px; overflow:auto} .map.show{display:block}
.maprow{display:flex; align-items:center; gap:12px; margin:7px 0}
.maprow .bk{font-family:'Orbitron',sans-serif; width:46px; color:var(--orange); font-weight:700}
.maprow .bt{width:240px; color:var(--dim); font-size:12.5px}
.cells{display:flex; flex-wrap:wrap; gap:3px}
.cell{width:13px; height:13px; border-radius:1px; background:var(--faint); opacity:.4}
.cell.has{cursor:pointer; opacity:1} .cell.has:hover{outline:1px solid var(--cyan)}
.cell.wip{background:var(--orange)} .cell.review{background:var(--cyan)} .cell.done{background:var(--green)}
.legend{display:flex; gap:18px; margin:0 0 18px; font-family:'Share Tech Mono',monospace; font-size:11px; color:var(--dim)}
.legend span{display:flex; align-items:center; gap:6px} .legend i{width:12px;height:12px;border-radius:1px;display:inline-block}
.toast{position:fixed; bottom:22px; left:50%; transform:translateX(-50%) translateY(20px); opacity:0;
  background:var(--cyan); color:#021016; font-family:'Share Tech Mono',monospace; font-size:12px; letter-spacing:.1em; padding:9px 16px; border-radius:2px; transition:.25s; pointer-events:none; z-index:50}
.toast.on{opacity:1; transform:translateX(-50%) translateY(0)}
"""

HEAD = """<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ELEMENTS · a working notebook</title>
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Orbitron:wght@500;700;900&family=Share+Tech+Mono&family=Exo+2:ital,wght@0,400;0,600;1,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/katex.min.css">
<script src="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/katex.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/contrib/auto-render.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/marked/12.0.0/marked.min.js"></script>
"""

BODY = """<header>
  <div class="brand">ELEMENTS</div>
  <div class="tag">Euclid · a working notebook</div>
  <div class="spacer"></div>
  <div class="toggle">
    <button id="vProp" class="on" onclick="App.setView('prop')">Read</button>
    <button id="vMap" onclick="App.setView('map')">Map</button>
  </div>
</header>
<main>
  <aside class="nav">
    <select class="bookpick" id="bookpick" onchange="App.pickBook(this.value)"></select>
    <div class="foundlink" id="foundlink" onclick="App.open('foundations')">▸ Foundations · defs · postulates</div>
    <div class="navhead" id="navhead">Book I</div>
    <ul class="plist" id="plist"></ul>
  </aside>
  <section class="content" id="content"></section>
  <aside class="notes">
    <div class="ntop"><div class="navhead">My notes</div>
      <select class="status" id="statusSel" onchange="App.setStatus(this.value)">
        <option value="todo">○ todo</option><option value="wip">◐ in progress</option>
        <option value="review">◑ review</option><option value="done">● done</option>
      </select></div>
    <div class="ntabs"><button id="tEdit" class="on" onclick="App.noteTab('edit')">Edit</button>
      <button id="tPrev" onclick="App.noteTab('prev')">Preview</button></div>
    <textarea id="noteEdit" spellcheck="false" oninput="App.onNote()"></textarea>
    <div id="notePrev" class="prose"></div>
    <div class="pathhint" id="pathhint"></div>
    <div class="nbtns"><button onclick="App.copyMd()">Copy .md</button>
      <button onclick="App.copyFig()">Copy .svg</button></div>
  </aside>
</main>
<div class="map" id="map"></div>
<div class="toast" id="toast"></div>
"""

INDEX_HTML = HEAD + '<link rel="stylesheet" href="css/theme.css">\n' + BODY + '<script src="js/app.js"></script>\n'

APP_JS = r"""const App=(function(){
const $=s=>document.querySelector(s);
const INLINE=window.__INLINE__||null;
let M=null, curId=null, curBook=1, curFm={}, curSecs={}, curStatus={};

async function loadManifest(){ if(INLINE) return INLINE.manifest; return (await fetch('data/manifest.json')).json(); }
async function loadMd(id){ if(INLINE) return INLINE.files[id]||''; const r=await fetch('content/'+pathFor(id)); return r.ok?await r.text():''; }
async function loadSvg(file){ if(INLINE) return INLINE.figures[file]||''; const r=await fetch('figures/'+file); return r.ok?await r.text():''; }
function bk(roman){ return M.books.find(b=>b.roman===roman); }
function pathFor(id){ if(id==='foundations') return 'foundations.md'; const b=bk(id.split('-')[0]); return 'book-'+String(b.n).padStart(2,'0')+'/'+id+'.md'; }
function statusOf(id){ return curStatus[id] || (M.props[id]&&M.props[id].status) || 'todo'; }

/* markdown + KaTeX */
function protectMath(md){ const store=[]; let s=md
  .replace(/\$\$([\s\S]+?)\$\$/g,m=>{store.push(m);return '\uE000'+(store.length-1)+'\uE001';})
  .replace(/\$([^\$\n]+?)\$/g,m=>{store.push(m);return '\uE000'+(store.length-1)+'\uE001';});
  return {s,store}; }
function render(md,el){
  if(!md||/^_?\(?\s*(empty|to be worked|todo)/i.test(md.trim())){ el.innerHTML='<span class="blank">— not yet written —</span>'; return; }
  const {s,store}=protectMath(md);
  let html=(window.marked?marked.parse(s):s);
  html=html.replace(/\uE000(\d+)\uE001/g,(_,i)=>store[+i]);
  el.innerHTML=html;
  if(window.renderMathInElement) renderMathInElement(el,{delimiters:[{left:'$$',right:'$$',display:true},{left:'$',right:'$',display:false}],throwOnError:false});
}
function parseMd(txt){
  const fm={}; let body=txt;
  const m=txt.match(/^---\n([\s\S]*?)\n---\n?([\s\S]*)$/);
  if(m){ m[1].split('\n').forEach(l=>{const i=l.indexOf(':'); if(i>0) fm[l.slice(0,i).trim()]=l.slice(i+1).trim();}); body=m[2]; }
  const secs={};
  ('\n'+body).split(/\n## /).forEach((c,i)=>{ if(i===0) return; const nl=c.indexOf('\n');
    const name=(nl<0?c:c.slice(0,nl)).trim().toLowerCase(); secs[name]=(nl<0?'':c.slice(nl+1)).trim(); });
  return {fm,secs,body};
}

/* nav */
function buildBookPick(){ $('#bookpick').innerHTML=M.books.map(b=>'<option value="'+b.n+'">Book '+b.roman+' — '+b.title+'</option>').join(''); }
function pickBook(n){ curBook=+n; const b=M.books[curBook-1]; $('#navhead').textContent='Book '+b.roman; buildList(); }
function buildList(){
  const b=M.books[curBook-1]; const ids=(M.order&&M.order[b.roman])||[]; let h='';
  if(!ids.length){ h='<li class="empty" style="opacity:.5">— no propositions entered —</li>'; }
  ids.forEach(id=>{ const p=M.props[id]; const st=statusOf(id); const num=id.split('-')[1];
    h+='<li class="'+(id===curId?'active':'')+'" onclick="App.open(\''+id+'\')">'+
       '<span class="dot st-'+st+'"></span><span class="pid">'+b.roman+'.'+num+'</span>'+
       '<span>'+(p?p.title:'—')+'</span></li>'; });
  $('#plist').innerHTML=h;
}

/* views */
function open(id){
  curId=id; setView('prop'); $('#foundlink').classList.toggle('active', id==='foundations');
  if(id!=='foundations'){ const b=id.split('-')[0]; curBook=bk(b).n; $('#bookpick').value=curBook; $('#navhead').textContent='Book '+b; }
  buildList(); renderProp();
}
async function renderProp(){
  const c=$('#content'); const txt=await loadMd(curId); const {fm,secs,body}=parseMd(txt);
  curFm=fm; curSecs=secs;
  if(curId==='foundations'){
    c.innerHTML='<div class="kicker">Book I · front matter</div><div class="prose" id="fdoc"></div>';
    render(body.replace(/\n## Notes[\s\S]*$/,''),$('#fdoc'));
    $('#statusSel').value='todo'; $('#noteEdit').value=secs['notes']&&!/empty/i.test(secs['notes'])?secs['notes']:'';
    $('#pathhint').textContent='content/foundations.md'; noteTab('edit'); return;
  }
  const p=M.props[curId]||{}; const [rm,num]=curId.split('-');
  const deps=(p.deps||[]).map(d=>'<span class="chip dep" onclick="App.open(\''+d+'\')">'+d.replace('-','.')+'</span>').join('');
  c.innerHTML='<div class="kicker">'+rm+'.'+num+' · '+(p.type||'')+'</div>'+
    '<h1 class="title">'+(p.title||'')+'</h1>'+
    '<div class="meta"><span class="chip">'+(p.type||'')+'</span>'+(deps?('depends on '+deps):'<span class="chip">axioms only</span>')+'</div>'+
    '<div class="sec"><h2>Statement</h2><div class="prose" id="stmt"></div></div>'+
    '<div class="sec"><h2>Proof</h2><div class="prose" id="prf"></div></div>'+
    (p.figure?'<div class="sec"><h2>Figure</h2><div class="figwrap" id="figbox"></div></div>':'');
  render(secs['statement']||'',$('#stmt'));
  render(secs['proof']||'',$('#prf'));
  if(p.figure){ const svg=await loadSvg(p.figure); $('#figbox').innerHTML=svg+'<div class="figcap">'+(p.figcap||'')+'</div>'; }
  $('#statusSel').value=statusOf(curId);
  $('#noteEdit').value=secs['notes']&&!/empty/i.test(secs['notes'])?secs['notes']:'';
  $('#pathhint').textContent='content/'+pathFor(curId);
  noteTab('edit');
}

/* notes */
function onNote(){ curSecs['notes']=$('#noteEdit').value; }
function noteTab(which){ const e=$('#noteEdit'),pv=$('#notePrev');
  if(which==='prev'){ e.classList.add('hide'); pv.classList.add('show'); render(e.value,pv); $('#tPrev').classList.add('on'); $('#tEdit').classList.remove('on'); }
  else{ e.classList.remove('hide'); pv.classList.remove('show'); $('#tEdit').classList.add('on'); $('#tPrev').classList.remove('on'); } }
function setStatus(v){ curStatus[curId]=v; if(M.props[curId]) M.props[curId].status=v; buildList(); if($('#map').classList.contains('show')) buildMap(); }
function toast(t){ const e=$('#toast'); e.textContent=t; e.classList.add('on'); setTimeout(()=>e.classList.remove('on'),1300); }
function copyMd(){
  if(curId==='foundations'){ toast('open a proposition'); return; }
  const p=M.props[curId]||{}; const fm=['---','id: '+curId,'title: '+(p.title||''),'type: '+(p.type||''),
    'status: '+statusOf(curId),'deps: ['+((p.deps||[]).join(', '))+']'];
  if(p.figure) fm.push('figure: '+p.figure); fm.push('---','');
  const body=['## Statement','',curSecs['statement']||'','','## Proof','',curSecs['proof']||'_To be worked out together._','',
    '## Notes','',$('#noteEdit').value||'_(empty)_',''];
  navigator.clipboard.writeText(fm.concat(body).join('\n')).then(()=>toast('copied '+curId+'.md'),()=>toast('copy failed'));
}
function copyFig(){ const p=M.props[curId]; if(!p||!p.figure){ toast('no figure'); return; }
  loadSvg(p.figure).then(svg=>navigator.clipboard.writeText(svg).then(()=>toast('copied '+p.figure),()=>toast('copy failed'))); }

/* map */
function setView(v){ const prop=v==='prop'; $('#vProp').classList.toggle('on',prop); $('#vMap').classList.toggle('on',!prop);
  document.querySelector('main').style.display=prop?'grid':'none'; $('#map').classList.toggle('show',!prop); if(!prop) buildMap(); }
function buildMap(){
  let h='<div class="legend"><span><i style="background:var(--faint);opacity:.4"></i>todo</span>'+
    '<span><i style="background:var(--orange)"></i>in progress</span><span><i style="background:var(--cyan)"></i>review</span>'+
    '<span><i style="background:var(--green)"></i>done</span><span style="margin-left:auto;color:var(--faint)">465 propositions</span></div>';
  M.books.forEach(b=>{ let cells=''; for(let i=1;i<=b.count;i++){ const id=b.roman+'-'+i; const p=M.props[id]; const has=!!p; const st=statusOf(id);
      cells+='<div class="cell '+st+' '+(has?'has':'')+'" title="'+b.roman+'.'+i+(has?' — '+p.title:'')+'" '+(has?'onclick="App.open(\''+id+'\')"':'')+'></div>'; }
    h+='<div class="maprow"><span class="bk">'+b.roman+'</span><span class="bt">'+b.title+'</span><div class="cells">'+cells+'</div></div>'; });
  $('#map').innerHTML=h;
}

async function boot(){ M=await loadManifest(); buildBookPick(); $('#bookpick').value=1; buildList();
  open(M.props['I-32']?'I-32':'foundations'); }
if(window.marked) boot(); else window.addEventListener('load',boot);
return {open,pickBook,setView,setStatus,noteTab,onNote,copyMd,copyFig};
})();
"""

README = """# Euclid · a working notebook

A no-framework static site for working through Euclid's *Elements*, one proposition
at a time: read the enunciation, write the proof with figures, keep notes, track progress.

## Layout
```
index.html              shell (links css/js, fetches content)
standalone.html         single-file offline build (generated)  ← open this with no server
css/theme.css           TRON Ares tokens + figure classes
js/app.js               router · marked + KaTeX · notes export · map
data/manifest.json      derived index (titles, types, deps, status)  ← generated
content/
  foundations.md        23 definitions, 5 postulates, 5 common notions
  book-01/I-1.md … I-48.md
figures/                themeable standalone SVG (var(--color-text-*))
build.py                regenerates manifest.json + standalone.html from content/
generate.py             one-time scaffolder (this run)
```

## Workflow
1. Edit a proposition: `content/book-01/I-NN.md` — fill `## Proof` and `## Notes`,
   bump `status:` in the frontmatter (todo / wip / review / done).
2. Add a figure: drop `figures/I-NN.svg` (use `var(--color-text-primary/secondary)`,
   never hardcoded light/dark colors) and add `figure: I-NN.svg` to the frontmatter.
3. Run `python build.py` to regenerate `data/manifest.json` and `standalone.html`.
4. Commit.

## Serving
- `index.html` uses `fetch`, so serve over http: `python -m http.server` then open localhost.
- `standalone.html` has everything inlined — open it directly (file://), no server.

Source of truth is always the `.md` files and `figures/`. The manifest and standalone
are derived; never hand-edit them.
"""

# ----------------------------------------------------------------------------
def main():
    print(f"Generating euclid/ repo at {ROOT}")
    print("\n[1/5] shell files")
    w("css/theme.css", THEME_CSS)
    w("js/app.js", APP_JS)
    w("index.html", INDEX_HTML)
    w("README.md", README)

    print("\n[2/5] foundations")
    w("content/foundations.md", build_foundations_md())

    print("\n[3/5] Book I propositions (48)")
    for (num, ptype, title, deps, stmt) in PROPS:
        w(f"content/book-01/I-{num}.md", build_prop_md(num, ptype, title, deps, stmt))

    print("\n[4/5] figures")
    for num, svg in FIG.items():
        w(f"figures/I-{num}.svg", svg)

    print("\n[5/5] done. Next: python build.py")
    nfiles = sum(len(f) for _,_,f in os.walk(ROOT))
    print(f"\nWrote {len(PROPS)} props + foundations + {len(FIG)} figures + 4 shell files.")

if __name__ == "__main__":
    main()
