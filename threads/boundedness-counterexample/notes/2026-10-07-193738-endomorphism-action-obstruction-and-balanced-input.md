# Endomorphism actions and a balanced cyclic input

Date: 2026-10-07T19:37:38+09:00
Agent: /root
Status: proved/agent for the arguments below; verified-computationally
for the explicitly identified GF(17) checks. No Boundedness counterexample
is obtained.

The fifth Ext in claim 79 cannot be removed by a bounded construction
that retains the original action as a split action of derived bimodules
and retains perfection over the acting algebra. A replacement of just
one input module still has the same obstruction on a seven-module
subfamily. A different input, built from a larger corner algebra before
the three-vertex encoding, avoids this particular obstruction on every
cyclic full corner. Its second Ext remains to be cancelled.

## 1. A split action forces a global-dimension bound

Let R,A be finite-dimensional k-algebras and let X be a derived
R–A-bimodule, perfect as a right A-complex. Suppose the action map

    R → End_D(A)(X)

has an R-bimodule retraction. Assume X is presilting. Then the unit
R→E, where E=RHom_A(X,X), splits in D(R–R): presilting gives
H^{>0}(E)=0, so compose the canonical map E→H^0(E) with the stated
retraction. Its composite with the unit is the identity.

Write F=−⊗ᴸ_R X and G=RHom_A(X,−). Right A-perfection gives the
tensor-dual identification

    GF(N) ≃ N⊗ᴸ_R E.

The adjunction unit consequently splits for every N. For ordinary finite
right R-modules M,N, the map

    Ext_R^t(M,N) → Hom_D(A)(FM,FN[t])

is injective: under adjunction it is the map induced by N→GFN,
which has a retraction.

Two useful bounds follow.

1. If gldim A=d and X has a bounded left R-projective model supported
   in [u,v], then FM and FN have cohomology in [u,v]. The target above
   vanishes for t>d+v−u. Thus gldim R≤d+v−u.
2. If X is represented in [u,v] by projective R–A-bimodules
   (projective over R⊗_k A^op), then FM and FN themselves have
   projective A-models in [u,v]. Their Hom complex is zero in degrees
   above v−u. Thus gldim R≤v−u, without a global-dimension
   assumption on A.

In either case a nonsemisimple self-injective R is impossible.

Here the hypothesis is an actual action in the category of derived
bimodules. An algebra homomorphism into degree-zero endomorphisms in
a triangulated category alone does not supply that hypothesis.

### Consequence for the original cyclic construction

For X=M(R_m), the vertex-arrow-relation resolution over B_r consists
of terms R_m⊗_k P with P projective over B_r. It is therefore a
perfect R_m–B_r-bimodule. Inducing its terms to a triangular algebra
preserves bimodule perfection. Bounded cones of R_m-linear maps
preserve it as well.

If such a cone construction restricts at its original corner to
M(R_m), restriction gives

    End(cone) → End_B_r(M(R_m)) = R_m

and splits the retained R_m-action. Part 2 therefore excludes a
presilting output of this kind, for any ordinary host algebra.
The same conclusion holds under part 1 whenever the host has finite
global dimension and the output remains left R_m-perfect. Negative
self-Hom and a larger endomorphism algebra do not remove these
hypotheses.

This includes the coherent adjunction construction of claim 79 and
bounded equivariant repairs that retain these conditions. It does not
exclude arbitrary choices of comparison maps, nonperfect left actions,
or degree-zero actions that do not lift to derived bimodules.

## 2. A necessary condition on a finite-pd module witness

Let U be a finite self-orthogonal right A-module of finite projective
dimension and put S=End_A(U). If U is perfect as a left S-module,
then |U|≤n(A).

Indeed F=−⊗ᴸ_S U is fully faithful on perf S, since
RHom_A(U,U)≃S. Left S-perfection supplies a left dual

    U^L = RHom_{S^op}(U,S),

an A–S-bimodule perfect as a right S-module. Tensoring with U^L
is a left adjoint to F on perfect categories. The counit is an
isomorphism because F is fully faithful, so K_0(perf S) is a direct
summand of K_0(perf A). Their ranks are n(S)=|U| and n(A).

Thus an actual finite-pd Boundedness counterexample must satisfy

    pd_{End_A(U)} U = infinity

on the left. This is a necessary condition, not a counterexample
construction.

## 3. Why replacing only one cyclic projective does not suffice

Use R=R_8 over GF(17), q=2, with right projectives P_i of top S_i
and socle S_(i+1), indices modulo eight. Put

    e=1−e_0,   N=eR⊕S_0,   S=End_R(N).

The three-vertex encoding gives eight modules Y_0=M(S_0) and
Y_i=M(P_i), 1≤i≤7. They are pairwise Ext¹-orthogonal.
For old indices i,j≥1 their Hom/Ext² dimensions remain (1,127).
The changed dimensions are

| Source and target | Hom | Ext² |
|---|---:|---:|
| Y_0,Y_0 | 1 | 1 |
| Y_i,Y_0, i≥1 | 0 | 16 |
| Y_0,Y_j, 1≤j≤6 | 0 | 16 |
| Y_0,Y_7 | 1 | 15 |

These follow from projective-injectivity over R, Ext¹_R(S_0,S_0)=0,
and the Euler value 2 dim_R(source) dim_R(target). The
[simple-replacement computation](../../../results/boundedness-counterexample/cyclic-eight-simple-replacement.md)
checks exactly the fifteen changed pairs, the new resolution, its
three projective-target groups, and the left action described next.

The algebra L=eRe is the seven-cycle algebra truncated at length
seven. It is self-injective, of dimension 49. The left L-module
Y=eR e_0 is projective, and Hom_R(S_0,eR) is its simple socle M
at vertex 7. Thus

    S = [[L,M],[0,k]],
    N ≅ (L,0) ⊕ (Y,k,M→Y)

as a left S-module. The second summand has a projective cover with
kernel (M,0):

    0 → (M,0) → (Y,0)⊕(M,k) → (Y,k,M→Y) → 0.

The old simple M is nonprojective and two-periodic. Hence N has
infinite left S-projective dimension. Nevertheless, the old
seven-module subfamily has acting algebra L and vertex module
eR=L⊕Y, which is left L-projective. The obstruction in section 1
still applies to that subfamily. Infinite projective dimension for
the aggregate action alone is therefore an insufficient test.

## 4. Enlarge the corner representation before encoding

Let r≥2, m=2^r, and let k contain a primitive m-th root q.
Define a finite algebra C with idempotent p and generators a,b,x,y by

    p²=p, pa=ap=a,
    px=x, xp=0, py=0, yp=y,
    a^m=0, xy=a^(m−1), yx=0, ax=0, ya=0,
    b^m=1, bp=pb, ba=q ab, bx=xb, by=q^(m−1)yb.

Before adjoining b this is the two-vertex algebra with basis
p,a,...,a^(m−1),1−p,x,y. Scaling a,x,y by q,1,q^(m−1)
is an automorphism of order m. The displayed C is its skew group
algebra, so dim C=m(m+3). It has 2m primitive vertex idempotents.
Its p-corner is

    R=pCp ≅ k⟨a,b⟩/(a^m,b^m−1,ba−q ab).

The right module N=pC is a sum of m distinct indecomposable
projectives N_i, each of dimension m+1, and End_C(N)=R.
As a left R-module,

    N = pCp ⊕ pC(1−p) ≅ R ⊕ R/rad R.                 (1)

The new semisimple summand is essential.

Use a quadratic presentation of C. Besides p,x,y, introduce
a_j=a^(2^j), b_j=b^(2^j), 0≤j<r, and
z_j=a^(2^j−1), 2≤j≤r−1. Impose their binary-product
definitions, the two terminal power relations, and the remaining
displayed relations. In xy=a^(m−1), write the right side as
z_(r−1)a_(r−1), with z_1=a_0. There are 3r+1 generators
and 3r+13 defining quadratic relations.

Apply the three-vertex encoding M to this presentation. Each
layer has h=3r+2 arrows, including s. There are 6r+14 independent
length-two relations: the defining relations and the compatibility
relations with s. Independence follows by choosing their distinct
quadratic pivot monomials. Thus the resulting algebra B has

    n(B)=3,       dim B=9r²+12r−3,       gldim B≤2.

Put V_i=M(N_i). The invertible-s subcategory is equivalent to
mod-C and extension closed. Since the N_i are projective,

    dim Hom_B(V_i,V_j)=1,
    Ext¹_B(V_i,V_j)=0.

The common dimension vector is (m+1,m+1,m+1). Its Euler pairing
is 13(m+1)², since 3−2h+(6r+14)=13, giving

    dim Ext²_B(V_i,V_j)=13(m+1)²−1.

Consequently gldim B=pd_B V_i=2. Each V_i is a brick.
They are distinct: b has the eigenvalue q^i with multiplicity two
on N_i and each other m-th root with multiplicity one.
The degree-zero endomorphism algebra of their direct sum is R.

For m=8 over GF(17), q=2, the algebra B has dimension 114,
the modules have dimension vector (9,9,9), and every ordered pair
has Hom/Ext¹/Ext² dimensions (1,0,1052). The
[balanced-input computation](../../../results/boundedness-counterexample/cyclic-eight-balanced-encoding.md)
checks the eight pairs starting at V_0 and its full resolution.
The algebra automorphism multiplying b_j by q^(2^j), while fixing
the other generators, rotates all modules simultaneously. It
transfers the checked pairs and resolution to every index.

### Every cyclic full corner now fails the perfection hypothesis

For a sum f of k≥2 primitive idempotents of R, the corner fRf is
the k-cycle algebra truncated at length k. The module fR is
projective as a left fRf-module: each of its primitive-column
pieces is one of that corner's length-k projectives.
But f(R/rad R) is the direct sum of its k simple left modules.
Those simples are nonprojective over the self-injective algebra
fRf and therefore have infinite projective dimension.

By (1), fN, and hence fM(N), has infinite left fRf-projective
dimension for every such f. Unlike the single replacement in
section 3, this construction avoids the section-1 obstruction
on all these subfamilies. It supplies an eligible input for a
different cancellation construction, not the cancellation itself.
In particular the nonzero second Ext above has not been removed.

## Canonical implications

Claim 80 records the split-action obstruction and the necessary left
endomorphism-module condition on any finite-pd witness. Claim 81
records the balanced cyclic input, including its corner-wise infinite
left projective dimension. The proposed fully equivariant repair
of the original input is no longer the current opportunity. The
remaining problem is to construct comparison maps with all positive
degrees cancelled, either using the new input or breaking the
excluded action hypotheses.
