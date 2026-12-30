# Ordinary lifts through the 29-dimensional enlargement

Date: 2026-10-10T01:27:33+09:00
Agent: /root/regular_ext_construction; record assembled by /root
Status: `proved/agent`; not independently audited or owner-checked.

The 29-dimensional enlargement supplies an ordinary realization of every
positive-Serre/right-mutation word using F,G,N_E,N_F,N_Y. Simultaneous
placement in an ordinary heart is unnecessary for this statement. Its
ordinary regular-dimension tests are explicit, but contain additional
N_F seeds at the Serre stages. They must not be replaced by the intrinsic
adjunction tests of the target word alone.

The enlargement and its placement identities are constructing input from
`/root/cotilting_construction`. The lead proposed using the intrinsic
Serre identity in section3 and proved the fixed-quotient obstruction to
lifting E in section2 below. The lift compression, actual adjunction proof,
and full ordinary-stage seed calculation below are this strand's work.
There are no new computations in this note.

## 1. The fixed enlargement

Let A be the Liu–Shen algebra of dimension25 over k=Q, with Serre functor
S_A and the established exceptional modules E,F,G,N_E,N_F,N_G. Put
Q=N_Y=L_(N_F)(N_G) and

    Σ=[[A,0],[DF,k]],       dim Σ=25+3+1=29.

Σ has finite global dimension (at most3). In the left-module triple
convention its modules are (X,V,DF⊗_A X→V). Let h be inflation X↦(X,0),
q be old-coordinate restriction, and g=Σe⊗_A^L−. Then

    g ⊣ q ⊣ h,       qg=qh=Id,       S_Σ g=h S_A.

Set

    P_0=(0,k),       B=hN_F,       I=gF.

P_0 is a simple projective, S_Σ P_0=I, dim I=4, and
0→P_0→I→hF→0 is exact. B is ordinary exceptional of dimension49.
The cotilting strand constructs a fully faithful admissible embedding

    i=R_B g=R_B R_(P_0) h : Db(A)→Db(Σ),
    image i={}^perp B.

Write r=i^R. Its right projector is

    P=ir=R_B,       ri=Id,       ker r=thick(B).

The construction supplies, for every X, the actual triangle

    iX → gX → B⊗D RHom_A(X,N_F),                         (1)

and iQ=hN_G. It also supplies the standard triangular-algebra triangle

    P_0⊗D RHom_A(X,F) → gX → hX.                        (2)

These are identities of enhanced functors with their evaluation maps,
not just object-class equalities. See the cotilting strand's
[ordinary-placement note](2026-10-10-012344-ordinary-placement-and-cyclic-transfer-of-the-mutated-object.md) for the complete constructing argument.

## 2. Five ordinary exceptional lifts

Applying r to (1) gives rgX=X. Since
RHom_A(G,F)=RHom_A(N_E,F)=0, while RHom_A(F,F)=k, the following are
ordinary exceptional Σ-modules with the stated r-images:

| Σ-module M | Dimension | rM, up to the displayed shift |
|---|---:|---|
| I=gF | 4 | F |
| hG=gG | 7 | G |
| hN_E=gN_E | 19 | N_E |
| hN_G=iQ | 274 | N_Y |
| P_0 | 1 | N_F[-2] |

For the last row, RHom_A(N_F,F)=k[-2], so (2) for X=N_F is

    P_0[2] → gN_F → B.

After applying r this identifies rP_0=N_F[-2]. Mutation is unchanged
under an individual shift of its exceptional object, so P_0 is an
ordinary lift for mutation at N_F.

Exceptionality follows from the fully faithful functors g,h,i, or from
P_0 being a simple projective. The displayed modules need not belong to
image i; only their r-images are used. In particular this is not a claim
that iF,iG,iN_E are ordinary.

E cannot be added to this list under the fixed quotient r: no ordinary
Σ-module M satisfies rM=E[t] for any integer t. This stronger obstruction
was constructed by `/root`, using the cotilting strand's cohomology of iE.

Indeed that previously derived cohomology is

    H^(-2)(iE)=P_0^5,       H^(-1)(iE)=B^288,
    H^0(iE)=hE.

If an ordinary M satisfied rM=E[t], its projector triangle would be

    iE[t] → M → B⊗K

for some finite complex K of k-vector spaces. Restriction to the new
vertex is exact, and B has zero new coordinate. Hence the new coordinate
of M would be k[2+t]^5. Since M is ordinary, t=−2 follows.

For this shift, the same triangle and H¹(M)=H²(M)=0 give

    H¹(B⊗K) ≅ H²(iE[-2]) = hE.

The left side is a direct sum of copies of B, of dimension49 each,
whereas dim hE=6. This is impossible. The argument excludes all ordinary
lifts under r, without requiring M to be exceptional. It does not exclude
a different embedding or a further enlargement with a different quotient.

## 3. Compression of the actual mutation and Serre maps

General lemma. Let i:D→C be a fully faithful admissible enhanced functor
between smooth proper categories, r=i^R, and P=ir. Suppose M is an
exceptional object of C and X=rM is exceptional in D. Then

    P R_M P = i R_X r.                                   (3)

Indeed, on iY the right-mutation triangle is

    R_M(iY) → iY → M⊗D RHom_C(iY,M).

Apply r and use RHom_C(iY,M)=RHom_D(Y,rM). The last arrow is exactly the
right-mutation coevaluation at X, by adjunction. This proves
rR_M i=R_X and hence (3). No assumption M=iX is used.

Serre duality gives the canonical intrinsic identity

    S_D=r S_C i,       P S_C P=i S_D r.                   (4)

The lead proposed using (4) with the five lifts above. In the current
construction P=R_B is itself an ordinary-module mutation, S_C=S_Σ is
implemented by the ordinary tilting bimodule DΣ, and every R_M in (3)
is mutation at an ordinary exceptional module.

Let the target traversal have stages V_1,...,V_t, each either S_A or one
of R_F,R_G,R_(N_E),R_(N_F),R_(N_Y), and put V=V_t...V_1. Replace a target
mutation by P R_M P using its lift, and a target Serre stage by
P S_Σ P. Their product is an ordinary-stage word W satisfying exactly

    W=i V r.                                             (5)

This treats positive Serre stages. It does not assert that P S_Σ^(-1) P
realizes iS_A^(-1)r.

## 4. Actual intrinsic adjunction tests

For any exact enhanced V:D→D with compact right adjoint V^R, let W=iVr.
The right adjoint of r is r^R=S_C i S_D^(-1), and

    rr^R=Id,       W^R=r^R V^R r.

For a≥1,

    W^a=iV^a r,       (W^R)^a=r^R(V^R)^a r.               (6)

Let ε_V:VV^R→Id and η_V:Id→V^RV be the actual counit and unit. The
counit of W is the composite

    WW^R=iVV^Rr → ir → Id_C.

The unit of W is the composite

    Id_C → r^Rr → r^RV^RVr=W^RW.

Applying r removes the outer embedding counit or unit by the triangle
identities. Therefore, for a≥1, the actual maps become

    W^a ε_W = i(V^a ε_V)r,
    (W^R)^a η_W = r^R((V^R)^a η_V)r.                     (7)

The equalities mean the canonical adjunction-coherent identifications;
they do not replace an evaluation map by an arbitrary isomorphism.
Since i,r^R are fully faithful and r is essentially surjective, each
map on the left is an isomorphism exactly when the corresponding map
inside on the right is. Thus both eventual intrinsic tests transfer
between V and W, allowing one initial power to remove the outer defect.

Equivalently, if C_ε(V)=Cone(ε_V) and C_η(V)=Cone(η_V), then

    W^a C_ε(W)=i V^a C_ε(V) r,
    (W^R)^a C_η(W)=r^R (V^R)^a C_η(V) r,    a≥1.         (8)

This is an intrinsic functor statement. The ordinary cyclic linearizer
tests each individual ordinary mutation stage and has the additional
Serre-boundary seeds calculated next.

## 5. The two explicit Serre-boundary seeds

First, S_Σ B=P_0[3]. Apply S_Σ to
P_0[2]→gN_F→B and use S_Σg=hS_A and S_A N_F=F[2]. The resulting first
map is I[2]→hF[2], whose cone is P_0[3] by the exact sequence in
section1. Consequently

    r S_Σ B = N_F[1].                                   (9)

For the reverse boundary,

    r S_Σ^(-1) B = S_A^(-1)N_F.                         (10)

To prove (10), apply S_Σ to (1) for arbitrary Y:

    S_Σ iY → hS_A Y → P_0[3]⊗D RHom_A(Y,N_F).

RHom_Σ(P_0,B)=0 since P_0 is projective and B has zero new coordinate.
Applying RHom_Σ(-,B) gives

    RHom_A(Y,rS_Σ^(-1)B)
      = RHom_Σ(S_ΣiY,B)
      = RHom_Σ(hS_A Y,hN_F)
      = RHom_A(Y,S_A^(-1)N_F).

Enhanced Yoneda proves (10). Only the existing finite Serre identities
are used; no purity assertion about a higher inverse-Serre iterate is
needed.

## 6. Exact ordinary regular-dimension tests

Keep all the P sandwiches in section3, including adjacent repetitions.
Apply the existing ordinary finite-word construction (canonical claim30)
to this expanded word over Σ. Its auxiliary objects are precisely the
transported individual mutation seeds. We compute them here rather than
identify them with the total intrinsic defect.

Write

    V_>i=V_t...V_(i+1),       V_<i=V_(i-1)...V_1,

with empty words equal to Id. For a target mutation at X_i, use its lift
M_i and ignore the harmless individual shift for X_i=N_F. The resulting
ordinary algebra Λ has the following exact tests:

    id(Λ_Λ)<∞ iff a single a kills under V^a every
      V_>i(X_i)                 [target mutation stages],
      V_>i(N_F)                 [target Serre stages];    (11)

    id(_ΛΛ)<∞ iff a single b kills under (V^R)^b every
      V_<i^R(X_i)               [target mutation stages],
      V_<i^R(S_A^(-1)N_F)       [target Serre stages].     (12)

The suppressed [1] in (9), and the individual lift shift [-2], do not
affect whether an object is killed. The square-zero line construction's
own external shifts likewise do not affect these zero tests.

Here is the complete seed reduction. Within one block P L_i P, in
traversal order the first and last mutations are at B.

Forward:

- The first B seed becomes i V_>i(rL_iB).
- If L_i=R_(M_i), its central seed becomes i V_>i(X_i).
- The last B seed is killed by the next block's input P; if this is the
  last block, it is B itself and is killed by one power of W.

For a mutation center, the actual mutation triangle and rB=0 give

    r R_(M_i) B
       = X_i⊗D RHom_Σ(B,M_i)[-1],

so its first B seed is already covered by the central X_i seed. For a
Serre center, (9) gives the additional N_F seed in (11).

Reverse:

- The last B seed becomes r^R V_<i^R(rL_i^R B).
- A central mutation seed becomes r^R V_<i^R(X_i).
- The first B seed is killed by a preceding block's adjoint; at the
  initial block it is B itself and W^R B=0.

The right adjoint of R_M is the left mutation
L_M=Cone(M⊗RHom(M,-)→Id). Hence

    r R_(M_i)^R B = X_i⊗RHom_Σ(M_i,B)[1],

again covered by the central X_i seed. For a Serre center, (10) gives
the extra seed in (12). Equations(6) then identify mortality of all the
remaining ambient seeds with (11) and (12). This also shows why simply
discarding the B stages on the basis of W=iVr would be incorrect.

The ordinary finite-word theorem already includes its auxiliary source
defects; no additional ordinary-realization hypothesis is being omitted
after this seed calculation. Its construction, rather than this note,
supplies the square-zero algebra and the identification with regular
injective dimensions.

For c target Serre stages and s target mutation stages, the unmerged
expanded word has c equivalence stages and 2c+3s ordinary mutations.
Using dim Σ=29, dim B=49, and the claim30 dimension formula gives

    dim Λ = 5266c+5324s+sum_(target mutation i)(dim M_i)^2,
    number of simples = 32c+36s.                         (13)

The lift dimensions in section2 make this completely explicit for every
finite word. No assertion that one of these words separates the two
tests is made. The original E mutation is not included, and section2
excludes obtaining it from an ordinary lift under this same quotient.

## 7. What the repetitive-algebra route supplies and leaves open

The local primary source Happel–Keller–Reiten,
*Bounded derived categories and repetitive algebras*,
arXiv:math/0702302v1, source
`references/items/arxiv/math-0702302v1/source/arxiv-source.tex`,
lines159–169, states the fully faithful Happel embedding

    Db(A)→stable mod(Â),

which is an equivalence when A has finite global dimension. This is a
stable module category. It is not an embedding into Db of a finite
replicated algebra with those representatives as ordinary modules.

For a finite convex window Γ in Â and modules U,V supported there, the
degree-zero comparison is precisely

    Hom_Db(A)(πU,πV)
      = Hom_Γ(U,V) / {maps factoring through Â-projectives}.     (14)

The denominator need not vanish. For example, a nonzero Â-projective
whose support is inside the window has nonzero ordinary identity but
zero stable image. Higher Hom comparisons and compatibility with
composition also require proof; a finite support window alone supplies
none of these ordinary derived comparisons.

The related source Assem–Brüstle–Schiffler–Todorov,
*m-cluster categories and m-replicated algebras*,
arXiv:math/0608727v1, source
`references/items/arxiv/math-0608727v1/source/abst2.tex`,
lines217–231, explicitly passes from modules over the replicated algebra
through the stable repetitive category before going to the derived and
cluster categories. Its main fundamental-domain results are stated for
hereditary A. They do not provide the missing ordinary faithful lift for
the present A of global dimension2.

There is an additional elementary adjoint-image test. Suppose a proposed
finite-window quotient functor Φ:Db(Γ)→Db(A) has admissible fully faithful
adjoints, and Q is an interior projective-injective Γ-module killed by Φ.
An ordinary module lying in the right adjoint's image must satisfy
Hom_Γ(Q,M)=0; one in the left adjoint's image must satisfy
Hom_Γ(M,Q)=0. These are nontrivial coordinate restrictions, since Q is
both projective and injective. Thus a stable representative with nonzero
interior coordinates cannot automatically be declared an adjoint-image
module. This is a conditional test on such a proposed quotient, not an
assertion that every finite window has that quotient or those adjoints.

Sections2–6 avoid that difficulty by using ordinary exceptional lifts
with prescribed r-image, rather than requiring the lifts themselves to
be in image i. Section2 closes the ordinary E-lift route for the fixed r.
A different embedding or enlargement supplying the missing mutation
remains open and requires its own projector and full seed calculation.

## 8. Provenance and scope

The A25 source modules and the entire dimension29 triangular construction
are input from `/root/cotilting_construction`, not independently audited
here. The ordinary stage theorem applied in section6 is canonical
claim30, with proof in
[the ordinary cyclic-word theorem](2026-10-10-000152-mixed-mutation-words-and-split-rank-corrections.md),
section1, by `/root/adjoint_construction`.

The lead supplied the positive-Serre sandwich suggestion and the proof
that no shift of E has an ordinary lift under the fixed r. This strand
derived the actual compression identities, the two outer-adjunction
defect formulas, the complete forward/reverse ordinary seed lists, and
the finite dimension count. The earlier non-finitely generated HRS heart
does not enter their hypotheses. No new QPA operation, expanded algebra,
or local computation output was produced for this package.
