# Thread: type-a-pretorsion-combinatorics

Status: complete; published as [`hexagon:2611.00207v1`](https://hexagonmath.org/2611.00207v1) (Palomar `PALOMAR-2026-11-14-000015`)
Active mode: none
Last updated: 2026-11-08T13:44:30+09:00 by Claude Opus 5.5
Claim catalog: [`CLAIMS.md`](CLAIMS.md)
Resolved campaign: [`CAMPAIGN.md`](CAMPAIGN.md) — rank-four bipartite
image-closure extremality

## Owner direction

The owner authorized a theory-development program for publication-worthy
type-`A_n` image-closed theory and has now authorized a standalone live
manuscript, `paper/type_a_pretorsion_image_closed/main.tex`.
The first draft treats only the equioriented algebra
`k(1->2->...->n)`.  It is a representation-theory paper in which pretorsion
theories and image-closed subcategories are both central.  It develops the
categorical and interval-module theory first, uses many small examples and
figures, and introduces Gandhi polynomials, Genocchi numbers, and surjective
pistols from scratch only after their module-theoretic recurrences appear.

Claims 1--2 are the enumerative spine of this manuscript: the two graded
enumerators are the first- and second-kind `q`-Gandhi polynomials, and the
event-free specialization is realized by a direct statistic-preserving
bijection.  The staircase-pair classification and the general image--middle
theorem supply its categorical spine.  The owner requested the
`op_conjecture`/Enomoto LaTeX style, including aggressive notation macros.

Arbitrary orientations, `K_0`-basis strata, Hom--Ext defects, and reflection
factorizations remain durable parts of the wider program, but they are not in
this first draft.  Terrain graphs, genus language, asymptotics, analytic
approximations, and higher-order Gandhi-polynomial analysis are likewise
excluded from it.  This paper direction supersedes the earlier plan to use
Claims 40--43 as the immediate manuscript spine; it does not alter their
mathematical status.

The owner has pivoted away from analytic-number-theory-flavoured development,
approximations, and `n -> infinity` asymptotics. Completed analytic results
remain valid in their evidence notes, but are not active prerequisites or
current opportunities. Likewise, classification results which are formal
consequences of the established convex geometry, and one-point-deletion
mutation statements which merely restate relative splitting
projectivity/injectivity, are not priorities unless they control a genuinely
new numerical theorem.

Owner direction (2026-10-04) for the manuscript: the headline is the general
theorem that the intersections of pretorsion theories are exactly the
image-closed subcategories; the type-A Genocchi and median-Genocchi
enumeration is the second headline.  Convex geometry is mentioned in the
introduction by pointer only.  The prescribed-first-component (tau) section,
the functorially finite subsection, the fibres of the intersection map, the
Catalan corollary, and two minor corollaries were removed from the paper; the
cutoff classification stays in the body as the tool for the enumeration.
These removals change the paper, not the mathematical status of the results.
Writing state and review gates are in `ACTIVE.md`.

Owner direction (2026-11-08, this manuscript, answering whether to accept
revision `cecd2a2db` as final at G3; verbatim): "1, and make zip which we can
submit to e.g. hexagon preprint server".  The manuscript at `cecd2a2db`
(35 pages) is accepted: three continuous-reader and skeptical-editor rounds on
structural version 2 (R6--R8), a full TeX-only mathematics audit, clean diff
audits of every later revision, and a final whole-paper prose polish audited
clean.  Relay record:
`.research-scratch/type_a_pretorsion_image_closed/RELAY-STATE.md`.

This thread owns the type-A representation-theoretic/combinatorial interface
and the live manuscript.  General image-closed structure remains in
`image-closed`; general pretorsion partner and fiber theory remains in
`pretorsion-partner`; broad census infrastructure remains in `enumeration`.

## Conventions

Let `Q` be an orientation of the path on `n` vertices and put `A_Q=kQ`.
Indecomposables are interval modules. Orientation words use `L/R` as in the
enumeration records; `Q_lin` is either equioriented orientation and `Q_bip`
either alternating source--sink orientation, with opposites identified when
appropriate.

For a pretorsion theory `(T,F)`, put `Z=T intersect F` and use kept-set
grading:

```text
R_I(Q;q)=sum_(Z in L_I(A_Q))q^|Z|,
H_Q(q)=sum_((T,F) in PT(A_Q))q^|T intersect F|.
```

Write `phi(T)` for the minimum second-half partner and
`Z_0(T)=T intersect phi(T)` for its minimum middle. Proofs are over an
arbitrary field when the interval Hom/image calculus permits it; a finite
`GF(2)` census alone retains only its stated computational scope.

## Current theory map

### Representation-theoretic spine

Claim 40 replaces the transported terrain genus by reflection monodromy.  For
an image-closed `C subset mod kA_n`, double its interval roots into type
`A_(2n+1)`, adjoin the fixed odd simples, and take the canonical nesting-order
reflection product `Omega(C)`.  This is the Dumont-derangement encoding of
`C`.  If `Omega(C)` is one cycle, the indecomposable classes span `K_0`, and

```text
g(C)={|ind C|-n}/2
```

is half their matroid nullity.  These monodromy-connected subcategories are
counted by the first-kind Genocchi number `G_(2n+2)`; their nullity-refined
polynomial is the former `J_(n+1)(t)`.

Claim 41 identifies the zero-nullity stratum intrinsically: its
indecomposable classes are a `Z`-basis of `K_0`.  These image-closed root
bases are counted by

```text
1,3,13,67,381,2307,14589,...,
sum_(n>=0)a_nx^n=4/{3+sqrt(1-8x)}.
```

The representation-theoretic hierarchy is

```text
basic tilting modules
  subset complete-exceptional-sequence supports
  subset image-closed root bases
  subset all positive-root bases,
```

with classical Catalan, ternary Catalan, generalized Catalan, and Cayley
counts.  The second inclusion first fails to be equality at `A_3`, where
`add(M[1,2],S_2,M[2,3])` is an image-closed root basis whose chord tree has a
completed crossing.  This is the first categorical reason, beyond the total
median-Genocchi count, that image-closed subcategories contain unfamiliar
structure.

Claim 42 turns the gap between exceptional supports and image-closed root
bases into a homological deformation.  For a root basis `C`, its
exceptionality defect counts ordered pairs `(X,Y)` for which both
`Hom_A(Y,X)` and `Ext_A^1(X,Y)` are nonzero.  Its zero stratum is exactly the
complete-exceptional-support class, while its first positive stratum has the
all-rank count

```text
binom(3n-2,n-3).
```

More importantly, a unique defect is carried by one nonzero morphism
`Y->X`: its kernel, image, cokernel, and nonsplit extension produce four
distinguished one-summand repairs of `C`, all complete exceptional supports.
This is the first genuinely homological refinement of the generalized-
Catalan root-basis class and should precede the higher-nullity Genocchi
material in a representation-theory paper.

Claim 43 shows that this is a theory rather than an isolated first
coefficient.  The second layer has exactly three Hom--Ext interaction types:
coherent pairs with a common image, length-two chains through a common bad
module, and separated pairs.  Each has an all-rank closed count, and together
they give

```text
[q^2]D_n(q)
 =2binom(3n-3,n-4)-binom(3n-4,n-5)
  +{(n-3)(n-4)}/{6(3n-2)}binom(3n-2,n-3).
```

The proof introduces defect sites on exceptional supports and computes their
second factorial moment.  Categorically, every second-layer root basis
returns to an exceptional support through at most two distinguished morphism-
diamond repairs.  Claims 42--43 should now be the numerical and structural
center of the paper; reflection monodromy and Genocchi genus become a later
independent advertisement for the larger image-closed class.

Claim 44 begins the arbitrary-orientation theory.  Every rooted image circuit,
including the higher-arity circuits created by turns, exposes a Hom--Ext bad
pair.  Hence every exceptional-sequence support is image-closed in every
orientation, and the zero layer of the oriented root-basis polynomial is the
same generalized-Catalan family:

```text
D_Q(0)={1/(2n+1)}binom(3n,n).
```

The positive layer is genuinely orientation-sensitive.  A unique bad
morphism is monic, epic, or proper-image; the equioriented theory sees only
the last type.  Proper-image defects retain the four exceptional diamond
repairs of Claim 42, while monic and epic defects are degenerate diamonds and
now form the primary categorical frontier.  The closed census of every
orientation through `A_6` and alternating `A_7` shows totals `2307` versus
`7688` at `A_6` and `14589` versus `73017` at `A_7`, while their zero rows
remain equal.

### Equioriented enumerators

Claims 1--4 give the basic exact dictionary. The pretorsion and image-closed
rank enumerators are the first- and second-kind q-Gandhi polynomials; the
event-free specialization is realized by a direct statistic-preserving
bijection. The event statistic has the intrinsic form

```text
e(T,F)=#{simple S:S notin F}
      =#{simple S:S in T and S notin (T intersect F)}.
```

Thus a pretorsion theory is pivot-free exactly when its second half contains
every simple module, equivalently when its first half and its middle contain
the same simples. A second model sends image-closed families to terrain graphs
and splits off `n` independent path-edge toggles. Right-covered terrain graphs
then recover both ordinary Genocchi numbers and the full first-kind q-Gandhi
rank distribution.

Claim 23 marks the first breakdown of the stronger signed-decimation model.
The right-covered class is the complete signed support only through `m=8`.
At `m=9,10`, additional sign-opposite fibers occur and cancel after toggling
the projection edge `{1,4}`. Thus the ordinary Genocchi value arises from a
second cancellation on projection graphs, not from independent positive
collapse of every even-vertex fiber. In all three first correction pairs,
Claim 23 realizes this second cancellation by a perfect rank-compatible
matching: scan the lifted defect edge `{2,8}` first, then the fiber variables
in reverse lexicographic order.

A stronger global formulation survives this failure. Remove from
`TLbar_(2r)` the canonical lifts of all right-covered graphs. The complement
has an exact perfect one-edge matching for `r<=5`. Claim 24 now proves in all
ranks that its rank polynomial is coefficientwise divisible by `1+q` with
nonnegative quotient. The all-rank object-level matching remains open; it
would exhibit the first-kind Genocchi class as the unmatched skeleton of the
second-kind terrain model, rather than only recovering its signed
cardinality. At `r=5`, an odd-left-first coordinate matching reduces the
`15366524`-object complement to `52` criticals, and `26` alternating-path
switches of lengths at most seven complete the matching. On the full terrain
class, the same matching leaves one rank-preserving representative over each
of the `155` right-covered projections, together with one extra even
representative over `{15,25,35,45}` and one odd representative over
`{15,25}`.

Claim 24 gives an all-rank positive second-order refinement. If `C_r(q)` is
the canonical Genocchi-core polynomial, then

```text
P_(2r)=C_r+(1+q)C_r'+(1+q)^2D_r,       D_r in N[q].
```

The derivative term counts canonical lifts with one marked edge, graded one
lower. Positivity follows by flattening a marked canonical Dyck arch into two
Motzkin level steps: a special local q-weight inequality absorbs the unique
negative marked-path correction, including the weights lowered inside the
arch. The terrain class has an embedded partition into canonical points,
marked-core edges, and residual squares for `r=2,3`; an all-rank literal
cubical construction remains open.

Claim 25 supplies a complementary fixed-edge theory. Every coefficient
`[q^k]P_m(q)` is an exact positive sum over finitely many reduced `k`-edge
terrain types, with support-embedding weight `binom(m-f,s)`. Its stable degree
is `2k`, its leading types are Catalan noncrossing matchings, and the number of
forced support gaps has the Narayana distribution. The first three
coefficients are

```text
binom(m-1,2),  2binom(m,4),
{1/4}binom(m,3)binom(m-1,3).
```

For the positive quotient `D_r` of Claim 24, this gives stable polynomial
formulas for every fixed low coefficient. In particular, with
`N_r=deg D_r=2r^2-3r-1`, its first two stable coefficients are
`N_r` and `binom(N_r,2)-binom(2r,4)`; the correction term is exactly the
number of forbidden terrain crossings.

Claim 26 organizes the reduced types as a species. Deleting isolated vertices
is the binomial transform of the full terrain polynomial, while the free path
edges express that polynomial through `P_m`. The resulting total reduced-type
series is the diagonal specialization

```text
sum_(k>=0)a_kq^k=1/2+1/4 F((1+q)/2,q)
```

of the normalized second-kind Stieltjes fraction. The new sequence begins
`1,1,5,34,266,2261,20294,189305`. Its three largest-support diagonals are

```text
Cat_k,
3(k-1)Cat_k/2,
Cat_k (k-1)(k-2)(9k-1)/{4(2k-1)}.
```

The first defect contracts a chosen non-edge gap in a noncrossing perfect
matching.  At the second defect, degree excess leaves exactly three families:
noncrossing stars, noncrossing paths, and one completed crossing.  Their
counts are governed by noncrossing partitions with one four-block or two
three-blocks.  In particular, the first possible terrain crossing has the
same count `binom(2k-2,k-3)` as the underlying four-block partition, rather
than introducing an uncontrolled new class.

Claim 27 supplies the full explanation.  The connected components of every
reduced terrain graph form a noncrossing partition, whose blocks are
independently decorated by connected terrain graphs.  A fixed support defect
`d` uses only connected atoms on at most `d+2` vertices.  The tree atoms are
the generalized Catalan numbers

```text
1,1,3,13,67,381,2307,14589,...,
```

with generating function `4/{3+sqrt(1-8x)}`; equivalently, they count Dyck
paths with an arbitrary subset of non-ground up-steps marked.  This yields a
third exact diagonal

```text
r_(2k-3,k)
 =Cat_k (k-2)(9k^3-30k^2+13k-4)/{8(2k-1)}.
```

Thus both the global median-Genocchi enumeration and a new generalized-
Catalan connected skeleton live naturally inside the image-closed terrain
model.

Claim 28 retains the path-edge statistic in this component grammar.  A path
edge of a connected root block is a path edge of the ambient support exactly
when its intervening noncrossing gap is empty, giving the substitution

```text
R(z,q,v)=1+sum_(j>=2)z^jR^j C_j(q,{R+v-1}/R).
```

Consequently `A_k(u,v)=[q^k]R(u,q,v)` has a finite connected-atom recurrence,
and Claim 25's ambient embedding formula is recovered without discarding the
forced-gap statistic.

For terrain trees, only one boundary-suppressed state is needed.  Eliminating
it gives an explicit quartic for the complete path-edge polynomials
`T_n(v)`.  The specialization `v=1` is the generalized-Catalan quadratic;
the path-edge-free specialization begins
`1,0,0,1,4,14,53,212,870,3636`.  More generally, trees missing exactly `h`
path edges have a rational generating function with a unique pole of order
`3h+1`.  The resulting eventual degree-`3h` polynomial has leading
coefficient `1/{h!(2h+1)!}`; equivalently, its top finite difference is the
ternary Catalan number `binom(3h,h)/(2h+1)`.

Claim 29 upgrades the generalized-Catalan identity to a direct bijection.
The maximum-neighbor decomposition turns a terrain tree into an ordered
sequence of outer-edge pieces.  Deleting the outer edge and flattening its
left/right component runs turns each piece into an `L/R`-edge-coloured plane
rooted tree.  Adding a super-root and reading the contour gives a Dyck path;
the non-ground up-steps are marked according to the edge colours.  Under this
bijection, the number `rho` of outer pieces is the number of returns, with

```text
#{G:rho(G)=r}
 =2^(n-1-r){r/(2n-2-r)}binom(2n-2-r,n-1-r).
```

The bijection also retains Claim 28's path-edge statistic.  On the associated
`L/R`-coloured plane forest it is the number of leaves, minus the two boundary
flags at every adjacent-sibling colour descent `R,L`; under the contour map,
leaves become Dyck peaks and `L/R` become unmarked/marked non-ground up-steps.
Thus the complete tree refinement now has an object-level marked-Dyck model,
not merely an algebraic generating function.

Claim 30 finds a second, finite positive structure inside that refinement.
Compress a terrain tree to the path gaps which are missing or occur as an
endpoint of a nonpath edge.  A tree with `h` missing path edges uses between
`h` and `3h` active gaps, and every standardized skeleton on `j` active gaps
has exactly `binom(n-1,j)` inflations.  Hence

```text
a_h(n)=sum_(j=h)^(3h)d_(h,j)binom(n-1,j)
```

for every `n`, with `d_(h,j)>=0`.  This upgrades eventual fixed-defect
polynomiality to an exact Newton-positive theorem.  The bottom boundary of
the triangle is the path-edge-free sequence, while its top three diagonals
are

```text
Cat3_h,
2h Cat3_h,
{2(h-1)(3h+1)/3}Cat3_h.
```

The top diagonal has a direct plane-ternary-tree bijection; the next one
marks any of `2h` admissible coordinate contractions.  Thus the ternary
Catalan leading term in Claim 28 is now explained by a finite skeleton class,
not merely by a dominant pole calculation.

Claim 31 embeds this Catalan theory directly into the two classical Genocchi
families.  For a terrain graph `G` on `[n]`, the cycle defect

```text
delta(G)={|E(G)|-n+cyc(Pi(G))}/2
```

is nonnegative and vanishes exactly on terrain forests.  On the one-cycle
Dumont derangements, which are counted by first-kind Genocchi numbers, it is
the genuine Hurwitz genus.  More concretely, it is exactly the number of
cycle-splitting transpositions in the outer-to-inner Froese--Renken product;
genus one is therefore literally one cut among joins.  Hence

```text
J_n(t)=sum_(D-cycles sigma)t^{(ell(sigma)-n+1)/2}
```

is a new genus refinement with first-kind Genocchi value at `t=1` and
generalized-Catalan value `C(2,n-1)` at `t=0`.  The first nontrivial rows are

```text
J_4=13+4t,
J_5=67+73t+14t^2+t^3,
J_6=381+902t+580t^2+187t^3+22t^4+t^5.
```

The genus-zero layer of the full median-Genocchi terrain class consists of
noncrossing forests of the marked-Dyck tree atoms, with exact component
series

```text
F(z,y)=1+yB(zF),       B(u)=u/{1-u Cat(2u)}.
```

This supplies the sought numerical bridge: the same image-closed terrain
model contains median Genocchi numbers globally, first-kind Genocchi numbers
on its unicellular stratum, and generalized Catalan numbers at genus zero.

Claim 32 identifies the first positive-genus core.  The cycle defect is
additive over graph-theoretic blocks, so every genus-one D-cycle terrain graph
has one theta block and only bridge attachments.  The ordered terrain rule
classifies the three branch-to-branch paths by the branch positions.  The
one-cycle theta cores have the unexpectedly simple count

```text
4,17,34,54,78,106,...,
u_n=2n^2-6n-2  (n>=6),
```

while the complementary three-cycle theta cores have count `8n-34`.  Thus
the generalized-Catalan planar term is followed by a quadratic leafless
genus-one skeleton; the remaining genus-one problem is to enumerate its
terrain-tree bridge decorations.

Claim 33 starts that decoration theory.  Inserting exactly one leaf into a
one-cycle theta core gives a cubic stratum:

```text
L_n=4n^3+4n^2-64n+28,
L_n^int=4n^3-4n^2-40n+36,
L_n^piece=4n^3-52n+32                    (n>=6).
```

The second count retains only internal-gap insertions.  The third is the
actual outer-piece decoration coefficient: besides the internal insertions,
each theta core has two exterior insertions that create the ambient outer
edge.  The formulas follow from the same branch-position table as Claim 32:
each fixed branch type has only linearly many valid gap/parent pairs.  This
is the first evidence that fixed bridge-decoration number, rather than only
leafless genus, may form a polynomial hierarchy.

Claim 34 establishes the complete two-vertex layer.  The length-two branch
contribution is controlled positively by the one-leaf layer through
`P_n=2L_n+6u_n`.  The two-leaf contribution is eventually quartic, so the
total two-vertex stratum is also quartic; both have strictly positive stable
Newton coefficients.  Together, Claims 32--34 give degrees `2,3,4` for zero,
one, and two off-core vertices.  This is now a genuine fixed-decoration
hierarchy inside the genus-one Genocchi coefficient, rather than isolated
small-rank data.  Claims 36--37 now explain all decoration sizes by a
terrain-tree substitution and finite pattern language.

Claim 35 gives the genus filtration an intrinsic D-permutation statistic.  On
every strict D-permutation, the transported terrain rank is exactly

```text
ell=cdfall+ucross+lcross.
```

For a D-cycle this gives

```text
g={1-cpeak+ucross+lcross}/2.
```

Thus genus one is the exact crossing-excess stratum
`ucross+lcross=cpeak+1`; the statistic is no longer defined only by transport
from terrain edges or by a Riemann--Hurwitz calculation.

Claim 36 proves the all-core decoration mechanism.  Delete the theta-core
edges, color each bridge component by its unique core root, split each gap
into monochromatic runs, and apply the terrain-tree decomposition
`T=Seq(B)`.  This canonically turns every decoration into core-gap words whose
letters are outer-edge terrain trees.  Every obstruction is a forbidden
letter or ordered pair.  For `r>=7` core vertices the normalized core series
fall into twelve positive types, with quadratic total multiplicities; the
minimal triangle and `K_4-e` channel formulas are their smallest instances.

Claim 37 sums this table and resolves the genus-one series.  If `C` counts
outer pieces whose outer edge belongs to the theta block, then

```text
C={B^3(4-15B+26B^2-26B^3+12B^4)}
    /{(1-B)^4(1-2B)^4},

A_1={B^3(4-15B+26B^2-26B^3+12B^4)}
      /{(1-B)^6(1-2B)^3(1-4B)},       B=x/(1-2B).
```

The exact positive reduced form is

```text
(1-2B)^4C/B^3
 =4+B+6B^2+8B^3+8B^4+7B^5+6B^6/(1-B)
  +B^8/(1-B)^3+B^8/(1-B)^4.
```

The former constant-tail conjecture is refuted at its first unverified
coefficient: it misses the two late positive summands on the second line.  The
exact next value is `[x^11]A_1=529371964`, two above the old prediction.
The proof agrees with every independently enumerated core-size stratum through
total size `11`; its all-rank force comes from the word bijection and the
uniform theta-template scan, not interpolation.

There is also a coefficientwise positive marked-Dyck form.  If `s_i` is the
reduced sequence in the preceding display, `d_j` counts placements of `j`
tokens in two ordinary, three binary-coloured, and one four-coloured word
slots, and

```text
K(m,k)={k/m}2^(m-k)binom(2m-k-1,m-k),
```

then

```text
[t]J_n(t)=sum_(i+j<=n-4)s_i d_j K(n-1,i+j+3).
```

Here `s_i=6+binom(i-6,2)+binom(i-5,3)` for `i>=8`, and
`d_j={128*4^j-(18j^2+54j+144)2^j+3j+25}/9`.  This is an
exact positive finite formula.  Its abstract scheme factors are proved
equinumerous with the terrain class; a canonical D-cycle bijection is still
open.

Claim 38 reveals the canonical envelope around this formula.  Every D-cycle
has a unique genus-additive factorization into primitive D-cycles, where
primitive means that the terrain preimage contains its outer edge.  Thus

```text
J(x,t)=1/{1-P(x,t)}.
```

At `t=1`, the positive reciprocal coefficients begin
`1,2,12,120,1728,33552,844560`.  The classical S-fraction makes this
positivity algebraically visible, while the terrain factorization identifies
its objects.  At genus zero `P_0=B`; at genus one

```text
P_1=B^3S(B)/{(1-2B)^3(1-4B)}.
```

Consequently the two ordinary slots in the preceding formula are exactly the
arbitrary planar factors before and after the unique primitive genus-one
piece.  The intrinsic primitive theta data consists of three binary-coloured
slots, one four-coloured slot, and the positive reduced scheme.

This primitive structure is intrinsic on D-cycles.  An internal position `p`
is a factor boundary exactly when deleting the paired labels
`{2p+1,2p+2}` leaves no permutation-cycle arrow between `[1,2p]` and
`[2p+3,2n]`.  Closing the resulting two paths with the forced arrows
`2p+1 -> 2p+2` and `2p+2 -> 2p+1` gives the two factors; conversely their
cycle splice gives the terrain one-point gluing.  Thus primitive D-cycles are
precisely the pair-indecomposable ones, without reconstructing the graph.
The number-of-factors refinement begins with rows
`1`; `2,1`; `12,4,1`; `120,28,6,1`; and its primitive moment sequence has
the exact Hankel product
`product_(k=1)^(n-1){k(k+1)^3}^(n-k)`.

Claim 39 opens genus two with another finite positive law.  A genus-two
D-cycle has either one cyclic block of cycle rank four or two one-cycle theta
blocks.  In the primitive bridge-free two-theta sector, the inner theta core
is inserted into a visible root-gap slot of the outer core.  The total number
of slots on `r` vertices is the cubic

```text
W_r=4r^3-4r^2-40r+36                 (r>=6),
```

with boundary values `W_4=40,W_5=220`; hence the two-theta numbers are the
positive convolution `V_n=sum W_r u_(n+1-r)` and become an explicit
degree-six polynomial.  Thus genus two already has a structured composition
law rather than only census data.  The genuinely new unsolved part is now the
single rank-four cyclic block and its terrain-tree decorations.

The principal exact numerical consequences retained as prerequisites are:

- Claim 5: fixed top-defect coefficients are stable Newton-positive
  polynomials with a reduced-history interpretation;
- Claims 6--7: the complete trivariate parity formula and the exact
  root-of-unity recurrence spectrum;
- Claims 8--10: one event polynomial simultaneously interpolates image-closed
  and pretorsion counts, has two D-permutation statistics, a factored Hankel
  system, and a separated-block real-root/interlacing model.

The much larger collection of moment, mod-Poisson, root-scaling, Airy, theta,
and large-deviation results remains in the dated notes and Git history. It is
not part of the present prerequisite catalog after the owner's pivot.

### Minimum middles

Claims 11--14 give an independent finite hierarchy. The distinct minimum
middles are counted by `n!`, with `kappa` distributed as permutation records.
Their joint `(kappa,size)` distribution equals the joint
`(records,reduced-reflection-length)` distribution on `S_n`; disjoint adjacent
position swaps produce the exact positive `(1+q)^floor(n/2)` quotient. At
roots of unity the remaining quotient has an explicit finite recurrence
spectrum.

### Orientation dependence

Claim 15 factors every rooted image circuit into alternating q- and s-stems.
Claim 16 packages all orientation dependence of a fixed coefficient into a
universal finite nonnegative subsequence kernel; Claim 17 extracts the exact
orientation average and its powers of two. The first three nontrivial
coefficients now have a complete all-rank extremal theorem:

```text
[q^r]R_I(Q_lin;q) <= [q^r]R_I(Q;q) <= [q^r]R_I(Q_bip;q),
r=2,3,4,
```

with the strict equality classes in Claim 22. Full coefficientwise bipartite
maximality remains open, and degree five is the first unresolved coefficient.

Claims 20--21 retain the reusable mechanism from the completed rank-four
campaign: two-sided defect supermodularity, phase-interval Möbius inversion,
and the strictly positive endpoint-cross cap theorem. The degree-by-degree
Newton checks used inside that proof remain in its evidence notes rather than
as separate catalog claims.

### Top-boundary matching stratum

Claims 18--19 identify boundary-full interval families with perfect matchings.
Image closure is 3-Helly in this stratum, giving explicit binary/ternary chord
avoidance. For the bipartite orientation, a decorated opener transfer is
equivalent to alternating two-coloured plane-forest histories. The negative
eighth Hankel determinant rules out a positive scalar Jacobi/moment
compression but leaves catalytic, signed, determinant, and bijective models
open.

## Durable claims

See the compact catalog [`CLAIMS.md`](CLAIMS.md). It contains only current
non-subsumed reusable statements; proof packages and campaign milestones stay
in the linked notes and results.

## Current opportunities

The categorical opportunity below is the paper priority.  Opportunities
O1--O7 remain valid finite problems, but should be pursued for the present
paper only when they strengthen a representation-theoretic theorem rather
than merely extend a combinatorial model.

### O0 — oriented image-closed root bases

Develop Claim 44 into a self-contained arbitrary-orientation theory, retaining
Claims 42--43 as the equioriented solved case.  The next target is the repair
calculus and enumeration of monic and epic first defects: determine their
canonical exceptional resolutions and express their counts as statistics of
exceptional strand diagrams.  In parallel, test whether the alternating first
layer has a finite representation-theoretic grammar.  A full orientation-word
model should use source--sink cover hypercircuits or tight AR-sorting pairs;
pairwise completed crossings are already insufficient at one-turn `A_4`.

After the first layer, compare the oriented polynomials `D_Q(q)` and determine
whether total root-basis counts are minimized by equioriented and maximized by
alternating orientations.  Bounded data through `A_6` supports this but is not
a theorem, and coefficientwise maximality is already implausible because the
maximum defect degrees differ.

### O0b — monodromy-connected image-closed subcategories

Develop Claims 40--43 into the equioriented monodromy part of the eventual
paper.  A third-coefficient classification is worthwhile only if it remains
finite and module-theoretic, not as a long list of chord patterns.

An independent target is the nullity-two stratum: characterize the
monodromy-connected image-closed subcategories with `n+2` indecomposables in
terms of their modules, morphisms, or minimal relations among dimension
vectors.  Claim 32's theta theorem may be used to find the answer, but a
classification stated only in terms of theta graphs is not the target.

Another target is to compare the doubled, generally nonreduced reflection
factorization `Omega(C)` with the Igusa--Schiffler reduced factorization of a
complete exceptional sequence.  A successful comparison should explain why
noncrossing root bases are exactly exceptional supports and what the first
completed crossing adds categorically.  It should also determine whether the
even `K_0` nullity has a homological interpretation beyond the reflection
word.  If no natural interpretation survives, genus one and higher should be
kept as enumerative corollaries rather than the paper's organizing principle.

### O1 — Genocchi-core cancellation and cubical filtration

Construct an all-rank one-edge matching on
`TLbar_(2r)\L(RCT_r)`. This canonical-lift half-cancellation is verified by
a hierarchical matching for `r<=5`; Claim 24 proves its coefficientwise
q-consequence in every rank. It would identify the right-covered Genocchi
objects as the actual unmatched skeleton of the terrain model. The primary
route is to scan odd-left rows before even-left rows, characterize the small
residual family, transport its right-covered representatives to the canonical
lifts, and match the sign-balanced projection defects. Claim 23 explains why
the proof cannot be an independent collapse of every even-vertex decimation
fiber: correction fibers first appear at `m=9,10` and must be absorbed
globally. Claim 24 proves the stronger positive second-order expansion by
weighted arch flattening. The remaining object-level problem is to lift that
mechanism to a canonical point/edge/square terrain filtration. The exact
`r=2,3` cube partitions show feasibility, while failure of a fixed iterated
greedy matching shows that the two cancellation levels must be coordinated.

### O2 — coefficientwise bipartite maximality

Extend Claim 22 beyond degree four or find a counterexample. Claim 16 reduces
degree five to a universal order-ten kernel, while Claim 20 suggests an
order-eight endpoint cross. The rank-four cone descent is specialized to its
order-six cross, so the next discriminator is whether marked-block deletion
again leaves finitely certifiable cores.

### O3 — orientation transfer/species

Construct a local orientation-word model simultaneously explaining `#PT`,
`|L_I|`, and `|im phi|`. The middle orders of the first two already disagree
for intermediate orientations, while the bipartite minimum-partner column
suggests two-coloured involutions. A useful state should arise from
source/sink interval covers rather than a one-parameter alternation count.

### O4 — minimum-middle direct model

Lift Claim 12's joint equidistribution and Claim 13's Boolean cosets to a
direct `(kappa,size)/(records,ell_R)`-preserving bijection. The positive
generalized q-Stirling intertwiner is the current leverage. Relabelling only
inside the existing record-block child fibers is known not to work.

### O5 — bipartite perfect matchings

Find a simpler exact enumeration of Claim 19's coloured plane-forest
histories. A catalytic grammar for the last-colour zipper, a signed continued
fraction, or a determinant/Pfaffian remains plausible. A positive scalar
moment model and mere extension of the numerical sequence are excluded by
the existing obstruction and the program mandate.

### O6 — surjective-pistol bijection

Construct a direct statistic-preserving bijection from equioriented
pretorsion theories to Han--Zeng surjective pistols, strengthening Claim 1's
recurrence identity. The alive-row state forgets the identities of dying
rows; lifting one transition through the pistol truncation fibers is the
natural local test.

### O7 — cyclotomic cancellation

Explain Claim 14's primitive-root evaluations by a finite action or
sign-reversing cancellation on minimum middles or reduced-reflection
permutations. The paired spectral nodes `j <-> d+1-j` are the prospective
orbit labels.

### O8 — supporting Genocchi/terrain refinements

Develop the connected atom polynomials underlying the full finite series

```text
A_k(u,v)=sum_(H in R_k)u^s(H)v^f(H).
```

Claims 25--31 give the full path-edge-refined connected-block grammar, the
first three support defects, a marked-Dyck terrain-tree model, and the
first-kind Genocchi genus filtration.  Claims 32--34 identify theta cores and
the first two bridge-decoration layers, with degrees `2,3,4` and positive
stable Newton coefficients.  Claim 35 rewrites the genus intrinsically as
crossing excess on D-cycles.  Claim 36 gives the all-core gap-word language
and twelve positive normalized theta types; Claim 37 sums them to the exact
genus-one rational series and exposes two late reduced states invisible in
the former finite range.  Claim 38 factors all D-cycles freely into primitive
outer-edge pieces and reduces the genus-one model from six slots to four
intrinsic coloured slots.  Claim 39 begins genus two: its two-theta sector is
a positive convolution controlled by a cubic visible-slot statistic and an
eventual degree-six polynomial.

The former primary bijective target was to transport the primitive four-slot
model directly to genus-one D-cycles and then complete the genus-two kernel
grammar.  Under the present owner direction this is secondary.  Resume it
only if it yields a module-theoretic description of the nullity-two or
nullity-four monodromy-connected strata from O0; a longer native
Genocchi-permutation or terrain classification is not by itself the desired
paper result.

The available cycle-aware D-permutation master fraction cannot be specialized
directly:
two D-cycles on `[10]` have its same complete local profile but genera one and
zero.  A D-permutation route therefore requires a genuinely refined state,
not a different substitution into the published fraction.  Mere extension of
the numerical table is excluded.

## Corrections and durable obstructions

- Claim 2's event-free bijection is not the minimum-middle map; the latter is
  already noninjective in the relevant sense at `A_2`.
- Universal positivity of the sharpened rank-four endpoint cross is false.
  At endpoint lengths `(1,1)` and interior cap `(2,275,2)`, the sharpened
  cross is `-229970` while the ordinary cross is `56552801`. This obstructs a
  local proof of the open sharp second-extremal conjecture, not Claim 22.
- The bipartite matching sequence is not a positive Hamburger moment
  sequence: its eighth leading Hankel determinant is negative (Claim 19).
- Claim 11's explicit factorial bijection is not size-preserving, and no
  relabelling within the same record-block child fibers repairs the joint
  profile. Claim 12 is currently an equidistribution, not a direct bijection.
- Signed even-vertex terrain decimation is not fiberwise supported only on
  right-covered graphs. Claim 23 gives the first failure
  `Z_9(empty)=-1`; the extra fibers cancel only at a second level.
- Claim 24's positive second quotient does not by itself give a literal
  terrain cube partition. A fixed hierarchical first matching does not induce
  the required second square matching, so do not infer an iterated Boolean
  filtration without a coordinated construction.
- Deb--Sokal's second cycle-aware master profile does not determine terrain
  rank or genus, even on D-cycles: the explicit `[10]` witnesses in the
  [`cycle-aware master obstruction`](notes/2026-08-13-172511-cycle-aware-master-profile-forgets-genus.md)
  have the same full local profile but ranks `6` and `4`.  A continued-fraction
  direct D-permutation explanation of Claim 37 needs a refined state.
- The earlier genus-one rational conjecture has been refuted by Claim 37 at
  its first unverified coefficient: it predicts `529371962` at `n=12`, while
  the exact pattern-language sum gives `529371964`.
- Bounded orientation and chamber censuses are discriminators and certificate
  components only. Full `BIP-I` and the sharp second-extremal law remain open.
- A bounded audit of the four reported manuscript gaps is recorded in
  `manuscript gap adjudication`.
  None is claim-threatening.  `lem:fixed-quotient-partner` and
  `thm:pretorsion-gandhi` have genuine but short proof-completeness omissions;
  the end of `thm:image-middle` has a wrong citation with an immediate direct
  replacement argument; and the duality concern is an exposition issue, not a
  mathematical gap.  The manuscript should receive the first three local
  repairs before being called proof-complete, but no theorem needs to be
  weakened or withdrawn.
- The later G5--G7 findings and the partial fresh read at commit `c0f4a8e1` are
  audited in
  `later manuscript gap adjudication`.
  G6's binomial substitution and G7's three-step Gandhi hinge are correctly
  repaired.  G5 remains a genuine local proof omission: Krull--Schmidt alone
  does not reduce submodule closure to indecomposable submodules of
  indecomposables, although the required reduction is true in equioriented
  `A_n` by the chain of kernels in an interval module (or directly from
  `prop:staircase`).  The G2 repair also says incorrectly that the sentinel
  value `s_j(beta)` is unchanged under restriction when no row has cutoff
  `j-1`; only the compatibility test is unchanged.  Neither issue threatens a
  theorem, but both need a short proof repair before the manuscript is called
  proof-complete.
- The same fresh reader has so far recorded one new `[gap]`: the abstract says
  the relative universal properties concern morphisms which do *not* factor
  through the middle, while the introduction and Definition 3.1 correctly use
  composites which *do* factor through it.  This is a one-clause mathematical
  error in the abstract, not a theorem-proof gap.  The fresh continuous read is
  still incomplete, so it supplies no whole-paper verdict yet.
- A publication-readiness audit on 2026-08-24 ran the three checks no earlier
  cycle had run -- a proof audit of every numbered result, a citation audit
  against the local sources, and a from-scratch computational verification --
  and is recorded in
  `publication-readiness audit`.
  **No fatal and no serious error.** No theorem needs weakening, no table value
  is wrong, and every enumerative and structural claim reproduced from scratch,
  including both count tables through `n=5`, the equality of the trace-reject
  and cutoff criteria over all `((n+1)!)^2` pairs, the three Gandhi
  recurrences with the divided difference verified exact, the refined
  trivariate identification, the Catalan corollary, and every lattice formula.
  The referees extended both sequences two indices further
  (`abs(PT(A_7))=28820619=g_18`, `abs(LI(A_6))=198272=H_15`) and confirmed
  that the collective-generation hazard of `docs/PROJECT-FOUNDATIONS.md` is
  not silently exploited anywhere in the manuscript.
  What the audit did find, and what is now repaired: one citation that does not
  exist -- `[CampaniniFedele, Theorem 3.4]`, which is Theorem 4.2 in the
  published version cited -- an off-by-one `[FFG, Definition 2.5]` that is
  Definition 2.6, a `[PilaudPlumbing, Section 1]` locator pointing into a
  paper with no numbered sections while also crediting Pilaud with an index he
  never states, a CFY locator covering only half the imported statement, an
  artin-algebra generality attributed to CFY that is not theirs, and eleven
  under-justified proof steps. `[Kreweras, Corollaire 4.2]` could not be
  checked: the source is not in `references/`. Its content is standard and is
  verified computationally here, but the locator stands unverified.
  The exposition gates were rerun on top of the audit: a third editorial pass
  (necessity PASS; twelve objective precision findings, all repaired,
  including one statistic written two ways across the paper's central
  comparison) and two further delta regressions, the closing one passing all
  eleven criteria over 23 regions with no defect in any region. Novelty was
  not assessed by any audit; a bounded check of the local corpus found nothing
  contradicting the manuscript's conservative claim.
- Two further forward-blind reads followed the exposition pass (2026-08-22):
  run 5 over the whole manuscript (37 segments, 255 entries, 43 flags, 16
  findings) and run 6 over the rewritten front matter alone (6 segments, 36
  entries, 16 flags, 11 findings), with one delta-regression pass between them
  (28 clusters, 26 pass, 1 fail, 1 untestable).  Run 5 caught two errors of
  justification the exposition pass had itself introduced -- the Weyl group of
  type `A_n` named as the symmetric group on `n+2` letters instead of `n+1`,
  and "By Krull--Schmidt" offered for a reduction that needs the manuscript's
  own uniseriality chain argument -- and an abstract which stated the
  pretorsion universal property backwards.  All three are repaired, along with
  the remaining findings of both reads.  The manuscript now stands at 35 pages
  with all five gates passing.  A full continuous read of the body sections is
  the natural next cycle, since run 6 covered only the front matter.
- An online source and novelty check on 2026-08-24 closed the three items the
  publication-readiness audit left open, and is recorded in
  [`online source and novelty check`](notes/2026-08-24-134429-online-source-and-novelty-check.md).
  **One further nonexistent locator, now corrected.** `[Kreweras, Corollaire
  4.2]` does not exist: Kreweras 1972 numbers results globally, Theorems 1--6
  and Corollaries 1--4 across seven sections, so its Section 4 holds Theorem 4,
  Corollary 1 and Corollary 2, and the Catalan total is `Corollaire 2`.  The
  global scheme was confirmed independently of the translation used to read
  the paper, by Armstrong's memoir citing `[Theorem 4]` for exactly the result
  the translation numbers Theorem 4.
  Every other locator was re-checked against the version the bibliography
  names rather than the local copy, and all are correct.  That distinction
  mattered once: the local `.tex` of Campanini--Fedele is a stale preprint
  whose Section 3 ends at Corollary 3.4, while the published version has
  Proposition 4.1 and Theorem 4.2; the manuscript cites the published
  numbering.
  **Novelty: no priority conflict** (superseded by the 2026-10-28 citation
  audit below; it is no longer a valid attribution assessment).  arXiv returns
  24 papers mentioning
  pretorsion, and the only representation-theoretic ones are the four already
  cited; OEIS has no pretorsion entry, and neither Genocchi sequence carries a
  comment about subcategories or module categories.  The manuscript's
  conservative claim stands.
  Two neighbours resolved in opposite directions.  Feigin's degenerate flag
  varieties and Cerulli Irelli--Feigin--Reineke's quiver Grassmannians attach
  median Genocchi numbers to type `A`, but the *normalized* ones,
  `1, 2, 7, 38, 295`, not the manuscript's `H_{2n+3} = 1, 2, 8, 56, 608`; the
  sequences differ, so no citation was added.  (Corrected 2026-10-28: the
  polynomials differ only by the factor `(1+q)^n`, so a citation is needed;
  see the citation audit below.)  Enomoto--Sakai, by contrast,
  prove the torsion analogue of the image-middle theorem -- over an artin
  algebra the subcategories `T cap F` with `T` a torsion class and `F` a
  torsion-free class are exactly the IE-closed ones -- and were uncited.  That
  is now cited in the introduction with the difference stated.
- An owner-directed shape change and full revision cycle ran on 2026-08-25/26
  and is recorded in
  `ACTIVE.md`.  The owner reopened shape, and decisions S1--S11
  fixed a *minimal* general layer (four existing thread claims, not new
  mathematics), five lettered theorems A--E, and general-theory-first section
  order.  Two later owner batches amended it: S10 was reversed, so the
  intrinsic characterization of pivot-freeness is now Proposition 8.3 with
  Lemma 8.2 behind it, verified by brute force for `n <= 5` against all
  `3, 17, 155, 2073, 38227` pretorsion theories; `R_image` and `R_pre` were
  retired; the Campanini--Fedele construction was cut from the introduction
  rather than repaired; no concluding section was added; and commutative
  diagrams were added where objects and morphisms accumulate, six of them in
  Section 2.
  **Five independent reads in one cycle.**  A continuous first read
  (cold-reader-A, 41 segments, 344 entries, 44 flags) and a skeptical
  editorial pass (cold-editor-A) came first.  The bounded revision then
  changed the title, the abstract, and Theorem B -- structural front matter --
  so the writer contract forced a *second* full continuous read rather than a
  delta: cold-reader-B, 42 segments, 330 entries, 60 flags, one `[gap]`, 22
  findings.  Two delta regressions closed the cycle, 24 clusters (23 pass, 1
  untestable) and 3 clusters (all pass).
  What the second read caught that the first two had not: the imported
  Ingalls--Thomas bijection is stated for *finitely generated* torsion classes
  while Corollary 6.6 counts all torsion pairs, with the representation-finite
  bridge unstated; a proof by contradiction in Theorem 9.5 whose supposition
  was never announced; the non-monotonicity chain of Section 9.3 displayed
  without saying its three pairs are pretorsion theories; and the same
  misattributing grammar in the compatibility criterion in both the
  introduction and Theorem 5.4.  All are repaired.  The first delta then
  caught a defect the repairs themselves introduced: the rewritten Section 3
  opening had dropped the finiteness hypothesis under which Corollary 3.10(2)
  is proved -- the same hypothesis the editorial pass had already restored
  once in the front matter.
  Two bibliographic entries were corrected against curated sources rather than
  from memory: Barsky is a seminar expose (8e annee 1980/81, Expose no. 34,
  13 pp.), not volume 34 pages 1--13, and Carlitz is 1972 in `K. Norske
  Vidensk. Selsk. Skr. (Trondheim)`, not 1971.  Four classical Genocchi
  references (Gandhi, Carlitz, Riordan--Stein, Barsky) and Edelman--Jamison
  were added, the last because the first read found the convex-geometry
  vocabulary had no classical entry point in the bibliography.
  Manuscript stands at 42 pages, all gates passing.  Residual gaps, including
  the material added after the editorial pass and three surviving letter
  reuses, are listed in `ACTIVE.md`.
- A citation audit of revision `2e1513782` (2026-10-28) is recorded in
  `citation audit`.
  It replaces the 2026-08-24 novelty assessment above.  Auslander--Smalo
  already prove that a subcategory is image-closed iff `C = Gen C cap Cogen C`
  [Prop. 4.10(i)], construct image closure [Prop. 4.3], and give the
  minimal-cover theory from which the finite smallest-generator statement
  follows [Thm. 2.3, Cor. 2.4].  The pretorsion realization of image-closed
  subcategories remains the paper's own contribution; no checked source
  states it, but the audit certifies no originality.  The image-closed size
  enumerator equals `(1+q)^n` times Han--Zeng's normalized `c_{n+1}(q)`, which
  Feigin identifies with a reversed Poincare polynomial of a degenerate flag
  variety.  Further findings: Facchini--Finocchiaro--Gran Prop. 3.9 for
  reconstruction, Edelman--Jamison Thm. 5.1 for finite convexity, the
  published FF locator (Appendix, Def. 5.3), Barsky's role (another proof,
  not independent), and Carlitz's year (catalogue says 1971, no. 9; the
  2026-08-26 correction to 1972 followed a secondary bibliography).
  Status **blocked** on originals that could not be read: Gandhi, Carlitz,
  Riordan--Stein, Dumont--Randrianarivony, Edelman (1980), Bourn--Gran, and
  the journal layout of Han--Zeng (first kind).
  Owner direction (2026-10-28, this manuscript, answering whether to send
  the audit to the writer as one revision batch and update this ledger;
  verbatim): "yes".
  The writer applied it in `a8d767b88` with
  `revision batch`:
  13 findings repaired, the optional C3 omitted, and B3 set provisionally to
  1971 pending the original.  New remark `rem:normalized-image` states the
  normalization with Feigin, Cerulli Irelli--Feigin--Reineke and Bigeni.
  Coordinator rebuild: 33 pages, no undefined references or overfull boxes.
  No independent review has read the revised attribution passages yet.
