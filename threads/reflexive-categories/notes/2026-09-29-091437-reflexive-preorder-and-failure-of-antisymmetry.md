# The reflexive preorder on rings and failure of antisymmetry

Date: 2026-09-29T09:14:37+09:00
Agent: /root (Codex, GPT-6)
Status: proved/agent; constructing-agent proof, not independently audited or owner-checked

## Question and convention

The owner asks whether the proposed order on algebra Morita classes remains
a partial order for arbitrary rings. This is a bounded investigation in the
existing thread. The manuscript is not edited.

All rings are unital and modules are right modules. Write ref A for modules
X with X and X*=Hom_A(X,A) finitely presented and with invertible canonical
evaluation X→X**. This is ref_fp in the claim catalog. Define

    [A] ≤ref [B]
       ⇔ there is an additive equivalence F:ref A→ref B
          with F(proj A)⊆proj B,

where classes are Morita classes and images are closed under isomorphisms.
For algebras with specified scalars require scalar-linear equivalences.

This is a Morita-invariant preorder by identity and composition. For arbitrary
rings the definition explicitly requires the reflexive equivalence; an
unqualified endomorphism-algebra enlargement is not substituted for it.

We prove that it is antisymmetric on semiperfect rings, but not on arbitrary
rings, even for Q-algebras. The counterexample uses algebraic direct sums and
their ordinary endomorphism rings; no topology or continuity condition is used.

## Semiperfect rings

Suppose A and B are semiperfect. The category proj A is Krull--Schmidt and
has finitely many indecomposable isomorphism classes, and likewise for B.
An equivalence F witnessing [A]≤ref[B] gives an injection

    ind(proj A) → ind(proj B).

If [B]≤ref[A] also holds, the two finite cardinalities agree. The first
injection is surjective, and F(proj A)=proj B. Hence A and B are Morita
equivalent. In particular this applies to finite-dimensional algebras and
module-finite algebras over commutative henselian Noetherian local rings,
including complete local rings and classical complete-DVR orders.

## A finite-dimensional adjoining lemma over an arbitrary algebra

Let K be a field, let R be any K-algebra, and let L∈ref R. Suppose both
L and L*=Hom_R(L,R) have finite K-dimension. Then

    Hom_R(R⊕L,−):ref R → ref End_R(R⊕L)

is an equivalence and sends proj R into projectives.

Proof. Put E=ref R and U=add(R⊕L). The general restriction theorem in
[the ring-extension note](2026-09-23-215946-ring-extension-and-failure-of-least-representatives.md#completion-and-restriction-do-not-require-hom-finiteness)
reduces the assertion to finite presentation of E(−,Y)|U and E(Y,−)|U
for every Y∈E.

The module Y is finitely generated, so Hom_R(Y,L) is a subspace of a finite
sum of copies of L. Dualizing a finite presentation of Y* embeds Y in R^m
for some finite m; therefore Hom_R(L,Y) embeds in (L*)^m. Both Hom spaces
are finite-dimensional.

For H=E(−,Y)|U, generators of Y give generators at R, and a K-basis of
Hom_R(L,Y) supplies finitely many additional generators at L. Together they
give an epimorphism U(−,W)→H with W∈U. Its kernel restricts at R to the
kernel of an epimorphism between finitely presented R-modules W and Y,
which is finitely generated. At L its value is a subspace of Hom_R(L,W),
which is finite-dimensional by the preceding argument. These generators
give a finite presentation of H over U.

For E(Y,−)|U the same argument uses the finitely presented left modules
W* and Y*, and finite-dimensional Hom_R(W,L). Thus both restrictions are
finitely presented. Evaluation at R⊕L completes the proof. The images of
R and L are projective because both are summands of R⊕L.

## The Kronecker modules and the endomorphism rings

Put K=Q and let H=KQ for the Kronecker quiver

    1 --a,b--> 2.

Use right modules in this orientation. The indecomposable projectives are
P1=(K,K^2) with the two coordinate inclusions and P2=(0,K). The injectives
are I1=(K,0) and I2=(K^2,K) with the two coordinate projections. Thus
H=P1⊕P2 and DH=I1⊕I2, where D=Hom_K(−,K).

For λ∈K let R_λ=(K,K;a=1,b=λ). The arrow equations give

    End_H(R_λ)=K,
    Hom_H(R_λ,R_μ)=0                           (λ≠μ),
    Hom_H(R_λ,H)=0,
    Hom_H(DH,R_λ)=0,
    Hom_H(DH,H)=0.

There are exact sequences

    0→P2→P1→R_λ→0,
    0→R_λ→I2→I1→0.

For any subset T⊆Q define

    M_T = H ⊕ DH ⊕ ⨁_{λ∈T} R_λ,
    A_T = End_H(M_T).

The direct sum can be infinite. Its endomorphism ring is nevertheless an
ordinary unital Q-algebra. The functor Hom_H(M_T,−) identifies add M_T with
proj A_T, where add still permits only finite sums and their summands.

## Adding one missing regular simple preserves reflexive completion

Fix T and λ∉T, write M=M_T and R=A_T, and put

    L = Hom_H(M,R_λ).

We show L∈ref R and dim_K L=dim_K L*=2. The preceding adjoining lemma
will then imply

    [A_T] ≤ref [A_{T∪{λ}}].                    (1)

### Conjugacy and evaluation

Because H is a summand of M, Hom_H(M,−) is fully faithful on Mod H.
Here is an explicit argument, valid although M is infinite-dimensional.
An R-linear map Hom_H(M,X)→Hom_H(M,Y), restricted to the H-summand, gives
an H-linear map f:X→Y. Compatibility with every map H→M says that the
original map sends h:M→X to fh. Such maps H→M detect every element of M.
Consequently

    L* = Hom_R(L,R) ≅ Hom_H(R_λ,M).             (2)

For double conjugacy, let θ:Hom_H(R_λ,M)→End_H(M) be left R-linear.
Project to the DH-summand of M. The resulting map

    Hom_H(R_λ,DH) → Hom_H(M,DH)

is, under the usual identifications, an H-linear map DR_λ→DM. Since R_λ
is finite-dimensional, this is the dual of a unique map g:M→R_λ. For every
v:M→DH, left R-linearity gives

    v θ(h) = (vh)g = v(hg).

The module DH is an injective cogenerator of Mod H, so θ(h)=hg. Thus
L**≅Hom_H(M,R_λ)=L, compatibly with canonical evaluation.

The Hom vanishings above, and finite generation of R_λ, give

    Hom_H(M,R_λ)≅Hom_H(H,R_λ),
    Hom_H(R_λ,M)≅Hom_H(R_λ,DH).

Both spaces have K-dimension two.

### Finite presentations on both sides

Every map M→R_λ vanishes on DH and on all R_μ with μ∈T. Its H-component
factors through P1→R_λ. Applying Hom_H(M,−) to the projective sequence
therefore gives an exact sequence of right R-modules

    0→Hom_H(M,P2)→Hom_H(M,P1)→L→0.

The first two terms are finitely generated projectives, since P1,P2∈add M.

Every map R_λ→M has image in DH and extends across R_λ→I2, since DH is
injective. Applying Hom_H(−,M) to the injective sequence gives

    0→Hom_H(I1,M)→Hom_H(I2,M)→Hom_H(R_λ,M)→0,

with finitely generated projective left R-modules in the first two terms.
By (2), L* is finitely presented as well. This proves L∈ref R.

Full faithfulness of Hom_H(M,−) identifies

    End_R(R⊕L) ≅ End_H(M⊕R_λ)=A_{T∪{λ}}.

The adjoining lemma now proves (1), including the projective-containment
condition in the definition of ≤ref.

## Two rings comparable in both directions

Take

    T={0,1,2,3,...},
    U={0,2,3,4,...}=T\{1}.

Equation (1) gives [A_U]≤ref[A_T]. Twisting Kronecker modules by the
automorphism that replaces b by b+2a translates the regular parameters
by two (choose the direction of twisting accordingly). It preserves H
and DH up to isomorphism. Thus

    A_T ≅ A_{T+2},
    T+2={2,3,4,...}⊆U=(T+2)∪{0}.

Another application of (1) gives [A_{T+2}]≤ref[A_U]. Therefore

    [A_T]≤ref[A_U] and [A_U]≤ref[A_T].          (3)

Both comparisons are induced by explicit endomorphism enlargements preserving
the two-sided finitely presented reflexive categories.

## The two rings are not Morita equivalent

### Recovering the finite-dimensional module subcategory

For W⊆Q, an object of add M_W has finite-dimensional endomorphism algebra
over Q exactly when it belongs to

    C_W=add(H⊕DH⊕{R_λ:λ∈W}).

To justify the assertion about all direct summands, arrange M_W in three
groups H, ⨁R_λ, DH. Maps between distinct groups go only

    H → ⨁R_λ → DH,       and H → DH.

The diagonal endomorphism algebras are End_H(H), ∏_{λ∈W}Q and End_H(DH).
The ideal consisting of off-diagonal blocks and the radicals in the two
finite-dimensional diagonal blocks is nilpotent. Its quotient is

    Q^2 × (∏_{λ∈W}Q) × Q^2.

For an idempotent in a finite matrix ring over A_W, its image in this
quotient is conjugate to the idempotent describing a finite multiplicity
for each of P1,P2,I1,I2 and a uniformly bounded multiplicity for each R_λ.
Choose the corresponding block-diagonal lift. Idempotents equal modulo a
nilpotent ideal are conjugate, and units lift modulo that ideal. Hence every
object of add M_W is isomorphic to such a direct sum. If infinitely many
regular multiplicities are nonzero, projections to those summands give
infinitely many linearly independent endomorphisms. This proves the assertion.

A Morita equivalence A_T∼A_U would give an additive equivalence
add M_T≃add M_U. Every additive functor between Q-linear categories is
automatically Q-linear, since division by nonzero integers in each Hom group
is unique. It therefore preserves finite-dimensional endomorphism algebras
and restricts to a Q-linear equivalence

    C_T ≃ C_U.                                 (4)

### Recovering the projective H-modules inside C_W

An indecomposable X∈C_W is projective over H exactly when the functor

    D Hom_H(X,−)|C_W

is representable as Hom_H(−,Y)|C_W for some Y∈C_W. For a projective X,
the representing object is its Nakayama image D Hom_H(X,H), which belongs
to add DH. For X=I1,I2 or R_λ, the earlier vanishings give Hom_H(X,H)=0.
Representability evaluated at H would force Hom_H(H,Y)=0 and hence Y=0,
contradicting the value D End_H(X) at X. These are all indecomposables in C_W.

Thus (4) must carry proj H onto proj H. Since H is basic, the equivalence
sends H to an isomorphic copy of H. Choosing that isomorphism gives an
automorphism α of H. The natural maps on Hom_H(H,X) then identify the
equivalence on every X∈C_T with twisting its H-action by α.

An automorphism of the Kronecker algebra, after inner conjugation of the
primitive idempotents, fixes the vertices and acts by an invertible Q-linear
change of basis of the two arrows. Its action on the regular parameters is
therefore a fractional linear transformation in PGL_2(Q). Consequently (4)
would imply

    g(T)=U for some g∈PGL_2(Q).                 (5)

### No such fractional linear transformation exists

Write g(x)=(ax+b)/(cx+d). If c≠0, the values g(n) tend to a/c as n→∞.
They would then be infinitely many distinct integers in a bounded real
interval, which is impossible. Thus g is affine, g(x)=ux+v.

Since its values on 0 and 1 are integers, u and v are integers. Since all
g(n) are nonnegative, u>0. Since U contains consecutive integers, u=1.
The minimum of U is zero, so v=0. But g(T)=T≠U, contradicting (5).

Therefore A_T and A_U are not Morita equivalent. Together with (3), this
refutes antisymmetry of ≤ref on Morita classes of arbitrary rings.

## Common upper bounds still exist

For arbitrary rings, an equivalence F:ref A→ref B still gives a common
upper bound C=End_B(B⊕F(A)). In ref B both proj B and F(proj A) are
reflexively dense, so their additive union is reflexively dense by the
general common-enlargement theorem in the ring-extension note. Its generator
is B⊕F(A). Evaluation at that generator gives the required two comparisons.
Conversely, a common upper bound gives reflexive equivalence by composition.

Thus common-upper-bound existence does not supply antisymmetry. On all rings
the relation is a preorder; one obtains a poset by additionally identifying
mutually comparable classes. On semiperfect rings no further identification
beyond Morita equivalence is needed. The inclusion poset rd(E) remains a
genuine poset for every fixed completion E.

## Canonical implications

- Record the failure of arbitrary-ring antisymmetry, with the semiperfect
  positive statement, as claim 78.
- Keep the arbitrary-ring common-enlargement assertion separate from any
  claim of antisymmetry and from arbitrary finite adjoining.
- The example is a symbolic constructing-agent proof. No computational
  certificate, independent audit, literature-novelty claim or paper edit is
  involved.
