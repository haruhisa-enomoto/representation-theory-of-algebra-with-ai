# One map of complexes and a module in the lowest degree

Date: 2026-12-25T16:13:33+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

The [cycle of complexes](2026-12-25-155402-a-cycle-of-complexes-for-a-one-sided-ext-calculation.md)
works also for a **complex** of bimodules, even without
a derived equivalence on the whole module category.
The recipe for the new ordinary algebra is still
one map between complexes. Put the initial module
in the lowest degree. This leaves all its ordinary
endomorphisms unchanged. Moreover, for many steps of
its resolution, there are no maps in any degree
from the module to the projectives occurring there.

We use this to carry out the [all-field construction
with one first self-extension](2026-12-25-160720-one-comparison-on-the-projective-line-over-every-field.md)
by precisely the same [ordinary cube](2026-12-25-153639-a-tensor-cube-with-a-source-and-a-sink.md)
as for a moving Kronecker point. The algebras and
modules are finite-dimensional over a field k.
Use cochain complexes and finite left modules.
The cited repository results have status proved/agent.

## 1. A rule for an arbitrary complex of bimodules

Take an ordinary algebra C, a finite complex W of
C-bimodules and a C-module X of projective dimension p.
Let T=W⊗ᴸ_C−, X_j=TʲX. Brackets denote graded
derived maps. Assume

    [X,X]=k·1 ⊕ k·x,      |x|=a>0,         dimₖ eX=1,
    [X_j,X]=0                                 for j>0,
    T:[X_j,C] → [X_{j+1},W] is invertible     for j≥0.                   (1)

Here e is an idempotent. The last condition holds
if a left adjoint to T returns each X_{j+1} to X_j
by the counit. There is no test of maps from X to X_j.

Translate W to degrees [0,w]. This just shifts each
X_j and preserves (1). Put

    h=p+w,             b=max(h,a+1),          n=3b,           d=n+1.

Define R to be the ordinary algebra with modules

    a complex Y of C-modules in degrees −d,…,0
    and one chain map   W[d] ⊗_C Y → Y.                                 (2)

Here the tensor is the actual tensor of complexes.
Morphisms are chain maps respecting the extra map.
The map can only use the highest w+1 terms of Y
as inputs and the lowest w+1 as outputs, since
W[d] occupies [−d,−d+w]. In particular any second
application is zero. For w=0 this amounts to a
cycle with all consecutive composites zero.

Let M be X placed in degree −d, with extra map zero.
There is a line at e in this degree. We will prove

    [M,M]=[X,X],               Ext^{>h}_R(M,R)=0,
    [M,P_j]=0                  for 0≤j<d                                (3)

for the terms P_j of a minimal projective resolution
of M, including degree zero among the tests in the
last line.

**Conclusion.** Form the cube from (R,M,e). Thus add
the source and sink of §5 of the cube note, and
use its N,F. With these n and a the inclusion from
any nonsplit sequence

    0 → F(ΩⁿN) → Z → Ω^{n+2a}N → 0

violates ARC. The space of extension classes is a
line. In particular the recipe takes the original X
as a module over (2). The only ordinary syzygies
needed in the recipe are the ones in the cube.

## 2. Maps out of the bottom

For the proof put J=W[d] and S=C⋉J, a dg algebra with
square-zero ideal. Formula (2) is precisely the category
of dg S-modules in these degrees. This is the
[finite line of a dg algebra](2026-12-16-103232-the-finite-line-is-a-semiorthogonal-extension-by-disks.md#1-the-top-and-the-bottom).
In detail, repeat each homogeneous operator r of S
in the degrees where it can act and include differential
arrows δ of degree one. Impose the multiplication rules,
δ²=0 and

    δ r = ∂r + (−1)^|r| r δ,

with paths leaving the interval set to zero. This is
a finite-dimensional algebra. Any word reduces to a
sum of a single operator and an operator followed by
δ, using linearity in each layer. These generators
give exactly the C-action and the chain map of (2),
since two applications of that map are already zero
for degree reasons.

For any Y in (2) one has

    Extⁱ_R(M,Y) ≃ Hom_{D(S)}(X[d],Y[i])                  for i≥0.        (4)

Here the J-action on X is zero. This is the bottom
version of the comparison on the line. To recall the
proof, degree zero on both sides consists of C-maps
from X to the kernel of δ at the bottom, using the
nonpositive t-structure on the right. The injectives
coinduced at layers above the bottom are acyclic on
the right, and those at the bottom represent DS
shifted by [d], where D is field duality. These facts
follow by dualizing the projective columns, reversing
the line. The column at zero represents S. The
column representing evaluation in degree j<0 has
a basis in pairs r,δr from each basis element of
S^i with j+i≥−d, giving a contractible complex of
vector spaces. This is the [column and row basis](2026-12-12-163836-placing-the-square-zero-ideal-below-the-starting-resolution-gives-the-module-directly.md#2-the-degree-gap-and-ordinary-ext).
In particular all positive maps on the right into
the injectives are zero. Shifting along an ordinary
injective resolution proves (4).

The ideal triangles and the [regular-dual argument](2026-12-25-143954-one-positive-self-extension-on-the-orbit-over-every-field.md#1-what-to-ask-of-the-orbit)
give, with bars for inflation and restriction
implicit on the second result,

    [bar X,bar X]_S = [X,X]_C,      RHom_S(bar X,S) ≃ RHom_C(X,J).

Only (1) is needed. Indeed write Y_j=X_j[jd] after
the normalization of W, so Y_{j+1}=J⊗ᴸ_C Y_j and
all Y_j have no positive cohomology. The triangles
are

    bar Y_{j+1} → S⊗ᴸ_C Y_j → bar Y_j → .

On mapping to bar X only the j=0 middle term has
nonzero maps by (1). On mapping to S the middle term
gives tests into C and J. The restriction of the
C part to the first term followed by projection to
the ideal is the isomorphism of (1) with shifts.
The J part gives zero, by the zero product. Thus
projection onto J identifies the dual of bar Y_j
with RHom_C(Y_j,J) in every degree, by simultaneous
induction from the uniform lower bound −d on maps
to S, as in the cited proof. Both arguments use
derived induction. They require no flatness of the
terms of W.

Apply (4). We get the asserted self-Ext. Against
columns below the top we get zero in **all** degrees.
Against the top column we get

    RHom_C(X,J)[−d] = RHom_C(X,W),

of top at most h. Finally a projective column can
reach at most one layer higher than its generator.
Consequently P_j for j<d uses only columns below
the top, starting with a cover in degree −d. Indeed
at each step the kernel is supported at most one
layer higher and has a projective surjection using
only those layers. This proves (3).

## 3. Two ways to finish the comparison

The bound of [the cycle proof](2026-12-25-155402-a-cycle-of-complexes-for-a-one-sided-ext-calculation.md#3-the-bound-needed-by-the-cube)
is immediate. In finite-component Hom, filter by the
positions of the target resolution. A position j has
top ≤h−j, and vanishes altogether for j<d by (3).
By finite truncations and directed union,

    top I_R(M,M) ≤ h−d ≤ −2a−3.

Here is also a way using only ordinary Ext from (3)
onwards. In that argument one needs the rows of
Extⁱ from a module to a projective resolution to be
exact through position n−2, ending with position 0
and zero after it. We explain the effect of the
source and sink in the cube.

* Add the source first. Write A for the new algebra,
  U=(k,M,1), U→S for the quotient to the new simple,
  i for inclusion from R with zero at the source, and
  r for restriction. We have [U,U]=[M,M] by the
  adjunction to r. The kernel of U→S is iM and the
  source projective maps onto S with kernel i(Re).
  Write D_j for the terms of a projective resolution
  of U obtained by horseshoe from these resolutions
  of iM and S. Then [M,rD_j]=0 for j<d by (3),
  since rD_j only adds copies of Re in the first
  two positions and e is at the bottom. It follows
  that [U,D_j]=[S,D_j] there. These latter rows are
  exact everywhere. Indeed Hom(S,A)=0 by the definition
  of the source, and Ext¹(S,D_j) is the cokernel
  of the injection from the source space of D_j
  into e rD_j. On the whole resolution this injection
  is an isomorphism in homology by the definition of U.
  All higher rows vanish.
* Adding the sink gives the injective L and its
  quotient E as in the cube. The rows of L against a
  projective resolution of E have the homology of
  those for U against its resolution. In detail, in
  each projective term the submodule at the sink is a sum of the sink
  simple P. Testing out of L gives a short exact
  sequence of graded spaces as in [the row calculation
  after deletion](2026-12-25-141041-delete-one-corner-of-a-square-and-take-one-inclusion.md#rows-after-deletion),
  since the U rows are exact at zero. On the whole
  resolution of E these submodules form a split
  acyclic complex since E has zero at the sink.
  The quotient rows are the indicated U rows by
  restriction and adjunction. Testing out of E in
  place of L only adds the rows out of P via the
  short exact sequence P→L→E. In degrees ≥2 the
  rows coincide. In degrees 0,1 the intervening
  Hom(P,−) row is acyclic. For clarity, Hom(L,J)=0
  for every projective term J in the first d positions
  if one uses a minimal resolution. Indeed Hom(L,P)=0
  and Hom(U,r′J)=0 there, where r′ forgets the sink.
  Restriction takes such a resolution to a projective
  resolution of U with no extra nonzero contractible
  summands, since it preserves radical maps between
  the surviving projectives. The latter Hom vanishes
  by the first step and passage to direct summands.
  Thus the change in degree 1 is by an exact row and
  degree 0 is zero through the required positions.
* For L⊠L the rows after corner deletion are exact
  in that range by the same linked row calculation
  with two factors and input U. For N=L⊠L⊠E the
  ordinary rows are therefore exact by the last
  factor. Those after F are exact by the first two.
  Here tensoring nonnegatively indexed rows and
  summing along finite diagonals preserve exactness
  in the stated range over k.

Now use the [elementary splicing criterion for an
inclusion](2026-12-25-141041-delete-one-corner-of-a-square-and-take-one-inclusion.md#2-how-to-obtain-the-inclusion)
with the two Ext lists of the [cube](2026-12-25-153639-a-tensor-cube-with-a-source-and-a-sink.md#2-the-two-ends-of-the-third-coordinate).
Its regular bounds are at most 3b=n as in the cube
proof. The projective dimension of M is infinite by
(3), since otherwise the last term of a minimal
resolution would occur at index ≤h and receive
nonzero Ext. Restriction across the source and sink
preserves projectives, so E and hence N have infinite
projective dimension too. This proves the conclusion
a second way.

## 4. The input over every field consists of ordinary modules

Use the [diagram with a pencil in the last relation](2026-12-25-160720-one-comparison-on-the-projective-line-over-every-field.md#1-the-diagram).
Here is a choice of generators which puts **both**
the coefficient algebra and all the weights in degree
zero. Write 𝒪(i) for the indicated twist on the line
and [−1] for a cohomological shift. Use

    block P              𝒪(1)[−1], 𝒪(2)[−1]
    blocks E,H           k at each
    block Q              𝒪, 𝒪(1).

Induce from the blocks into the category of diagrams.
Let A be the opposite algebra of endomorphisms of
this sum of six objects. We show that their entire
graded endomorphism space is in degree zero. This
specifies A by ordinary linear operations on perfect
complexes, including the composition rule. The
diagram category is its derived module category,
since the objects generate and one may truncate
their dg endomorphism algebra at zero and pass to H⁰.

Here are the details. The two bundles at either end
give the Kronecker generators by the Euler sequences
and their graded Hom. In the construction using
arrow bimodules, a path from one block to the next
is evaluated on the indicated source generator
and then tested out of the target generator. This
is adjunction for the inductions. For the arrows
to E, put i=1,2 for the source index. Their spaces
are the duals of

    RΓ𝒪(−i)[1],      RΓ𝒪(−i−1)[1],       RΓ𝒪(−2i)[1]

for p,α,u respectively. In each case only degree
zero can occur. For the arrows out of H the spaces
are RΓ𝒪(−j) and RΓ𝒪(1−j) on q and β for target index
j=0,1. Again only degree zero occurs. All paths
across intermediate blocks are tensors over scalar
vertices.

It remains to check the four relations. They run
directly from P to Q. Before the shift for the
homotopy, the representing functors of the P input
are respectively

    P,           P(1),           f*P,             (f*P)(−1).

Thus after including the relation letter, which
is placed in degree −1 and cancels the source
shift, the four entries from i to j are

    RΓ𝒪(i−j),     RΓ𝒪(i+1−j),    RΓ𝒪(2i−j),      RΓ𝒪(2i−1−j).

These too are concentrated in degree zero. Indeed
even the smallest twist in this list is nonnegative.
Quotienting the full path complex by the ordinary
paths leaves exactly these last entries,
since each relation uses the two extreme blocks.
The long exact sequence proves concentration in
degree zero, without a choice of splitting of the
extension of path spaces. In particular using a
direct sum with the naive multiplication on this
last list is unnecessary. The algebra A is directed
with six scalar vertices.

In fact gl.dim A≤2. The two simple inputs at P
are 𝒪 and 𝒪(1)[−1], and the two at Q are 𝒪 and
𝒪(−1)[1], by evaluation on the chosen generators.
These and the scalar simples, each extended by
zero, exhaust the list. In the vertex, arrow and
relation formula for derived maps between them the
vertex columns stop at degree one by heredity.
Arrow terms before their column shift stop at
zero. This follows by taking maps from the two
P inputs to 𝒪,𝒪(−1), or from their pullbacks
to 𝒪, and similarly for the two Q targets and
their twists by −1 out of 𝒪. Relation terms also
stop at zero before adding two. Indeed in maps
from the four functors just listed to either Q
simple, the only pairs with neither object shifted
use 𝒪,𝒪(1),𝒪(−1) as sources and 𝒪 as target.
Their first Ext groups vanish. Every other pair
has one or both shifts lowering the bound to zero.
This proves the claim by the simple filtrations.

Evaluation on a weight L_m uses the two spaces

    RΓ𝒪(−m−i)[1],                RΓ𝒪(m−j)

and the two scalar lines. All are in degree zero
for m≥0. The A-modules on the two Kronecker blocks
are the preinjective and the preprojective

    k^{m+1} ⇉ k^m,                 k^m ⇉ k^{m+1},

respectively, by dual multiplication and
multiplication on binary forms. At m=0 these are
two simples. In particular L₀ has dimension four
with each occupied vertex a line.

Take C=Aᵒᵖ and X=D L₀. Use for W the bounded
complex of bimodules giving the dual of the
[corrected successor](2026-12-25-160720-one-comparison-on-the-projective-line-over-every-field.md#4-the-finite-adjunction)
in the sense of conjugating its functor by k-duality.
It is perfect by transport on the six generators
and smoothness. The preceding evaluation and
the mapping table there give all of (1), with a=1.
Moreover p=2, since in the reverse direction
Ext²_A(L₁,L₀)≠0. In particular gl.dim A=2.
With any W in degrees [0,w] use

    b=2+w,          n=3b,          d=n+1.

We have proved an ordinary construction over every
field from two Kronecker blocks, two scalar lines
and a map of complexes. The correction in W still
uses a finite lift on one side. Once W is given,
(2) and the cube involve no further change of
generators or dg realization.
