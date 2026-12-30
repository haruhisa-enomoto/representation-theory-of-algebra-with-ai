Date: 2026-07-11 23:58 JST
Agent: codex
Type: proof

# The g-complex shelling basis: exact A3/A4 success, generic out-fork obstruction

Second-wave PROVE route G2 from the archived Paired-Core Exchange memo.  The
question was whether a shelling/restriction-face basis of an Artinian reduction
of the Stanley--Reisner ring of the g-complex can make multiplication by a
Lefschetz class order-raising for `wide(A)`.  The raw toric/BB weak-order gauge
is not used.

The outcome has three parts.

1. There is a general, rigorous wide-indexed shelling basis for the g-complex
   reduction.  This part is not conjectural.
2. In hereditary types A3 and A4, the canonical g-vector l.s.o.p., the
   unmodified restriction monomials, and the sum of all positive/module ray
   variables give a cover-supported strong Lefschetz operator.  The exact A3
   matrix is especially clean.
3. This mechanism is not uniform.  On the 32-wide out-fork, the canonical
   g-vector reduction has no supported Lefschetz class in the restriction
   basis; and for a Zariski-generic l.s.o.p. there is not even a nonzero
   supported multiplication class.  If arbitrary graded basis changes are
   allowed, the question becomes equivalent to Peckness itself by graded
   conjugacy, hence circular.

Thus the shelling basis is a useful coordinate system but does not itself
prove the new symmetric-linkage criterion.  Any viable repair must impose a
special, representation-theoretic restriction on both the l.s.o.p. and the
allowed basis gauge.

## 1. General shelling h-basis lemma

Let `A` be tau-tilting finite with `n` simples and let `Delta(A)` be its
g-simplicial complex.  Its rays are indecomposable two-term presilting
complexes.  Give each ray `X` a variable `x_X` and write

    k[Delta(A)] = k[x_X] / I_Delta.

Order the facets by any linear extension of the two-term-silting/torsion
order, from bottom to top.  Demonet--Iyama--Jasso prove that this is a
shelling: see Laurent Demonet, Osamu Iyama, Gustavo Jasso,
*tau-tilting finite algebras, bricks, and g-vectors*, IMRN 2019,
arXiv:1503.00285v6, local source
`references/items/arxiv/1503.00285v6/source/content.tex`, lines 1392--1443.

For a facet `T`, let `R(T)` be its restriction face.  The old ridges of `T`
are exactly the ridges obtained by mutating `T` downward.  Consequently
`R(T)` is the set of summands of `T` which mutate downward.  This is
independent of the chosen linear extension.  The lower-cover brick labels
form the canonical semibrick `S(T)` of the torsion class, so

    |R(T)| = number of lower covers of T = |S(T)|.

Under `S(T) -> W(T)=Filt(S(T))`, the facets are therefore indexed by
`wide(A)` and `deg x_R(T)=rk W(T)`.  The equality of the h-vector with the
semibrick ranks is also precisely AHIKM's theorem: local source
`references/items/arxiv/2203.15213/source/main.tex`, lines 1322--1373.

Fix coordinates in `K_0(proj A)` and write `g_i(X)` for the coordinates of
the ray `X`.  Define

    theta_i = sum_X g_i(X) x_X,       1 <= i <= n.            (1.1)

Every facet g-matrix is unimodular, hence the restrictions of the `theta_i`
to each facet are linearly independent.  By the elementary facet criterion
for a Stanley--Reisner l.s.o.p., `Theta=(theta_1,...,theta_n)` is an l.s.o.p.

**Lemma 1.1 (wide shelling basis).**  In

    H_A = k[Delta(A)] / Theta,

the classes

    b_W := x_R(T(W)),       W in wide(A),                     (1.2)

form a homogeneous basis, with `deg b_W=rk W`.

Proof.  This is the standard shelling-basis argument, included to isolate
what is genuinely automatic.  If the shelling facets are
`F_1,...,F_N`, their face poset is partitioned by the intervals
`[R(F_j),F_j]`.  Filter the face ring by the successive shelling unions.
The `j`th relative quotient is

    x_R(F_j) k[x_v : v in F_j],

with the indicated degree shift.  On the facet `F_j`, the l.s.o.p. is an
invertible linear coordinate system, so reduction by `Theta` turns this
relative quotient into the one-dimensional space spanned by
`x_R(F_j)`.  Induction through the relative-face-module exact sequences
gives (1.2).  The degree assertion was proved above.  QED.

The same proof works for every l.s.o.p., not only (1.1).  What is not
automatic is the multiplication support in this basis.

## 2. Exact A3 order-raising strong Lefschetz operator

Take `A=k(1 -a-> 2 -b-> 3)` over characteristic zero.  Abbreviate the six
indecomposable modules by

    1, 2, 3, a, b, ab

and the shifted projective rays by `q1,q2,q3`.  A torsion-linear-extension
shelling has restriction-monomial basis

    H_0:  1,

    H_1:  x1, x2, x3, xa, xb, xab,

    H_2:  x1*x3, x2*xa, x3*xb, x2*xab, x3*xab, xab*xb,

    H_3:  x3*xab*xb.                                        (2.1)

The degree-two rows correspond, in this order, to the wide subcategories
with semibricks

    {1,3}, {1,2}, {2,3}, {2,ab}, {3,a}, {1,b}.               (2.2)

The natural g-vector l.s.o.p. is

    theta_1 = -q1 + x1 + xa + xab,
    theta_2 = -q2 - x1 + x2 + xb,
    theta_3 = -q3 - x2 + x3 - xa.                            (2.3)

Put

    ell = x1+x2+x3+xa+xb+xab.

In the bases (2.1), multiplication `H_1 -> H_2` is

        [1 0 1 0 0 0]
        [0 1 0 1 0 0]
    U = [0 0 1 0 1 0]
        [0 1 0 0 0 1]
        [0 0 1 0 0 1]
        [0 0 0 0 1 1].                                     (2.4)

Every nonzero entry is a containment from the column atom-wide to the row
rank-two wide in (2.2), hence a cover of `wide(A)`.  Moreover

    det U = 2,              ell^3 = 6 b_top.                 (2.5)

Thus over `Q` (indeed in characteristic not 2 or 3) multiplication by `ell`
is both order-raising and strong Lefschetz.  This is a complete exact
first-contact success, and by the symmetric-linkage criterion it realizes
the required A3 linkage.

For transparency, eliminating the `q_i` from (2.3) gives a six-variable
quadratic quotient.  With grevlex order, the degree-two basis elements in
(2.1) have normal forms

    x1*x3,
    -xa^2-xa*xab,
    -xb^2,
    -xa*xab-xab^2-xab*xb,
    -xab^2-xab*xb,
    xab*xb,

which are visibly independent; the top monomial has normal form `xab^3`.
These reductions directly give (2.4)--(2.5).

## 3. Exact A4 control

For `A=k(1->2->3->4)`, the same construction uses 10 module rays and four
shifted projective rays.  The shelling restriction sizes are

    (1,10,20,10,1),

and no restriction face contains a shifted-projective ray.  For the natural
g-vector l.s.o.p. and `ell=sum_(module rays) x_M`, exact rational face-ring
linear algebra gives:

    - every adjacent multiplication coefficient outside wide inclusion is 0;
    - rank(U^2 : H_1 -> H_3)=10 and det(U^2)=-3072;
    - ell^4=24 b_top.

More generally, the supported degree-one classes form a 5-dimensional
space.  In the kernel coordinates used by the certificate, the middle
determinant is

    384 p0^2 p1^2 p3^5 p4^5
        (p0^2-2 p0 p2-2 p1 p2+p2^2)^3,                      (3.1)

so the success is not an isolated class.  This is verified-computationally
on the full 42-facet complex; the paired exact artifact is cited in section
5 below.

## 4. The 32-wide out-fork obstruction

Let

    B = k(1 -a-> 2 -b-> 3, 2 -c-> 4)/(ab,ac).               (4.1)

This is the campaign's 32-wide fork battery algebra, with Whitney vector
`(1,8,14,8,1)`.  The owner applet certifies eight indecomposables, in the
order

    1,2,3,4,a,b,c,f,          f=!b*c,

and their g-vectors are

    g(1)=(1,-1,0,0),          g(2)=(0,1,-1,-1),
    g(3)=(0,0,1,0),           g(4)=(0,0,0,1),
    g(a)=(1,0,0,0),           g(b)=(0,1,0,-1),
    g(c)=(0,1,-1,0),          g(f)=(0,1,0,0).                (4.2)

Again, the torsion-linear-extension shelling has restriction ranks
`(1,8,14,8,1)` and no restriction face uses a shifted-projective ray.

### 4.1 Natural g-vector reduction

Fix the l.s.o.p. (1.1).  For a general class

    ell_z = sum_(M in {1,2,3,4,a,b,c,f}) z_M x_M,

expanding multiplication in the restriction basis and setting every
forbidden coefficient to zero gives a system of rank 4.  Its kernel has
basis

    e3, e4, e1+ea, -e1+e2+eb+ec+ef.                         (4.3)

Equivalently, supported classes satisfy

    z_a=z_1+z_2,       z_b=z_c=z_f=z_2,

with `z_1,z_2,z_3,z_4` free.  Nevertheless, direct symbolic calculation on
this entire four-dimensional space gives

    det(ell_z^2 : H_1 -> H_3) identically 0.                 (4.4)

Thus no multiplication class in the natural g-vector reduction is both
wide-order-raising and strong Lefschetz.  Notice that this does not conflict
with the known SBD/Peckness of the out-fork: it obstructs this face-ring
realization, not the poset property.

### 4.2 A generic l.s.o.p. has no nonzero supported class

Normalize an l.s.o.p. by writing

    theta_i = -q_i + sum_M C_(iM) x_M.

In the module order above, take

    C = [ 1  1  0  2 -2 -2  1 -2 ]
        [-3  3 -2  1  3  1 -2  0 ]
        [ 1 -1  3  1 -1  0 -1  2 ]
        [ 1  1  2 -3  0  3  3  3 ].                         (4.5)

Every one of the 32 facet restrictions has nonzero determinant, so (4.5)
is an l.s.o.p.  Let `E(C)` be the matrix whose rows are the coefficients, as
linear forms in `z`, of all multiplication entries forbidden by wide
inclusion.  Eight rows of `E(C)` are

    [-8/3   0     0   0  -4/3   0      0     0]
    [ 0    -7/33  0   0   0    -1    -9/11  0]
    [ 0     1/3   0   0   0    -1     0     0]
    [-4/3   0     0   0  -5/3   1      0     0]
    [-1/3   0     0   0   1/3   0      1     0]
    [ 0     8/3   0   0   0    -8     0     4/3]
    [48/7   0    -8/7 0  24/7   0      0     0]
    [24/5   0     0   8/5 4     0      0     0],             (4.6)

with columns `1,2,3,4,a,b,c,f`.  Their determinant is

    det(4.6) = 1024/385 != 0.                                (4.7)

Hence `E(C)` has full column rank 8: the only supported multiplication class
is `ell=0`.

This is a generic obstruction, not a badly chosen isolated reduction.  The
normalized l.s.o.p. parameter space is a nonempty open subset of affine
32-space.  The entries of `E(C)` are rational functions of the l.s.o.p.
parameters on this open set.  Since the minor (4.7) is nonzero at (4.5), it
remains nonzero on a nonempty Zariski-open, hence dense, subset.  Therefore:

**Theorem 4.1 (generic restriction-basis no-go).**  For a Zariski-generic
l.s.o.p. of the g-complex of the out-fork (4.1), no nonzero degree-one
multiplication operator is wide-order-raising in the shelling restriction-
monomial basis.

This kills the literal G2 proposal "take a generic Artinian reduction and
use its facet-indexed restriction basis."  A successful reduction, if one
exists, must lie on a special closed locus and use additional structure.

## 5. Exact artifacts and independent checks

Durable verifier:

    experiments/wide-sperner/gcomplex_shelling_lefschetz_probe.py

Paired certificate and summary:

    data/wide-sperner/gcomplex_shelling_lefschetz_v1.json
    results/wide-sperner/gcomplex_shelling_lefschetz_v1.md

Exact command (owner applet must be running):

    SHELLING_CASE=all bash tools/uv-run python \
      experiments/wide-sperner/gcomplex_shelling_lefschetz_probe.py

The verifier uses the owner applet only for the algebraic data: complete
torsion/support-tau-tilting/semibrick/wide lists and, for (4.1), minimal
projective presentations giving (4.2).  Everything afterward is exact
rational poset/Stanley--Reisner linear algebra.  It independently checks:

    - every claimed facet set and shelling interval;
    - restriction-size = semibrick-rank for every facet;
    - every l.s.o.p. facet minor;
    - the full degree-two and degree-three quotient dimensions;
    - all forbidden multiplication coefficients, not only (4.6);
    - the symbolic supported-class determinants;
    - top-degree coefficients for the natural reductions.

The local reference-workspace audit after adding DIJ v6 reports the
pre-existing unrelated top-level directory `references/result-audit` as its
only issue; the new item is catalogued and has no missing files.

## 6. Why unrestricted basis flexibility is circular

One might try to evade Theorem 4.1 by allowing an arbitrary basis in each
graded piece, retaining only a facet/wide label on the resulting vectors.
That removes all mathematical content of the face ring.

**Lemma 6.1 (graded-gauge circularity).**  Let `P` be rank-symmetric and
unimodal with rank sizes equal to the Hilbert function of a graded vector
space `H`, and suppose `L:H_i->H_(i+1)` is strong Lefschetz.  There exist
arbitrary graded bases of `H`, indexed by the elements of `P`, in which `L`
is order-raising if and only if `P` is Peck.

Proof.  If such bases exist, `L` satisfies Stanley's cover-supported
invertibility criterion, hence `P` is Peck.  Conversely, if `P` is Peck,
that criterion supplies an order-raising strong Lefschetz operator `U` on
the vector space with basis `P`.  (The criterion was independently checked
in Richard Stanley, *Quotients of Peck Posets*, Order 1 (1984), local text
`references/derived/text/stanley-quotients-of-peck-posets.txt`, lines 33--63.)
Any two graded strong Lefschetz operators with the same symmetric Hilbert
function are graded-conjugate: their Lefschetz-string decompositions have
exactly `w_i-w_(i-1)` strings starting in degree `i`, of length
`n+1-2i`.  Conjugating `U` to `L` gives the requested bases.  QED.

Consequently, "flexible basis" is meaningful only after specifying a
proper restricted gauge, such as the actual restriction monomials or a
representation-theoretically defined triangular class.  Existence under
full `GL(H_i)` freedom is exactly the conjecture in different coordinates.

## 7. Relation to the symmetric-linkage route

In A3 and A4, the matrices above are cover-supported and their symmetric
power maps are invertible, so they algebraically realize the disjoint
symmetric-rank linkages of the new criterion.  The out-fork shows that the
shelling h-basis does not supply those linkages in general: `wide(B)` is Peck
and has the required path linkages, while generic face-ring multiplication
in the restriction basis has no nonzero cover-supported class at all.

The surviving noncircular question is narrower:

> Is there a specially tuned, representation-theoretic l.s.o.p. together
> with a restricted shelling-triangular basis gauge that produces the
> linkage operator for every representation-finite algebra?

Nothing in shellability or in the generic Artinian Lefschetz theorem forces
this.  The out-fork certificate is the minimal first-contact obstruction that
any proposed special gauge must explicitly repair.

## Proposed ledger changes

- Add `proved/agent`: the g-complex has the general wide-indexed shelling
  restriction basis of Lemma 1.1 for the canonical g-vector l.s.o.p.
- Add the exact A3 cover-supported strong Lefschetz matrix (2.4)--(2.5) as a
  positive model; add hereditary A4 as verified-computationally in the exact
  42-facet scope.
- Add to Dead ends: the **generic Artinian reduction + unmodified shelling
  restriction basis** route.  The 32-wide out-fork generically admits no
  nonzero supported multiplication class (Theorem 4.1); at the natural
  g-vector l.s.o.p. all supported classes have singular middle Lefschetz map.
- Add the graded-gauge circularity guard: allowing arbitrary graded basis
  changes makes existence equivalent to Peckness by Lemma 6.1, so any future
  repair must specify a genuinely restricted basis class.
- No change to the MAIN CONJECTURE status.
