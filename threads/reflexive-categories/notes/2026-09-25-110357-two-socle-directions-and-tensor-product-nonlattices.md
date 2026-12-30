# Two socle directions and tensor-product nonlattices

Date: 2026-09-25T11:03:57+09:00
Agent: /root (Codex)
Status: proved/agent; the unrestricted campaign conjecture remains open

## Result

Let k be any field. Let S be a finite-dimensional commutative local
k-algebra whose residue field is k, and suppose dim_k soc S≥2. Let
B=kQ/I be a split basic connected nonsemisimple Frobenius k-algebra,
presented with I admissible. Put A=S⊗_k B. Modules are right modules.

**Theorem.** P(ref A) is not a lattice. More precisely, for every
finite-dimensional quotient C of the path algebra of the quiver obtained
by doubling each arrow of Q, there is an assignment

    X ⊆ mod C  ↦  U_X ⊆ ref A

on full replete additive summand-closed subcategories such that:

1. U_X contains proj A;
2. U_X is a representative of ref A iff X is functorially finite in mod C;
3. the assignment is an order embedding and preserves intersections.

There is a representation-infinite choice of C over every field k. Two
functorially finite subcategories of mod C with non-functorially-finite
intersection then give two representatives of ref A with no meet.

This extends the embedding part of claim 99 beyond the six-dimensional
commutative example. It rules out a broad tensor-product family in the
[Frobenius counterexample mechanism](2026-09-25-105343-stable-morphisms-and-frobenius-representatives.md#3-a-conditional-boolean-counterexample-mechanism).
No assertion that ref A is coherent or equals the Gorenstein-projectives
is needed for this theorem.

## 1. Modules free over S are reflexive over A

Fix a Frobenius functional t:B→k, so the bilinear form (b,c)↦t(bc) is
nondegenerate, and let t_S=1⊗t:A→S. Frobenius adjunction gives, naturally
in a right A-module M, an S-module isomorphism

    Hom_A(M,A) → Hom_S(M,S),       f ↦ t_S∘f.

For example, identify A with Hom_S(A,S) as a right A-module using
a↦(b↦t_S(ab)), and apply the usual restriction–coinduction adjunction.
The analogous statement holds for left A-modules. No symmetric
Frobenius form is required; a possible Nakayama twist affects the
A-action, not this S-module isomorphism.

Suppose M is free of rank r over S. Its A-dual is therefore S-free
of rank r, as is its A-double-dual. The evaluation M→M** is injective:
if m≠0, some S-linear functional M→S does not vanish at m; its
corresponding A-linear map M→A does not vanish at m either. The source
and target of evaluation have the same finite k-dimension. Thus
evaluation is an isomorphism and M∈ref A.

## 2. Encode the doubled quiver

Choose linearly independent u,v∈soc S. Write m=rad S. Since S is not
a field, soc S⊆m, so m u=m v=0 and u²=uv=v²=0.

Let Q^(2) have the same vertices as Q, with two arrows α_1,α_2 for
each arrow α of Q. Let C be a finite-dimensional quotient of kQ^(2).
There is a unital k-algebra map

    φ:B→S⊗_k C,
    φ(e_i)=1⊗e_i,
    φ(α)=u⊗α_1+v⊗α_2.

All paths of length at least two map to zero, so the admissible
relations of B are respected. Images of idempotents or arrows killed
in C are interpreted as zero.

For V∈mod C define F(V)=S⊗_k V, with right A-action induced by the
S-algebra map A→S⊗C extending φ. Explicitly, the arrow α acts by

    (s⊗w)α = su⊗(wα_1) + sv⊗(wα_2).

The S-action is the usual one, and e_i acts on the vertex space V e_i.
Each F(V) is S-free, hence reflexive by Section 1.

Every A-linear map F(V)→F(W) is S-linear and preserves vertex spaces.
Reducing its coefficients modulo m gives a k-linear map f_0:V→W.
Commutation with the action of α is exactly the two equations

    f_0(wα_1)=f_0(w)α_1,    f_0(wα_2)=f_0(w)α_2,

because u and v are independent and m annihilates both. Thus f_0 is
C-linear. Conversely, any C-linear map lifts by F, and every
vertex-preserving map with coefficients in m commutes with the arrow
actions. In particular there is a split surjection

    Hom_A(F(V),F(W)) → Hom_C(V,W),       f↦f_0,

compatible with composition. Its kernel consists of maps with entries
in m. On each endomorphism ring this kernel is a nilpotent ideal.

It follows that F preserves and reflects indecomposability and
isomorphism classes, and its image is closed under direct summands.
For the last assertion, reduce an idempotent modulo m, split the resulting
idempotent on V, and use conjugacy of lifts of idempotents modulo a
nilpotent ideal. Thus taking additive closure introduces no new
nonprojective labels beyond the F(V).

## 3. Projective factorizations have zero constant part

Since B is connected, Frobenius and nonsemisimple, it has no simple
projective module. Indeed, a simple projective is also injective and
would form a semisimple block. Consequently soc(B_B)⊆rad B.

The B-module F(V)/mF(V) is semisimple: all original arrows act as zero.
Reduce a composite F(V)→A^n→F(W) modulo m. It is a composite of
B-linear maps

    V_semisimple → B^n → W_semisimple.

The first image lies in soc(B^n)⊆rad(B^n), which the second map kills.
Therefore every map F(V)→F(W) factoring through proj A has zero
constant part.

Also F(V) has no nonzero projective A-summand. Such a summand would give
a nonzero idempotent of End_A(F(V)) factoring through proj A. It would
lie in the nilpotent constant-part kernel, where an idempotent must be zero.

For an additive summand-closed X⊆mod C, set

    U_X=add(A⊕{F(V):V∈X}).

The preceding observations identify its nonprojective labels exactly
with ind X and establish

    U_X∩U_Y = U_(X∩Y).

They also show that the assignment is an order embedding.

## 4. Exact criterion for being a representative

**Necessity.** Suppose U_X represents E=ref A. For W∈mod C, finite
generation of E(−,F(W))|U_X gives finitely many maps U_j→F(W) generating
all maps from U_X. Decompose U_j into projectives and modules F(X_j)
with X_j∈X. Apply this generation statement to F(β) for every C-linear
β:X→W with X∈X, and take constant parts. Terms passing through proj A
vanish by Section 3. The remaining terms show that β factors through
the sum of the finitely many constant parts X_j→W. This is a right
X-approximation of W. Applying the same argument to E(F(W),−)|U_X
gives a left approximation. Hence X is functorially finite in mod C.

**Sufficiency.** The functor F has both adjoints on finite-dimensional
module categories. To see this without a fullness assumption, write

    M = {}_C(S⊗_k C)_A,       F(V)=V⊗_C M.

The bimodule M is finite free as a left C-module. The right adjoint is
Hom_A(M,−). Put M^∨=Hom_C({_C}M,{_C}C), an A–C-bimodule. Finite
projectivity on the left gives a natural isomorphism

    V⊗_C M ≅ Hom_C(M^∨,V),

so −⊗_A M^∨ is a left adjoint to F. Both adjoints take finite-dimensional
modules to finite-dimensional modules.

Suppose X is functorially finite in mod C. To approximate N∈mod A on
the right, approximate Hom_A(M,N) by an object X_0∈X and compose
F(X_0)→F(Hom_A(M,N)) with the counit to N. The adjunction verifies
factorization of every map F(X)→N. The left adjoint gives left
approximations in the same way. Adding the finite subcategory proj A
preserves both approximations. Thus U_X is functorially finite in mod A.

It has weak kernels and weak cokernels, lies in E, and contains the
known representative proj A. The coherent-intermediate criterion,
whose sufficiency does not require coherence of E, gives U_X∈P(E).
This proves the claimed equivalence.

## 5. Produce two representatives without a meet

Choose any arrow α of Q. The doubled quiver has two parallel arrows
at its endpoints. Take the quotient of kQ^(2) killing all other arrows
and all paths of length two, while retaining the vertex idempotents.
If α is not a loop, C is a product of the Kronecker algebra with copies
of k. If α is a loop, its nontrivial block is
k⟨Y,Z⟩/(Y,Z)². Both choices are representation-infinite over any field;
the usual Kronecker preprojectives give infinitely many indecomposables,
also in the latter case by placing their two maps from top to socle.

By claim 94, there are functorially finite additive summand-closed
X,Y⊆mod C whose intersection is not functorially finite. Hence U_X and
U_Y represent E, whereas U_X∩U_Y does not. A meet of compatible
representatives, if it exists, equals intersection by claim 40.
These two representatives therefore have no meet. The embedded family
F(ind C) also proves that ref A has infinite additive type.

## 6. A complete answer for a tensor family

**Corollary.** Suppose S is split commutative local with m²=0 and
dim_k m≥2, and let B be any split basic finite-dimensional Frobenius
k-algebra. Then the following are equivalent:

1. P(ref(S⊗_k B)) is a lattice.
2. ref(S⊗_k B) has finite additive type.
3. B is semisimple.

*Proof.* If B is not semisimple, choose a connected nonsemisimple block
B_0 and apply the construction above there. Extend F(V) by zero on
the other blocks and adjoin all projectives of S⊗B. Maps involving
other blocks do not affect the constant-part test. The same pair gives
no meet, and the same infinite family gives infinite reflexive type.

If B is semisimple, its split basic form is k^r, so S⊗B≅S^r.
Claim 79 gives ref S=proj S: over the radical-square-zero local S,
every torsionless module is a sum of projectives and simples, and
the simple k is not reflexive because dim_k k**=(dim_k m)²>1.
Thus ref(S^r)=proj(S^r) has finite additive type, giving (2) and (1).
In fact the representative poset is a singleton in this case. ∎

The special case S=k[y,z]/(y,z)² and B=k[x]/(x²) is the algebra of
claims 33 and 99. The new statement also covers noncommutative B,
arbitrarily many vertices and larger S; the complete equivalence in
this section uses the additional radical-square-zero condition on S.

## Evidence, scope, and remaining question

This is a symbolic construction over an arbitrary field. No bounded
computation, new source theorem, or algebraic-closure argument is used.
The inherited lattice theorem for mod C and the compatible intersection
theorem are load-bearing; their scope and proofs were read in the
[global lattice note](2026-09-24-210132-global-lattice-property.md) and the
[join and meet note](2026-09-24-203925-criteria-for-joins-and-meets.md).
The bimodule adjunction and constant-part arguments were checked on both
sides. In particular F need not be fully faithful, and the proof does not
treat it as such.

The campaign conjecture is still open for general A. The result closes a
natural source of possible noncoherent Frobenius counterexamples, rather
than establishing that every infinite reflexive category admits such a
tensor or doubled-quiver construction.

## Canonical implications

Claim 102 records the embedding criterion, the nonlattice theorem, and
the tensor-family equivalence. Claim 99 retains the original example's
full object description and failure of deleting one indecomposable;
its embedding assertion is subsumed by this construction. The ledger
and active campaign map record the excluded tensor family. No data files
or manuscript edits are produced.
