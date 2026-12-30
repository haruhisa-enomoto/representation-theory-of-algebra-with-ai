# Every repeated-vertex heart-preserving matrix action is a grading action

Date: 2026-10-10T08:39:41+09:00
Agent: /root/adjoint_construction; /root (durable record)
Status: `proved/agent`; not independently audited or owner-checked.
Field: Q. The decisive identity below is an explicit coefficient calculation;
it does not depend on generic symbolic solvability or any finite search.

For the rational A25, let B=thick(E,F,G), P=B^perp, and l⊣j⊣r. Let

    rho:A→M_d(A), rho(e_i)=e_i I_d,
    N=A^d as a right module, with left action rho,
    T=N⊗_A−,

and suppose T(B)⊆B. For EVERY positive integer d, there is a right-module
basis change given by an invertible coefficient matrix at each vertex after
which, for every internally homogeneous x∈A,

    rho(x)=x⊗Z^(−wt(x))                                  (1)

for one matrix Z∈GL_d(Q). The internal weights are the source weights

    wt(a1,a2,a3,a4)=(0,0,1,−1),
    wt(b1,b2,b3,b4,b5)=(0,0,−1,−1,−2).

Conversely(1) is an algebra action preserving E,F,G in multiplicity d.
It reflects the actual exceptional heart add(E,F,G), and its projected
phantom tensor and actual right adjoint are both conservative. Its complete
ordinary shortcut has two infinite regular injective dimensions.

This closes the previously open W≠0/ opposed-flags locus, including rank2.
No genuinely noncommuting matrix correspondence satisfying these hypotheses
remains after vertex gauge. General ordinary bimodules are outside the theorem.

## 1. Previously constructed action equations used here

The initial a-arrow shape is the established interface in canonical note
`2026-10-10-075535-matrix-heart-preservation-forces-two-sided-freeness.md`.
The complete additional G-intertwiner derivation needed here is included
below. The exact source is the paper-left matrix input in
`results/gorenstein-symmetry-counterexample/liu-shen-phantom-seed-maps.md`
and its standalone verifier, taken from Liu–Shen arXiv2609.27191v1.

The ordinary-heart and determinant-one dimension arguments give
T(E/F/G)≅(E/F/G)^d. After the repeated coefficient is normalized to I,
the a-arrow shape is

    rho(a1)=a1 I+a3 D+a4 V0,
    rho(a2)=a2 I+a4 F0,
    rho(a3)=a3 H,          rho(a4)=a4 K,

with H,K invertible. Define Z=H^-1 and W=−H^-1D/2. The actual G
intertwiner at its second vertex has inverse [[I,0],[W,Z]]. After a
vertex3 gauge, its third vertex intertwiner is

    Q = [ I      −2W                 W                 0          ]
        [ A       B                  AW               −BW         ]
        [ 2A−L    2B−2Z+2LW          2AW+Z−LW         −2BW        ]
        [ R       2AZ−2RW           −AZ+RW            (B+2AW)Z   ], (2)

with W²=0 and WZ+ZW=0. All displayed products have their actual order.
The blocks A,B,L,R in(2) are coefficient matrices, not source objects.

Here is the derivation of this normalized form. Choose the first vertex
of an isomorphism G^d→T(G) to be I. Its second vertex is
[[I,0],[D/2,H]], whose inverse is [[I,0],[W,Z]]. Write its third
vertex as a four-by-four block matrix Q. The source b-arrow matrix
subspace is exactly(3) below, characterized by

    M11=0,       M12=2M21−M31,       M41=M22.

Impose these three equations on Q(b_j^G⊗I)[[I,0],[W,Z]], separately
for j=1,...,5. The first equation gives

    Q12=−2Q11 W, Q13=Q11 W, Q14=0, Q11 W²=0.

The first block row of the invertible Q is surjective and factors through
Q11. Thus Q11 is invertible and W²=0. Substitution in the second
source-subspace equation gives Q11(WZ+ZW)=0, hence WZ+ZW=0. A common
vertex3 coefficient gauge normalizes Q11=I. The remaining source-subspace
equations then give exactly(2), with A=Q21, B=Q22, L=2A−Q31 and
R=Q41. This uses ordinary block-matrix equations with the displayed
noncommutative product order, not simultaneous triangularization.

## 2. The b3 action on F forces W=0

For arbitrary coefficient matrices t1,...,t5, the source G action of
sum_i b_i t_i is

    M = [    0       2t1+t2 ]
        [  t1+t2      t3−t4 ]
        [    t2      t3−2t4 ]
        [  t3−t4       −2t5 ].                           (3)

In particular t2=M31 and t1=M21−M31. The action of the same arrow
combination on F is −t1−2t2=−M21−M31.

Now apply this to rho(b3). The original G matrix b3 has first column
g4 and second column g2+g3. Therefore the first column of its transformed
matrix Q(b3^G⊗I)[[I,0],[W,Z]] is

    Q_col4+(Q_col2+Q_col3)W.

Its second and third block entries, using(2), are respectively

    M21=−BW+(B+AW)W=0,
    M31=−2BW+(2B−Z+(L+2A)W)W=−ZW.                       (4)

We used only W²=0 in these simplifications. Thus rho(b3) acts on F as

    −M21−M31 = ZW.                                      (5)

But b3 acts by zero on F, and the actual isomorphism T(F)≅F^d forces
its transformed action to be zero as well. Hence ZW=0. Since Z is invertible,

    W=0,       D=0.                                     (6)

This argument works in every matrix size. It neither assumes that the
E/G nilpotents share a flag nor specializes any parameters. The opposed
chart and its scalar genericity questions disappear before using the
seven defining algebra relations.

## 3. Completion to the grading form

For clarity, the remainder of the already constructed W=0 reduction is
recalled with its exact forcing relations. Setting W=0 in(2), the F
identity b2=2b1 gives B=Z. The E identity b1=b2 gives L=2A/3. Its b1
and b3 maps then become [−Z,0] and [0,−Z²]. If J denotes its invertible
third vertex intertwiner, these two maps force its second vertex to be
diagonal with entries Z^-1 J and Z^-2 J. The a4 equation fixes the first
and third block rows of its first vertex. Comparing a1 and a2 in these
rows forces V0=F0=0 and K=Z. More explicitly, before these b equations,
the a equations alone give F0=2V0, KV0+V0K=0 and V0²=0; after the second
vertex becomes diagonal, the third block column of the a1 equation
forces V0=0. The remaining b-arrow formulas are

    rho(b1)=b1 Z +(4b3−2b4)AZ/3 −b5RZ,
    rho(b2)=b2 Z +(2b3−b4)AZ/3 −b5RZ/2,
    rho(b3)=b3 Z²−b5AZ²/2,
    rho(b4)=b4 Z²,             rho(b5)=b5 Z³.

The actual second defining relation reduces to

    [((2b3−b4)(a1+a2))/3+b5a3]⊗AZ
        − [b5(a1+a2)]⊗RZ/2 =0.                          (7)

The two path classes in brackets are nonzero and have different internal
weights −1 and −2. For completeness the relevant defining relations are

    rho4=−2b1a4−2b3a1+b3a2+b4a2−2b5a3,
    rho5= b1a4−b2a4−2b3a1+b3a2−2b5a3,
    rho6= b1a4−2b3a1−2b4a1+b4a2,
    rho7=(2b3−b4)a4+b5(a1+a2).

The only relation of weight−2 is rho7, and b5(a1+a2) cannot be a
multiple of it because its a4 terms are absent. In weight−1 the relation
space is spanned by rho4,rho5,rho6. To obtain the first bracket in(7),
cancellation of b2a4 forces the rho5 coefficient to be zero. Cancellation
of b1a4 then leaves only a multiple of rho4+2rho6. Its coefficients on
b3a1 and b3a2 are −6 and1, whereas the bracket has coefficients2/3 and2/3;
these pairs are not proportional. Thus both brackets are nonzero.
Their different weights make them linearly independent, and(7) forces
A=R=0 since Z is invertible. We have

    rho(a)=(a1 I,a2 I,a3 Z^-1,a4 Z),
    rho(b)=(b1 Z,b2 Z,b3 Z²,b4 Z²,b5 Z³).

The final vertex3 gauge Z^-1 gives exactly(1).

Conversely every relation is homogeneous, so(1) is an algebra homomorphism.
The explicit internal gradings of E,F,G give their coefficient intertwiners
by powers of Z, proving the claimed preservation. Thus the result is a
classification up to the stated vertex gauge, not just a necessary condition.

## 4. Exact reflection of the ordinary exceptional heart

Write T_Z for(1). The coefficient operator Id_M⊗Z is an actual A-linear
endomorphism of T_Z(M), since it commutes with every Z^(−wt(x)). Work
temporarily over an algebraic closure. Its generalized eigenspaces are
A-linear direct summands, defined by polynomial idempotents in Z.

Suppose T_Z(M) lies in add(E,F,G). This additive category is closed under
kernels, cokernels and images of its own morphisms: its ordinary Hom
category is semisimple. On any nonzero generalized eigencomponent for
an eigenvalue lambda, the cokernel of Id_M⊗(Z−lambda I) also lies there.
It is a positive direct sum of the scalar grading twist T_lambda(M),
one copy for each Jordan block in that component. Therefore T_lambda(M)
belongs to add(E,F,G). The scalar grading twist and its inverse preserve
E,F,G, so M itself belongs to add(E,F,G).

The converse is already known. Faithful scalar extension and the finite
perfect projection kernel descend the conclusion to Q. Equivalently,
l(M) vanishes if it vanishes after extension, and an ordinary object of
B is in add(E,F,G). Hence

    T_Z(M)∈add(E,F,G) iff M∈add(E,F,G).                  (8)

Since T_Z is exact, (8) also proves reflection of B on bounded complexes,
cohomology degree by cohomology degree. In particular U=lT_Zj has no
nonzero killed phantom object. This proves the requested reflection
criterion; it is not inferred merely from two-sided freeness.

## 5. The actual adjoints and complete ordinary seeds

Ordinary tensor-Hom currying shows that the left and right adjoints of
T_Z are both T_(Z^-1)^t. Indeed for homogeneous a of weight q, the
condition f(Z^(-q)v⊗am)=a f(v⊗m) becomes

    g(am)(v)=a g(m)(Z^q v)

after currying. This is precisely the coefficient action (Z^q)^t on
the dual coefficient space, namely the grading functor for (Z^-1)^t.
All these functors are exact and preserve B. Their adjunctions consequently
show that they preserve P=B^perp too. The actual phantom adjunction is
their restriction to P, and both functors are conservative by (8), or by
their faithful ordinary vertex action once P preservation is established.

The ordinary shortcut still uses F=D_k N and BOTH ordered evaluation
maps N⊗_A^L DN→DA and DN⊗_A^L N→DA. For d>1 neither is declared an
isomorphism; the complete forward two-evaluation seed remains unchanged.
The fixed nonzero reverse category r S_A^-1(B) survives every power of
the actual right adjoint, including the harmless common bridge shift.
Thus the left regular dimension is infinite. Both kernel filtrations are
zero, so the established whole-mirror bounded-mortality transfer gives
an infinite right regular dimension as well.

## 6. Computational provenance and exact boundary

The opposed-flags symbolic pilot suggested(5): one of its F-arrow
equations was the nonzero upper-right entry z of ZW. The proof in
section2 now establishes the universal identity without depending on that
pilot. No additional QPA algebra/module computation is required for it.
The scratch pilot used QPA0.1.0 only for A25 quotient path reduction and
SymPy for presentation coefficients; its generic inconsistency result is
not promoted as a universal exceptional-locus claim.

The theorem assumes the right-regular rank-d form, repeated vertex
idempotents and preservation of the full exceptional block. It does not
classify arbitrary ordinary bimodules, matrix actions with changed vertex
multiplicities, or actions not preserving B. A new construction must change
one of those hypotheses.
