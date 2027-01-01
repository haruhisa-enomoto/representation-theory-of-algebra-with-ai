# Independent tests on a one-dimensional simple and on its endomorphism algebra

Date: 2027-01-01T10:24:07+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Fix a consistent computably axiomatized T extending ZFC. The first
two results use a **single one-dimensional simple** as source.
We may take the field to be 𝔽₂. In fact the prescribed alternatives
are consistent simultaneously over all fields.

## 1. Independent self and regular vanishing

There is one connected finite-dimensional algebra Λ and a simple U
with the following properties. It has infinite projective dimension,
Hom(U,Λ)=0 and no first or second self-extension. The two tests

    Extⁱ(U,U)=0 for all i>0,        Extⁱ(U,Λ)=0 for all i>0            (1)

have **all four** answers jointly consistent with T. Equivalently
one can use infinite grade for the second test. Both vanishings hold
in ordinary arithmetic. In particular it can be independent whether
a *specified simple* is an Auslander–Reiten counterexample.

More generally, for any finite s we can mark s simple projectives
F_j on that table. All s+1 positive Ext vanishing assertions from
U to U,F₁,…,F_s are freely independent. The regular vanishing is
equivalent to the conjunction of the tests for F₁,…,F_s.
One can require **eventual** vanishing to give the same answers
as positive vanishing for all these tests.

### A calculation over the two-simple algebra

Use [the two-vertex construction](2027-01-01-101815-self-orthogonality-of-one-simple-at-radical-cube-zero.md) with the notation
there. Write C=B⊗B, S for the new simple, A for the algebra with
eAe=C and c the new vertex. Use P₀ in place of P for its bottom-left
bimodule. For an additional right C-module P_j of the same kind set
N_j=DP_j. Define an A-module Y_j by

    eY_j = N_j,           cY_j = Hom_C(B,N_j).

The upper-right B acts by evaluation. The lower-left P₀ and the
radical of cAc act by zero, compatible with the products. Write

    F_j(z) = ∑_{i>0} dim Tor_i^C(P_j,B) zⁱ       (including j=0),
    H(z)   = ∑_{i≥0} dim Extⁱ_A(S,S) zⁱ = 1/(1−z²F₀(z)).

We use F_j(z) for the series and F_j without argument for the
simple projective constructed below. We have

    ∑_{i≥0} dim Extⁱ_A(S,Y_j) zⁱ = z F_j(z) H(z).                    (2)

Here is a direct verification. Compute maps from the relative
vertex bar resolution of S to Y_j. Read a word in the direction
of action from c. A completed section returning to c contributes
the dual complex of §3 of the cited proof. A word may have any
number of these sections. The remaining terminal piece either
has length zero with coefficient cY_j or goes from c to e via
B followed by letters of rad C, with coefficient N_j. Its
cochain complex starts

    Hom_C(B,N_j) → Homₖ(B,N_j) → Homₖ(rad C ⊗ B,N_j) → ⋯ .

This is the ordinary bar for RHom_C(B,N_j), shifted by one and
augmented by the inclusion of its degree-zero kernel. There is
no additional differential between the pieces. The bar products
across c vanish, and the target action on returning letters P₀
and rad(cAc) is zero. Thus Künneth gives (2), with the augmentation
removing exactly degree-zero Hom. The construction is free integrally
since Hom_C(B,N_j)=D(P_j⊗_C B) is dual to the fixed top in the
two-vertex proof.

### Passing to infinite grade

Fix an integral algebra K with a scalar left module L satisfying

    RHom_K(L,K)=0,                 RHom_K(L,L)≃k

on every field fibre. Use the [finite preparation in §4](2027-01-01-100525-finitely-generated-modules-and-simultaneous-independence-over-zfc.md)
and the injective line there. To ensure connectedness with scalar
center replace the resulting K₀ by the triangular algebra with
diagonals K₀,k and upper corner K₀. Inflation of the old line is
induction along the old idempotent, so both assertions persist
by adjunction. Indeed the restriction of the new regular module
is two old regular summands. Commuting with the upper corner forces
the center to be scalar.

Put G=K⊗A, U=L⊗S and V_j=D(L⊗Y_j). Then U has zero derived
regular dual over G by Künneth. Its self-Ext and its Ext into
L⊗Y_j are exactly the ones above. Now take

    Λ = ( G     0  )
        ( V    k^s ),             V with jth row V_j.

This is connected because G is connected by the center calculation
and every row is nonzero. Use U by inflation. Its old restriction
shows that it has infinite pd, since restriction to G preserves
projectives and its derived G-dual vanishes. Write F_j for the
projective simple at the jth new vertex, with idempotent f_j.

Inducing a G-projective resolution of U gives a triangle

    ⊕_j F_j ⊗ (V_j ⊗ᴸ_G U)  →  Λe_G ⊗ᴸ_G U  →  U  → ,

where e_G is the old idempotent. Mapping into U gives its original
self-Ext, as maps from the first term vanish. Mapping into Λ or
F_j kills the middle term by adjunction. Thus for i>0,

    Extⁱ_Λ(U,F_j) ≅ Ext^{i−1}_G(U,L⊗Y_j),
    Extⁱ_Λ(U,Λ) ≅ ⊕_j Extⁱ_Λ(U,F_j) ⊗ f_jΛ.

There is no degree-zero map to either target. This is also the
induction calculation in [the fixed counterexample tests, §3](../../representation-at-infinity/notes/2026-12-24-145144-undecidable-counterexample-tests-on-a-fixed-algebra.md).
The positive series to each F_j is therefore z²F_j(z)H(z).
All tests now follow by making the s+1 streams independently empty
or infinite using [the proof-search lemma](2027-01-01-100525-finitely-generated-modules-and-simultaneous-independence-over-zfc.md). In
a nonempty stream print forever. In ordinary mathematics all are
empty. Taking s=1 proves (1).

With F₀(z)=0 fixed one may also use the [ordinary streams for the
theory T⁺](2027-01-01-102118-independence-with-all-ordinary-halting-questions-settled-correctly.md), under its stronger consistency hypothesis.
Then even from one simple the s questions of *eventual* vanishing
to the s simple projectives are independently variable while every
standard ordinary halting question has its correct answer.

## 2. Both Tachikawa tests and dominant dimension

Keep G=K⊗A and M=L⊗S from the construction before adjoining sinks.
Take the symmetric trivial extension R=G⋉DG and inflate M to R.
Form the endomorphism algebra

    Γ=End_R(R⊕M)ᵒᵖ.

Both algebras are connected. The quotient of R by a nilpotent ideal
is G, and the regular summand of the generator ties the additional
summand to its block. All data are free integrally. The trace of the
trivial extension identifies R with DR, so Hom_R(M,R)=DM on the
lattice too, and M is a line.

Then M is a nonprojective one-dimensional simple, Γ is not
self-injective, and the following assertions are equivalent and
independent of T.

* M has no positive self-extension over R (a Tachikawa II witness).
* Γ has infinite dominant dimension (a Nakayama witness).
* Extⁱ_Γ(DΓ,Γ)=0 for every i>0 (a Tachikawa I witness).
* Γ fails Strong Nakayama, equivalently here Generalized Nakayama,
  on either side.
* Any one of the four finitistic dimensions of Γ is infinite.
* The finite modules of finite pd over Γ have infinitely many
  indecomposables up to isomorphism, equivalently on this family
  they are not contravariantly finite.

The equivalence is on this input. Each universal conjecture mentioned
here already has counterexamples. In ordinary mathematics all displayed
assertions hold for the given input.

**Proof.** The self-extension algebra of M is unchanged by passage
to R. Indeed DG⊗ᴸ_G M is zero by duality from RHom_G(M,G)=0.
Thus R⊗ᴸ_G M is the inflated M, and induction adjunction applies.
M is nonprojective since a nonzero projective has nonzero product
with the dual ideal, as seen on each primitive summand. Its stable
endomorphism ring is k. This argument agrees with the
[symmetric construction, §6](../../representation-at-infinity/notes/2027-01-01-100306-undecidable-self-orthogonality-for-rigid-bricks-over-one-symmetric-algebra.md) of Codex
/root/singularity. Put

    t = inf { i>0 | Extⁱ_R(M,M)≠0 },        d = t+1,

allowing ∞. Apply [the extra-vertex calculation, Theorem 1 and
§2](../../representation-at-infinity/notes/2027-01-01-095940-finite-projective-dimensions-and-the-simple-extension-algebra-at-an-extra-vertex.md) by the same constructing agent, proved/agent.
It gives ordinary and big finitistic dimensions and dominant
dimension all equal to d on both sides. The first positive
regular Ext from DΓ is in degree t with the same ∞ convention.
For finite-pd indecomposables it gives the old projectives and
one for each finite interval with endpoints in [0,d] and step
two, and the asserted criterion for approximations.

For the Nakayama statements, let f be the new idempotent and e
the old one in Γ, with Γ/ΓeΓ=k. Its simple N has grade d by
formula (5) of that proof. Indeed the old projectives are
injective with no maps from N. Applying Hom_R(R⊕M,−) to an
injective resolution of M gives old projective-injectives,
with first positive cohomology in degree t supported at f.
This gives the grade d by dimension shifting. Further, for
a finite Γ-module X with Hom(X,Γ)=0 we have

    0=Hom(X,Γe)=Hom(X,D(eΓ))=D(eX).

Thus X is a sum of copies of N, proving the equivalence of the
two failures. Use the dual construction for the other side.
Finally the self-Ext of M is exactly (2) of the two-vertex proof,
with independently selectable empty or nonempty input. This
proves all assertions.

## 3. Varying only the module on a fixed symmetric algebra

The [rigid brick construction, §§1,6–8](../../representation-at-infinity/notes/2027-01-01-100306-undecidable-self-orthogonality-for-rigid-bricks-over-one-symmetric-algebra.md) gives
a version with fixed symmetric algebra R and varying M. Use its
stream for W_j, interleaving all indices and taking new distinct
members at each required print. Its only fixed large input is the
scalar infinite-grade example, supplied as above. Distinct rows
give pairwise Hom-orthogonal nonprojective rigid bricks. Positive
self-Ext occurs in consecutive pairs, exactly one pair per report
in the row. Its positive products vanish.

Assign rows computably to theory indices and addresses, and on
each address choose zero, one, or infinitely many reports by the
ordinary proof-search program. On a **single symmetric algebra
chosen before T**, for any consistent T the corresponding infinite
list of modules therefore admits any independent combination of
the following three answers in the same model.

    positive self-Ext                  none       finite nonempty    infinite
    ordinary and Tate self-Ext algebras
    finitely generated                 yes        yes                no
    left and right Noetherian          yes        yes                no
    ordinary dimension series rational yes        yes                no

These are exactly the criteria in the cited proof. They do not
require any projectivity choice varying with the model. The
endomorphism algebras in §2 on these same M have the infinite
dimensions there precisely for the first answer. Using the
ordinary enumerations from §3 of the logical argument for T⁺ on
a disjoint set of rows leaves independent choices between the
last two answers even with all true Π⁰₁ statements added. As
usual this version assumes consistency of T⁺.
