# The initial Betti gap as a quadratic dual-generator problem

Date: 2026-10-27T19:33:43+09:00
Agent: /root/structural_route; promoted by /root.
Status: new deductions below are `proved/agent`, not independently
audited or owner-checked. The initial-gap existence question remains
open. No novelty claim is made.

Universal left add(B)-approximations turn the unresolved initial Betti
gap over B_2 into an explicit construction problem. This note makes
that mechanism an exact equivalence, proves that every
possible input is gradable, and identifies extension constructions
which cannot produce the required defect. It does not prove that the
defect always vanishes.

## 1. Inputs and conventions

Throughout

    B=Q[v,x,y,z]/(v²,z²,xy,vx+2xz,vy+yz,vx+y²,vy−x²),

with standard grading and H_B(z)=1+4z+3z². Write m=rad B and
M*=Hom_B(M,B). A module is regular-orthogonal if Ext_B^i(M,B)=0
for every i>0. All modules are finite.

The existing claim 55 and its source-supported proof in
[the coefficient layer note](2026-10-27-185816-exact-zero-divisors-and-coefficient-coupling.md),
Section 5, give the following input. For a nonfree regular-orthogonal
N, put t=beta_0(N), u=beta_1(N), and K=Omega N. Then

    K has layers (u,3u),
    beta_i(N)=u for i≥1,
    N has radical layers (t,4t−u,3(t−u)).                 (1)

The source statement is Ringel–Zhang, Theorem 1.4(1),
[arXiv:1912.02081v6](https://arxiv.org/abs/1912.02081v6),
`references/items/arxiv/1912.02081v6/source/arxiv-source.tex`,
lines 112–134, 168–174, and 305–314. It concerns torsionless
semi-Gorenstein-projective modules over finite-dimensional local
nonselfinjective algebras with residue field equal to the ground field.
It is applied to the syzygy K, not to an arbitrary possibly
nontorsionless N. The layer count in (1) is the earlier agent deduction;
it is used without a new audit.

Here a normalized two-layer module has a chosen grading with top in
degree zero and radical in degree one. Such a grading exists for any
module killed by m², by choosing a vector-space complement to its
radical. This is merely the usual grading of a module annihilated by
m². It does NOT assert invertibility of the special three-arrow map
`(x,y,v−z):top³→rad` used in the L-filtration notes.

Every normalized regular-orthogonal module with layers (u,3u) has
socle equal to radical: a degree-zero socle summand would be a simple
direct summand, contradicting positive regular-target Ext vanishing.

## 2. Linear resolutions and the graded dual

Let K be a normalized regular-orthogonal module with layers (u,3u),
where u>0. Its minimal resolution is linear, with rank u in every
degree. One can derive this directly from (1): the degree-one part of
the first kernel has dimension 4u−3u=u; its total number of minimal
generators is also u, so it is generated in degree one. Its radical
is the degree-two part. Repeat this argument with each syzygy.

Consequently

    H_(K*)(z)=u z+3u z².                                (2)

For an explicit calculation, in internal degree one the beginning of
the dual resolution is a map from B_1^u to B_2^u. Ext_B^1(K,B)=0
makes it surjective, leaving a kernel of dimension u. In degree two
every top-to-socle map is B-linear, giving dimension 3u. There are no
degree-zero maps: a unit in the image of a map K→B would split off B,
which is incompatible with m²K=0. There are no other degrees.

Set

    E=(K*)_1,
    d(K)=dim_Q((K*)_2 / mE).                             (3)

Thus dim E=u and the minimal number of generators of K* is
`u+d(K)`. The possible extra generators are precisely quadratic maps
from the top of K to soc B. Formula (2) alone does not rule them out.

## 3. Linear evaluation detects every torsionless K

Suppose in addition that K is torsionless. Choose a basis f_1,…,f_u
of E and form

    e:K→B^u,    k↦(f_1(k),…,f_u(k)).                    (4)

This map is injective. Indeed every degree-two map in K* kills rad K.
Torsionlessness means that all maps K→B jointly separate elements;
therefore the linear maps alone separate rad K. Their evaluation on
rad K is an injection

    rad K→(soc B)^u

between vector spaces of equal dimension 3u, and hence is an
isomorphism. If e(k)=0, then e(mk)=0, so mk=0 by that injectivity.
Thus k lies in soc K=rad K, and again k=0.

This proof is why no additional injectivity test is hidden in the
construction below. In particular a torsionless K of this form always
admits a square linear embedding, even if its dual requires more than
u generators.

## 4. Exact construction and converse

Choose quadratic maps q_1,…,q_d whose classes form a basis in (3),
where d=d(K). Define

    f=(f_1,…,f_u,q_1,…,q_d):K→B^(u+d),
    N(K)=coker f.                                        (5)

Then:

* f is injective, by (4).
* f is a minimal left add(B)-approximation: its coordinates form a
  minimal B-generating set of K*.
* N(K) is projective-free and regular-orthogonal.
* beta_0(N(K))=u+d, beta_i(N(K))=u for every i≥1.
* Its radical layers are `(u+d,3u+4d,3d)`.

Here is the proof of the assertions not already immediate. Surjectivity
of the restriction map `(B^(u+d))*→K*` gives Ext_B^1(N(K),B)=0.
Dimension shifting gives all higher vanishings from those of K. The
image of f lies in mB^(u+d), so this free module is a minimal cover
and K is the first syzygy. The Betti and layer claims follow.

If the cokernel had a nonzero free summand, a corresponding split
projection from B^(u+d) onto B would vanish on f(K). Its coordinate
vector would be unimodular and would give a relation with a unit
coefficient among the chosen generators of K*. This contradicts their
minimality. Thus N(K) is projective-free.

Conversely, let N be any nonzero projective-free regular-orthogonal
B-module. By (1), K=Omega N is torsionless, regular-orthogonal, and
admits a normalized grading of layers (u,3u). Its actual inclusion
`K→B^t` is a left add(B)-approximation because Ext_B^1(N,B)=0.
It is minimal: a redundant coordinate after a free change of basis
would split a copy of B from the cokernel N. Consequently its
coordinate maps form a minimal generating set of K*.

Minimal free covers of K* are unique up to an invertible free change
of basis. Applied to the two coordinate generating sets, this
identifies the cokernel of the actual inclusion with the cokernel in
(5). Therefore

    N≅N(K),    t−u=d(K).                                (6)

In particular the initial-gap question is exactly the following:

    Does there exist a normalized torsionless regular-orthogonal K
    with layers (u,3u) for which d(K)>0?

No all-degree condition has been replaced by a finite Ext test in this
equivalence. On the construction side, regular-orthogonality of K is
an essential all-degree hypothesis.

## 5. Every projective-free input is gradable

There is no assumption that the original N in (6) is graded or rigid.
Nevertheless the homogeneous choice in (5) equips its cokernel with a
grading. Put the u target generators corresponding to the linear maps
in degree zero and the d generators corresponding to the quadratic
maps in degree minus one. Shift the normalized source K so that its
top has degree one. The map (5) is now homogeneous of degree zero.
Thus N is gradable and

    H_N(z)=u(1+3z)+d z^(-1)H_B(z)
          =d z^(-1)+(u+4d)+(3u+3d)z.                   (7)

Its minimal generators occur in degrees zero (u generators) and
minus one (d generators). The grading in (7) differs from the radical
layer grading in (1) when d>0; neither formula should be substituted
for the other. In particular (7) does not split a free summand from N:
the free-looking contribution is coupled through the quadratic maps
q_j, and Section 4 proves that the resulting cokernel has no free
summand.

## 6. Equivalent square-presentation architecture

Using only the linear evaluation (4), set C=coker e. After shifting
the source as in Section 5, C is normalized with layers (u,3u).
It has a linear constant-rank-u resolution, since its first syzygy
is K with its linear resolution. The restriction sequence gives

    Ext_B^1(C,B)≅Q^d, concentrated in internal degree one,
    Ext_B^i(C,B)=0 for every i≥2.                        (8)

To see the first formula explicitly, the restriction map from B^u
onto the normalized shifted dual of K has all of its degree-zero
part E in the image; its degree-one cokernel is exactly
`(K*)_2/mE`. There are no other components by (2).

Projection of the target in (5) onto its first u coordinates gives

    0→B^d→N(K)→C→0.                                   (9)

The injection on the left follows from injectivity of e. The extension
uses a basis of (8) and kills all of first regular-target Ext, while
the higher vanishings are already present. It is a precise universal
extension construction; the B^d in (9) is a submodule, not a direct
summand.

Conversely, any normalized C with layers (u,3u), a linear constant-rank
resolution, and the vanishings in (8) has a torsionless
regular-orthogonal first syzygy K. Its linear embedding is (4), up to
change of basis, and the construction (9) gives the desired initial
gap exactly when Ext_B^1(C,B) is nonzero. This formulation isolates
the missing compatibility: a first dual defect must coexist with an
exact constant-rank original resolution and all subsequent dual
exactness.

## 7. Constructions which preserve zero defect

Let D denote the class of normalized two-layer regular-orthogonal
modules K with layers (u,3u) and d(K)=0. Torsionlessness is not part
of this class definition; it is imposed separately when using (5).

The class D is closed under finite sums and homogeneous degree-zero
extensions. For such an extension

    0→K'→E'→K''→0,

the middle module is normalized two-layer with the sum of the two
layer vectors, and remains regular-orthogonal. Dualizing is exact,
because Ext_B^1(K'',B)=0. The two outer duals are generated in degree
one; lifting their generators in the exact graded sequence proves
that (E')* is also generated in degree one. Thus d(E')=0.

It is also closed under kernels of homogeneous degree-zero
surjections between its objects. Such a kernel stays
regular-orthogonal, by dimension shifting. A degree-one part outside
the radical generated by its degree-zero part would be a simple
direct summand, which regular-orthogonality excludes. It is therefore
normalized; the exact layer count gives the required ratio three.
Its dual is a quotient of the dual of the source, so is generated in
degree one.

This kernel assertion includes ordinary surjections up to module
isomorphism. Write an ordinary surjection as f_0+f_1, in degrees zero
and one. The map f_0 is surjective. Its radical map is surjective as
well, so choose a top-to-radical map theta in the source with
`f_0 theta=f_1`. Such a map is B-linear and has square zero. Then
`f=f_0(1+theta)`, identifying its kernel with that of f_0.

Finally D is closed under ordinary direct summands up to isomorphism.
The degree-one endomorphisms are top-to-radical maps and form a
square-zero ideal. As in Section 5 of [the mixed-filtration note](2026-10-27-151138-mixed-coefficient-extension-closure.md), an ordinary idempotent is conjugate to its degree-zero
part. Its graded summands inherit regular-orthogonality and linear
generation of their duals. Their two-layer ratio is three by (1).

These statements do not claim closure under arbitrary ordinary
extensions whose leading layers change, arbitrary cokernels, or
unrelated regular-orthogonal constructions.

### The known seeds have zero defect

For the positive JS modules L_a with a=2^s, s≥1, the known linear
maps to B are

    f=(v,y),    h=(x,(2/a)z).

The recorded Hom calculation and the all-degree regular-target
vanishing are in [the mixed summand calculation](2026-10-27-145619-free-and-nonreflexive-coefficient-summands.md) and [the extension-closure note](2026-10-27-151138-mixed-coefficient-extension-closure.md). Their degree-two part has
dimension six. For the additional generator test, use p=vx,q=vy,r=vz:

    vf=(0,q),    xf=(p,0),
    yf=(q,−p),   xh=(q,−p/a),
    zf=(r,−q),   vh=(p,(2/a)r).

Since a≠1 and a≠0, these vectors span both copies of soc B. Hence the
dual is generated by f,h in degree one and d(L_a)=0.
Every cyclic exact-pair quotient B/(ell) has dual (h), generated in
degree one when the pair is linear; this includes the changed seed in
[the exact-pair note](2026-10-27-185816-exact-zero-divisors-and-coefficient-coupling.md). Thus normalized extensions, the indicated kernels, and
ordinary summand extraction starting from these seeds cannot produce
the defect needed for (5), even when the resulting module lies beyond
the old fixed-L normalization.

## 8. Why the exceptional JS parameter does not supply C

The parameter orbit reaching the exceptional value once is a natural
possible input for Section 6. With

    D_a=[[v,y],[a*x,z]],    L_a=coker D_a,

the matrix D_1 has image dimension seven: two independent linear
columns and a five-dimensional degree-two image. This is exactly the
rank-seven d_0^* in the primary JS source,
`references/items/arxiv/math-0410257v2/source/arxiv-source.tex`,
lines 426–455. Consequently

    H_(L_1)=(2,6,1),    H_(Omega L_1)=(2,5).

It is not the normalized C required in Section 6. Moreover
Ext_B^{≥2}(L_1,B) cannot vanish: that would make Omega L_1 a
torsionless regular-orthogonal module with top dimension two, forcing
its radical dimension to be six by (1), contrary to five.

At a=1/2, D_a itself has rank eight, but the next displayed matrix
D_(2a)=D_1 has rank seven. The missing relation is not harmless:
ker D_a has a two-dimensional degree-one part and six-dimensional
degree-two part, while multiplication of those two linear generators
spans only five of the latter dimensions. Hence beta_2(L_(1/2))=3,
whereas beta_1(L_(1/2))=2. Thus its first syzygy also cannot be
regular-orthogonal. A prospective first dual defect is paired with
an original-resolution defect at the next step.

More generally, when a=2^(-j), j≥0, the displayed sequence reaches
D_1 after finitely many steps. Before that point the rank-eight maps
give the expected exact segments; at the exceptional point additional
minimal relations are needed. It cannot give the constant-rank tail
required for (8). No assertion treats the defective displayed chain
as a free resolution.

## Work record and unresolved point

The surviving problem is to construct a torsionless regular-orthogonal
K with d(K)>0, or prove that none exists over B_2. The equivalence,
gradability, and closure results above are new constructing deductions
from the cited inputs. They do not settle that problem.

The task and the exceptional-parameter test were proposed by /root;
/root/structural_route constructed the arguments above. A single native
skew-matrix diagnostic was discarded before promotion. No numerical
output from that probe supports these assertions, and no data artifact
is part of this record.

## Canonical implications

Every projective-free regular-orthogonal coefficient module is gradable
with the displayed adjacent generator degrees. A module outside the
known two-layer inputs is obtained exactly by a positive quadratic
minimal-generator defect d(K) in the dual of a torsionless
regular-orthogonal K. The normalized extension, kernel and summand
operations above preserve zero defect; the exceptional JS orbit also
fails. Neither a positive defect nor a proof that it always vanishes
has been obtained.
