# Torus invariants of the balanced input and its perfect two-twist cones

Date: 2026-10-10T15:38:15+09:00
Agent: assistant (pi; constructing agent)
Status: proved/agent; not independently audited or owner-checked
Scope: finite-dimensional algebras and finite right modules; fields and parameters specified below

The GSC campaign is testing finite-pd self-orthogonality as an intermediate
construction problem. The balanced input of claim 81 escapes the old
left-projective action obstruction. This note tests a direct analogue of
the OpenAI two-twist comparison on that input. The full two-parameter
diagonal scaling family still has a common positive-Ext fixed subspace.
The calculation also gives a small ordinary finite-pd cone family with
all its remaining Ext groups, not a self-orthogonal family.

## 1. The input and its two-parameter grading

Retain the [balanced construction](2026-10-07-193738-endomorphism-action-obstruction-and-balanced-input.md).
Let r>=2, m=2^r, and let k contain a primitive m-th root q. Its corner
algebra C has generators p,a,b,x,y and relations

    p^2=p, pa=ap=a, px=x, xp=0, py=0, yp=y,
    a^m=0, xy=a^(m-1), yx=0, ax=0, ya=0,
    b^m=1, bp=pb, ba=q ab, bx=xb, by=q^(m-1)yb.

Let R=pCp be the truncated m-cycle algebra and N_i the m projective
summands of pC. The quadratic three-vertex encoding gives an algebra B
with three simples, dimension 9r^2+12r-3, and global dimension two.
Its modules V_i=M(N_i) are distinct bricks and satisfy

    dim Hom_B(V_i,V_j)=1,        Ext_B^1(V_i,V_j)=0,
    dim Ext_B^2(V_i,V_j)=13(m+1)^2-1.

The sum has endomorphism algebra R, and its left R-module is three
copies of R direct_sum R/rad R. In particular its left action is not
perfect. These facts are the existing claim-81 input, not independently
re-audited here.

Give a degree (1,0), x degree (0,1), y degree (m-1,-1), and b,p degree
(0,0). The binary-power generators used in the quadratic presentation
receive their induced degrees; the encoding arrows s have degree zero.
All relations are homogeneous. Each N_i has a homogeneous basis of
characters

    H(t,u)=1+t+...+t^(m-1)+u.                           (1)

The first m vectors are its R-part, and the last is its x-vector.
This equips all three components of V_i with the same grading.

For nonzero scalars lambda,mu the automorphism

    a |-> lambda a,       x |-> mu x,
    y |-> lambda^(m-1) mu^(-1) y,       b |-> b, p |-> p (2)

extends to the quadratic encoding B. The grading supplies an isomorphism
between every V_i and its twist. On Ext, after these identifications,
the induced action on an internal degree (h,l) is the character
lambda^(-h) mu^(-l) with the right-twist convention. Reversing that
convention reverses both exponents and does not change any fixed-space
statement below.

## 2. Exact graded Euler calculation

Let P(t,u) be the Euler polynomial of the three-vertex presentation,
with relation degrees positive before the Hom-degree reversal. It is

    P(t,u)=2+2t+2u+2t^(m-1)u^(-1)+t^m+2t^(m-1)
              +tu+t^m u^(-1).                         (3)

Here is a direct count. Before binary quadratic replacement the five
generators have character

    G=t+2+u+t^(m-1)u^(-1).

The seventeen original relations have character

    L=3+3t+3u+3t^(m-1)u^(-1)+t^m+2t^(m-1)
              +tu+t^m u^(-1).

There are two arrow layers, with s plus the named generators in each,
and one compatibility relation per named generator. Thus the Euler
polynomial is 3-2(1+G)+G+L=1-G+L, giving (3). Every additional binary
power generator of weight w contributes two arrows of weight w, its
compatibility relation of weight w, and its defining relation of weight
w. Its net contribution is zero, so the calculation applies to the
actual quadratic encoding for every r.

The vertex-arrow-relation resolution of the three-vertex algebra gives
for every ordered pair the graded Euler character

    chi_ij(t,u)=P(t^(-1),u^(-1)) H(t,u) H(t^(-1),u^(-1)). (4)

The underlying dimension vectors and gradings agree across colours, so
(4) is independent of i,j. The Hom space has one homogeneous generator:
it comes from the unique path a^l between the corresponding R-vertices,
for 0<=l<m. Its internal degree is (l,0), with l=0 precisely when i=j.
Ext^1 is zero and Ext degrees above two vanish. Hence (4) minus this
single Hom character is exactly the character of Ext^2.

The coefficient of (0,0) in (4) is 4m+6. Explicitly, the contributions
of the eight terms of (3), in the order displayed, are

    2(m+1), 2(m-1), 2, 2, 0, 2, 0, 0.

It follows that

    dim Ext_B^2(V_i,V_j)_(0,0)=4m+6-delta_ij.            (5)

In particular, every V_i has a common fixed self-Ext^2 subspace of
dimension 4m+5 under the ENTIRE diagonal scaling family (2).
For m=8 this dimension is 37.

There is a larger invariant part if one fixes a and only scales x and y.
Specializing t=1 gives

    P(1,u)=7+3(u+u^(-1)),
    H(1,u)H(1,u^(-1))=m^2+1+m(u+u^(-1)).

After subtracting the Hom character, the x-weight-zero part of Ext^2
has dimension

    7m^2+6m+6,                                        (6)

for every ordered pair. It is 502 for m=8. These x-only twists fix the
R-action, but still cannot separate this positive-Ext part.

The displayed Laurent coefficients give a symbolic proof, not a finite
homological extrapolation. At t=u=1, (4)-1 recovers
13(m+1)^2-1, as required by the existing ungraded calculation.

## 3. Failure of the two-twist positive-degree comparison

The OpenAI ARC construction uses two twist actions and a fiber which
repairs degree zero while retaining two copies of every positive Hom
space. In that profile the positive-degree comparison, after identifying
the branch images with V_i, is

    (g,h) |-> (alpha_1(g)-h, alpha_2(g)-h).              (7)

The signs become plus in characteristic two. The conclusion is the same.
If alpha_1 and alpha_2 come from (2), the common fixed subspace in (5)
puts every pair (g,g) from that subspace in the kernel of (7), in degree
two. Thus (7) is not an isomorphism, regardless of the scalar parameters
or field extensions. The same failure persists if a fiber repairs the
degree-zero cokernel without changing the two-copy positive profile.

This closes this particular diagonal two-twist implementation on the
balanced input. It does not exclude arbitrary automorphisms, different
coefficient functors or fibers which also change the positive-degree
profile. Nor does it turn the input's nonperfect left action back into
the old projective-action obstruction; this is a different obstruction.

The method comparison is with the frozen OpenAI ARC manuscript,
`build/07-branches.tex`, the positive-projection lemma and branch-matrix
proposition, at clone commit adc7f1241b42e322a6451854ab7e4b4c146bf78a.
That source acts on a different stable category and has no such common
positive fixed subspace. It is not being claimed to fail on its own input.

## 4. Actual ordinary two-twist modules of projective dimension three

One can make the failed direct construction completely explicit. Extend
k to K=k(lambda,mu), with the parameters algebraically independent. Take
sigma from (2), let

    F=B direct_sum B_sigma,
    Gamma=[[B,F],[0,B]],

over K, where B_sigma has its usual left action and sigma-twisted right
action. For each V_i let theta_i:V_i->V_i tensor_B B_sigma be the graded
isomorphism and use

    phi_i=(id,theta_i):V_i -> V_i tensor_B F.

Write E_B(V)=(V,V tensor_B F) and J(V)=(0,V). Define the ordinary module

    Z_i=coker[J(V_i) --phi_i--> E_B(V_i)].               (8)

The indicated map is injective. F is free on both B-sides, so induction
is exact and the projective resolutions of V_i give pd_Gamma Z_i<=3.
The [perfect cone comparison](2026-10-07-165201-perfect-conversion-and-cyclic-eight-input.md)
computes every Ext group of (8). Its two diagonal groups are the Hom or
Ext groups of V_i,V_j; the off-diagonal group is two copies of the same
space. The comparison is (g,h)->(g-h,alpha(g)-h).

Algebraic independence means that the fixed subspace of alpha is exactly
internal degree (0,0). In degree zero this has dimension delta_ij. In
degree two it has dimension h_ij=4m+6-delta_ij by (5). The two-by-two
comparison has kernel and cokernel of the same fixed-space dimension.
Therefore

    dim Hom_Gamma(Z_i,Z_j)=delta_ij,
    dim Ext_Gamma^1(Z_i,Z_j)=delta_ij,
    dim Ext_Gamma^2(Z_i,Z_j)=h_ij,
    dim Ext_Gamma^3(Z_i,Z_j)=h_ij,
    Ext_Gamma^a(Z_i,Z_j)=0 for a>3.                     (9)

In particular pd_Gamma Z_i=3. They are distinct bricks. A standard
short exact presentation of an arbitrary triangular module by its two
induced components gives gldim Gamma<=3 here; (9) shows equality.
The algebra has six simples and dimension 4 dim B. Each Z_i has dimension
6(m+1), because (8) subtracts one copy of V_i from three copies.

For r=3, choose k=GF(17), q=2. Over GF(17)(lambda,mu) this is a
456-dimensional six-simple algebra of global dimension three and eight
54-dimensional modules. Their self Hom/Ext^1/Ext^2/Ext^3 dimensions are

    (1,1,37,37),

and for distinct indices the dimensions are (0,0,38,38). They have
strict summand excess and finite pd, but are NOT self-orthogonal.
These exact dimensions follow from the proof, not a large-matrix QPA run.

Alternatively fix lambda=1 and retain only the transcendental mu. The
same ordinary construction preserves the whole degree-zero endomorphism
algebra R, since all its maps have x-weight zero. Every ordered pair then
has Hom/Ext^1/Ext^2/Ext^3 dimensions

    (1,1,7m^2+6m+6,7m^2+6m+6).

For m=8 this is (1,1,502,502). As a left R-module, the aggregate output
is six copies of R direct_sum R/rad R: each of its two B-components is
the original three-vertex input, with the diagonal R-action on the
quotient. Both its left R-projective and injective dimensions are
infinite, since R is self-injective and the simple summands are
nonprojective. This variant keeps the nonperfect endomorphism action
but has the larger fixed positive-Ext subspace.

## 5. Consequences for the GSC intermediate target

The [direct endomorphism criterion](../../gorenstein-symmetry-counterexample/notes/2026-10-10-153708-pretilting-endomorphism-transfer-and-finite-id-host-obstruction.md)
needs finite-pd self-orthogonality together with finite injective dimension
over the endomorphism algebra. The modules (8) fail self-orthogonality.
Their aggregate endomorphism algebra is semisimple K^m by (9), so its
module has endomorphism-side injective dimension zero; this alone does
not help when the positive self-Ext hypothesis fails.

Moreover, even if a DIFFERENT repair over a finite-global-dimension host
produced an oversized self-orthogonal module, that criterion proves its
endomorphism-side injective dimension would have to be infinite. Such a
repair could still solve finite-pd Boundedness, but an additional GSC
conversion would remain necessary.

The next comparison construction must therefore do more than choose
generic values for these two scaling parameters. It must change the
positive fixed subspace itself. No such repair, finite-pd Boundedness
counterexample, or GSC counterexample is claimed here.

## Canonical implications

Extend boundedness claim 81 with the torus-fixed positive-Ext obstruction,
linking this note for the actual cone family and proof. Update its ledger
and the GSC active map. Do not add a separate catalog entry for the raw
failed cones. No manuscript edits, QPA computation or data/ output.
