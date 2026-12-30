# Centers obstruct derived replacements with positive gradings

Date: 2026-10-24T03:39:02+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked. The local
example is due to Zeng; the endomorphism-algebra and derived-invariance inputs
are identified below.
Conventions: k is any field; algebras are finite-dimensional over k;
derived equivalences are k-linear. A positive grading here means an
N-grading with semisimple degree-zero part, or equivalently with radical
equal to the positive-degree part.

## Statement

Over every field k there is an algebra A of finite global dimension such
that no algebra derived equivalent to A admits a positive grading in this
sense. One can take

```text
R = k[x,y,z]/((x,y,z)^4, xy-z^3, yz-x^3, zx-y^3),
J = rad R,
M = R/J direct_sum R/J^2 direct_sum R/J^3 direct_sum R,
A = End_R(M).
```

The obstruction is Z(A) = R: this center admits no positive grading.
The construction does not refute CDC. In fact A is quasi-hereditary and
has Cartan determinant one. It rules out the universal strategy of first
finding a derived-equivalent algebra to which the positive-grading theorem
applies. A replacement preserving only the Cartan matrix may change the
center and is not excluded.

## The local algebra and its grading obstruction

The ten-dimensional algebra R has basis

```text
1, x, y, z, x^2, y^2, z^2, x^3, y^3, z^3.
```

Its radical powers have dimensions 9, 6, 3, 0. Every mixed cubic monomial
vanishes, while xy=z^3, yz=x^3 and zx=y^3. These descriptions follow
directly by reducing the displayed relations; independence can also be
seen from the multiplication on the displayed ten-dimensional space.
The only nonzero products of two positive-degree basis elements, aside
from the three mixed products just given, are the pure powers through
exponent three. That multiplication is associative and satisfies the
presentation, so it supplies the converse dimension bound.

Suppose R has a positive grading. Use its formal grading automorphism
sigma_t over the Laurent polynomial ring K=k[t,t^(-1)]. It preserves
J and its powers, and specializes to the identity at t=1. Write its
action on J/J^2 as a three-by-three matrix with entries in K. Since
xy, yz and zx lie in J^3, the images of distinct generators have zero
product in J^2/J^3. The squares of x,y,z form a basis of that quotient.
Consequently the product of any two distinct entries in one row of the
matrix is zero. Each diagonal entry is nonzero, because it specializes
to 1 at t=1. Since K is a domain, every off-diagonal entry is zero.

Thus each original coordinate axis in J/J^2 is a representation of the
grading torus. For positive integers u,v,w,

```text
sigma_t(x) = t^u x mod J^2,
sigma_t(y) = t^v y mod J^2,
sigma_t(z) = t^w z mod J^2.
```

Compare the coefficient of z^3 in sigma_t(x)sigma_t(y)=sigma_t(z)^3.
Corrections in J^2 on the left contribute only multiples of x^3 and
y^3, and products of two such corrections vanish. Corrections on the
right vanish because J^4=0. Therefore t^(u+v)=t^(3w). The other two
relations give

```text
u+v=3w,   v+w=3u,   w+u=3v.
```

Summing gives u+v+w=0, contrary to positivity. All equalities concern
integer characters of the formal torus. No inference from k-rational
points or differentiation is used, so the proof includes finite fields
and characteristics two and three.

This is a short argument for Zeng's Proposition 3.1, not a claim that the
local example is new. It is independent of the endomorphism-grading
Theorem 1.1 in the same paper, which is refuted in the repository's
[separate correction](../../homological-implications/notes/2026-09-09-211643-a-counterexample-to-the-local-endomorphism-grading-theorem.md).

## Passage to finite global dimension without changing the center

The radical-quotient endomorphism algebra End_R(M) is the classical
Auslander--Dlab--Ringel construction. It has finite global dimension and
is quasi-hereditary. An exact source is Iyama's Example 2.2.3(1), with
I_i=J^i, and the discussion of total rejective chains in Section 3.5.1.
Only finiteness is needed here.

More generally, if N is a finite R-module with R as a direct summand and
R is commutative, then Z(End_R(N)) is canonically R. Indeed a central
endomorphism commutes with the summand projections, and its restriction
to R is multiplication by some r in R. For n in N, the R-linear map
R -> N sending 1 to n intertwines that restriction with the central
endomorphism, so the latter sends n to rn. Conversely multiplication
by r commutes with every R-linear endomorphism of N. Applying this to
N=M proves Z(A)=R.

## Why a derived-equivalent positive grading is impossible

Let B be positively graded with B_0 semisimple. Its center is graded:
commuting with every homogeneous element is a degreewise condition.
The positive-degree part of Z(B) is nilpotent, and

```text
Z(B)_0 is a subalgebra of Z(B_0).
```

The latter is a product of fields. Hence Z(B)_0 is a finite-dimensional
commutative reduced algebra, and therefore semisimple. Thus the induced
grading on Z(B) is again positive in the stated sense.

Rickard's Proposition 9.2 says that derived-equivalent rings have
isomorphic centers. If B were derived equivalent to A, this would give
Z(B) isomorphic to R as k-algebras, supplying the positive grading on R
just excluded.

## Sources and exact locators

- Qiang Zeng, *Vanishing of Hochschild's cohomologies H^i(A tensor A)
  and gradability of a local commutative algebra A*, Tsukuba Journal of
  Mathematics 14 (1990), no. 2, 263--273, Proposition 3.1, pp. 270--272.
  Original: <https://tsukuba.repo.nii.ac.jp/record/16241/files/2.pdf>.
  Local original:
  `references/items/papers/zeng-hochschild-gradability-local-1990/original/paper.pdf`.
  The presentation and basis on printed p. 270 were visually checked.
  The new derivative is
  `references/derived/text/zeng-local-nongradability-section3.txt`,
  with metadata under the same stem. The proof above avoids relying on
  the paper's unrelated grading-transfer assertions.
- Osamu Iyama, *Rejective subcategories of artin algebras and orders*,
  arXiv:math/0311281v1, Example 2.2.3(1).
  Local TeX:
  `references/items/arxiv/math-0311281v1/source/arxiv-source.tex`,
  lines 759--761; quasi-heredity at lines 976--978.
- Jeremy Rickard, *Morita theory for derived categories*, J. London
  Math. Soc. (2) 39 (1989), 436--456, Proposition 9.2, p. 454.
  Local derivative:
  `references/derived/text/rickard-morita-derived-centres.txt`, lines
  30--39; the original was visually checked in the existing
  [source record](../../magnitude-module-categories/notes/2026-10-02-184922-large-magnitude-and-minimal-global-dimension.md).

No computation or data output is used in this argument. No novelty claim
is made for the combination of these standard constructions.

## Canonical implications

The campaign cannot universally obtain a positive grading by staying
within the original derived-equivalence class, over any field. The
Cartan-preserving radical-corner construction remains a genuinely more
flexible alternative and is unaffected by this center obstruction.
The unrestricted CDC proof goal remains open and active.
