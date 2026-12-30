# Extreme internal weights obstruct every fixed-tensor mixed lift

Date: 2026-10-27 14:46:38 JST
Agent: /root/dg_realization, with /root contributions attributed below; promoted by /root.

Constructing provenance: `/root/dg_realization` developed the extreme-weight
argument while attacking the mixed A/C diagram; `/root` independently found
the same direction and strengthened it to preservation of the highest
nonzero Ext degree for every internal-weight strand. The proof below records
that joint development. The parameter-uniform JS cross-Ext formula and its
explicit resolutions are the existing work of `/root/canonical_engineering`.
All new arguments are `proved/agent`, without an independent audit or owner
check. There is no new native computation in this file.

The mixed diagram does not provide an escape over the fixed tensor ring.
More precisely, every graded coefficient-free lift of a finite direct sum
of the JS syzygy modules retains an explicitly bounded nonzero high Ext
tail. A hypothetical self-orthogonal ungraded lift is gradable and hence
also excluded. This does not assert that every such lift has nonzero first
self-Ext: rigidity alone is compatible with a nonzero higher tail.

## 1. The graded flat descent lemma

[The joint strand-descent theorem](2026-10-27-144638-graded-flat-descent-of-arc.md) proves the following
statement. Let B be split commutative local Artinian over k, let R be
finite free over B and nonnegatively graded with R_0=B, and let M,N
be graded and B-free. For each internal degree j, the Hom complex is
homotopy equivalent to a bounded minimal complex F_j of finite free
B-modules with

    rank_B F_j^n=dim_k Ext_(R/m_B R)^n(M/m_B M,N/m_B N)_j.

Its last nonzero term has nonzero cohomology with exactly that many
minimal B-generators. Consequently the largest nonzero Ext degree is
preserved on reduction, both in each strand and after taking all
internal degrees. The proof uses the normalized relative bar resolution
and finite cancellation of unit entries, not an infinite perturbation
series. The quantitative application below uses this same last-term
argument.

## 2. Quantitative JS statement

Let G be the twelve-dimensional Jorgensen--Sega graded Gorenstein ring,
with parameter alpha of infinite multiplicative order. Set

    D(a)=[[x1,a*x3],[x4,x2]],
    U_s=coker D(alpha^s).

Normalize the two generators of U_s to degree zero. Then

    H_(U_s)=2+8t+2t^2.

Suppose the fiber of a graded B-free R-module M is

    V=direct_sum_(ell=1)^r U_(s_ell)(d_ell),               (4)

where a shift by d multiplies the Hilbert polynomial by t^d. Assume
r>0, and put

    D=max(s_ell)-min(s_ell),
    d_+=max(d_ell), d_-=min(d_ell), W=d_+-d_-,
    r_+=number of ell with d_ell=d_+,
    r_-=number of ell with d_ell=d_-.

The existing cross-Ext calculation says that for n>=D+2 every ordered
pair of unshifted summands contributes exactly eight dimensions, all
in internal degree 1-n. After the shifts in (4), its degree is

    1-n+d_target-d_source.

Therefore the largest nonzero internal degree of Ext_G^n(V,V) is

    j_n=1-n+W,

and the dimension in that degree is exactly 8*r_+*r_-. At any higher
cohomological degree m>n, the largest internal degree is
1-m+W<j_n. Hence the minimal B-free complex F_(j_n) of section 1 has
its last nonzero term in degree n, of rank 8*r_+*r_-.

The last-free-term argument proves the precise formula

    mu_B(Ext_R^n(M,M)_(j_n))=8*r_+*r_-,   n>=D+2,         (5)

where mu_B denotes the number of minimal B-generators. In particular

    mu_B Ext_R^n(M,M) >= 8*r_+*r_- >=8,    n>=D+2.        (6)

There is no condition on the size or Loewy length of B, no condition on
the first-order extension classes, and no bound on module multiplicities.
R need not be the fixed tensor ring: any finite free positively graded
B-algebra with R_0=B and fiber G satisfies this conclusion for graded M.

The maximum here concerns the grading shifts d_ell, while D concerns
the distinct syzygy indices s_ell. They serve different purposes and
must not be conflated. If all grading shifts coincide, the bound is
8*r^2. The term n>=D+2 already suffices: incoming maps need not be in
the uniform cross-Ext range, since their entries in F_(j_n) are minimal
regardless. Only the outgoing and later terms must vanish in that weight.

## 3. Ungraded modules and the precise rigidity distinction

Let M now be an ordinary B-free module over the same positively graded
R, with ordinary fiber a nonzero finite direct sum of U_s. If

    Ext_R^1(M,M)=0,

extend scalars to an algebraic closure K of k. Finite-dimensional Ext
base change preserves this vanishing. The Amiot--Oppermann rigid-
gradability corollary gives M_K a grading for the existing grading on
R_K. Because B_K has degree zero and M_K is free over B_K, homogeneous
lifts of a basis of its fiber give a homogeneous B_K-free basis.

The graded fiber decomposes as shifts of the U_s. This uses their
absolute indecomposability, the graded Krull--Schmidt decomposition,
and uniqueness up to shift of a grading on an ordinary indecomposable
module, as recorded in the previous graded-summand argument. The
ungraded index spread remains D.

Apply (6) over K and then finite Ext base change. In particular

    dim_k Ext_R^n(M,M)>=8 for every n>=D+2.                (7)

Thus every such M satisfies a dichotomy: either its first self-Ext is
nonzero, or every self-Ext group in degrees n>=D+2 is nonzero. There is
no self-orthogonal lift. The argument does not rule out a rigid module
whose higher self-Ext is nonzero.

The scalar extension does not impose a characteristic restriction.
B_K remains local because B is split with residue field k, and the
infinite order of alpha is unchanged. Formula (5) retains its stronger
grading-dependent form when a grading has been chosen; (7) is the
field-independent ordinary statement.

## 4. Consequence for the attempted mixed construction

For the concrete coefficient ring

    B=k[v,x,y,z]/(v^2,z^2,xy,vx+beta*xz,vy+yz,
                 vx+y^2,vy-x^2),

and R=G tensor_k B, all mixed A/C grids are included, as are arbitrary
nontriangular actions and every higher coefficient correction. Their
underlying module need only be B-free with the specified fiber. The
ring R is Frobenius over B, so every B-free module already satisfies
Ext_R^i(M,R)=0 for i>0. Thus the obstruction concerns exactly the
remaining self-Ext requirement, without discarding the regular-target
condition. The
new weight-zero classes can produce genuine degree-minus-one quadratic
terms, but such terms cannot cancel the last free term of each
appropriate internal-weight strand. Thus an acyclic high Hom tail is
impossible for a gradable output; a self-orthogonal output would have
to be gradable.

More broadly, [the strand-descent theorem](2026-10-27-144638-graded-flat-descent-of-arc.md) applies to an arbitrary
B-free module over this tensor ring. The existing short-Gorenstein
ARC result applies to G, so all B-free ARC candidates over R are
excluded, not just the JS mixed fibers. This is a relative assertion:
it does not establish ARC for arbitrary R-modules that are not B-free.

The meaningful next change must therefore leave at least one of those
hypotheses. Within the coefficient-free approach, a coupled ring
deformation must destroy every relevant nonnegative grading having
coefficient ring B in degree zero; merely adding new coefficients to
homogeneous G-relations remains inside the obstruction. Alternatively
one must use a nonfree coefficient module outside the previously
excluded filtrations. Middle-weight comparison maps remain useful for
such ring deformations, but another fixed-tensor A/C matrix calculation
cannot provide an ARC witness.

## Source and provenance locators

- Cross-Ext and absolute indecomposability: the constructing proof in
  `threads/commutative-auslander-reiten/notes/2026-10-27-142129-bounded-fiber-extensions-and-isotypic-lifts.md`,
  especially the cross-Ext formula and ordinary Hom formula. This is
  the canonical agent's existing proof, without a new independent audit.
- Original JS ring and complete resolution: Jorgensen--Sega,
  *Nonvanishing Cohomology and Classes of Gorenstein Rings*,
  arXiv:math/0306001v2; local source
  `references/items/arxiv/math-0306001v2/source/arxiv-source.tex`,
  lines 483--499 and 542--578 respectively.
- Rigid gradability: Amiot--Oppermann, arXiv:1010.1129v1;
  `references/items/arxiv/1010.1129v1/source/arxiv-source.tex`,
  algebraically closed field convention at line 264, and the corollaries
  on open orbits and rigid modules at lines 478--497. This is the
  previously identified exact literature input, not a new attribution.
- Graded summands and ordinary indecomposability:
  `threads/commutative-auslander-reiten/notes/2026-10-27-142810-graded-diagonal-and-koszul-summands.md`
  and the decomposition argument in
  `2026-10-27-142810-exceptional-diagrams-and-surviving-self-ext-tails.md`.
- Existing ARC for the Gorenstein fiber: `classical-conjecture-campaign`
  claim 85, for every split commutative local Gorenstein algebra with
  radical fourth power zero. Its `proved/agent` provenance is inherited;
  this note does not independently audit that result.

## Canonical implications

All fixed-tensor mixed lifts of the JS syzygy family fail self-orthogonality,
including arbitrary extension classes and all coefficient orders. The
graded statement has the stronger numerical bound (5). This is compatible
with rigidity in degree one and does not assert that such rigid lifts
cannot exist.
