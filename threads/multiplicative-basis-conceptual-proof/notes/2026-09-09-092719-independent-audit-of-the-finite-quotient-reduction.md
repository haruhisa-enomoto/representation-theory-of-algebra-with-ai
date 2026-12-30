Date: 2026-09-09T09:27:19+09:00
Agent: Codex; audit by independent subagent extension_criterion_audit

Original audit date: 2026-09-09T09:20:05+09:00
Agent: Codex, independent subagent extension_criterion_audit

# Audit of the finite-quotient extension reduction

The mathematical argument is correct for finite-dimensional modules. The corner projection is surjective and preserves both lattice operations; the ideal lattice is finite; only finitely many finite-dimensional indecomposables are nonfaithful; and every finite-dimensional module has the asserted extension description with quotient over one fixed representation-finite algebra B.

The standalone candidate needs an explicit finite-dimensional module convention. Its phrases “any right A-module” and “every A-module,” followed by a finite-direct-sum conclusion, are false if read as including arbitrary infinite-dimensional modules. Two other precision improvements are to fix the primitive idempotent system in the product bound and to write the canonical sequence using MI before choosing an identification with S_f^r.

I checked `finite-quotient-extension-reduction.md` directly from ordinary finite-dimensional algebra. No classification, computation, earlier audit verdict, no-gap result, Brauer–Thrall theorem, normalization theorem, or covering result was used. Universal detection is outside this audit.

## 1. Corner projection and its image

Fix a complete set e_1,…,e_n of pairwise orthogonal primitive idempotents with sum 1. For any selected e=e_i and f=e_j, let C=eAf. The map I↦eIf from two-sided ideals to corner subbimodules preserves sums by linearity. It preserves intersections because a vector lying in both eIf and eI'f lies in I∩I' and is fixed by left multiplication by e and right multiplication by f. Thus

e(I∩I')f = eIf ∩ eI'f.

Surjectivity is also valid. If L⊆eAf is an eAe–fAf subbimodule, let ALA mean the linear span of all aℓb. Since ℓ=eℓf, each corner term satisfies

e(aℓb)f = (eae)ℓ(fbf) ∈ L.

Conversely each ℓ∈L belongs to e(ALA)f, by using the units e and f. Therefore e(ALA)f=L. No off-diagonal product enlarges the recovered corner. As a surjective lattice homomorphism from a distributive lattice, the corner map gives a distributive subbimodule lattice on C.

## 2. Why each corner has finitely many subbimodules

Put R=eAe and S=fAf. These are finite-dimensional local algebras, and algebraic closure gives R/rad R=S/rad S=k. In Lambda=R⊗S^op, the ideal

N=(rad R)⊗S^op + R⊗rad(S^op)

is nilpotent. Explicitly, if (rad R)^p=0 and (rad S)^q=0, the two summand ideals commute and N^(p+q−1)=0. The quotient Lambda/N is k. Hence Lambda is local with residue k. The natural action (r⊗s^op)c=rcs identifies corner subbimodules with Lambda-submodules.

The candidate's distributive-to-uniserial argument is correct. If N_1,N_2 were incomparable submodules, their images in (N_1+N_2)/(N_1∩N_2) would be nonzero and disjoint, with direct sum equal to that quotient. Each image has a simple submodule, and the two simples are both k as Lambda-modules. Their direct sum contains the two coordinate lines and the diagonal line. These are three different Lambda-submodules giving the usual nondistributive diamond. A submodule lattice of a subquotient is an interval in the original submodule lattice, so this contradicts distributivity.

Thus C is uniserial as a bimodule. Distinct comparable finite-dimensional submodules have different dimensions, so there are at most dim_k C+1 of them. A composition series attains every intervening dimension, since the unique simple Lambda-module has dimension one; therefore the count is exactly dim_k C+1. The zero corner has one submodule, in agreement with the formula.

## 3. Finitely many ideals and nonfaithful indecomposables

Every ideal I decomposes as the vector-space direct sum of e_i I e_j over the fixed primitive system. Consequently the map from ideals to their tuple of corner subbimodules is injective. It yields the finite bound

number of ideals of A ≤ product over 1≤i,j≤n of (dim_k e_i A e_j + 1).

The tuple map need not be onto the product, and the proof never requires that assertion. This distinction causes no problem for the upper bound.

For a nonzero nonfaithful finite-dimensional indecomposable M, its annihilator is a nonzero proper ideal. Then M is a module over A/ann(M). An inflated quotient module has exactly the same submodules and endomorphisms when viewed as an A-module, so indecomposability and isomorphism classes are unchanged by inflation. Minimality makes each proper quotient representation-finite. There are finitely many ideals, so the union of these finite sets of indecomposable quotient modules is finite.

This proves the exact finite-dimensional assertion. It uses no bound on their dimensions and no passage from an infinite list of quotients to a supposedly finite union.

## 4. The square-zero ideal and the endpoint orientation

If A were a nontrivial product of algebras, each factor would be a proper quotient and thus representation-finite. Modules over a finite product decompose over its factors, so A would then be representation-finite. This proves connectedness. Also J=rad A is nonzero, since a semisimple finite-dimensional algebra has only finitely many indecomposables.

Let m≥1 be maximal with J^m≠0. Choose a nonzero corner e_i J^m e_j and a nonzero u in it. Because J J^m=J^m J=0, all actions on J^m factor through A/J. Basicness and algebraic closure give A/J≅k^n. Thus on the vector u=e_i u e_j, left multiplication acts through the i-th scalar coordinate and right multiplication through the j-th scalar coordinate. It follows that I=ku is a two-sided ideal, rather than merely a vector subspace of a two-sided ideal.

Both JI and IJ are zero. Since I⊆J, also I^2=0, including when i=j. The ideal is nonzero and proper, so B=A/I is representation-finite by minimality.

For right modules the simple endpoint is S_f for f=e_j, exactly as in the candidate. Indeed (MI)J=M(IJ)=0, while every element of MI satisfies (mu)f=mu and is killed by all other primitive idempotents. Thus MI is semisimple supported at the right endpoint f. With finite-dimensional M, it is isomorphic to S_f^r for a finite integer r. The index is f, not e.

If M is faithful, MI cannot be zero because I is a nonzero ideal. Hence r>0 for faithful M.

## 5. Extension reduction and its limits

The canonical exact sequence is

0 → MI → M → M/MI → 0.

The quotient N=M/MI is annihilated by I, so it is a B-module. After choosing an isomorphism MI≅S_f^r, this has the displayed endpoint form in the candidate. Writing MI as a particular direct sum S_f^r involves a choice of coordinates; the submodule MI itself is canonical.

Choose representatives W_1,…,W_s of the finite-dimensional indecomposable B-modules. Any finite-dimensional B-module decomposes as a finite sum of indecomposables, by induction on dimension. Hence

N ≅ direct sum over j of W_j^(n_j)

for finite nonnegative multiplicities n_j. This proves the claimed surjectivity on finite-dimensional objects from the extension problem with left endpoint S_f^r and right endpoint in the additive closure of the fixed finite list.

The extensions here are A-module extensions, that is, classes in Ext_A^1(N,S_f^r). They are not required to be extensions over B. A faithful middle term cannot be a B-module. For this reason the reduction does not replace the problem with the representation theory of B alone.

The stated caveats are correct:

- For any A-map h:M→M', one has h(MI)⊆M'I, by h(mi)=h(m)i. Thus the canonical filtration is functorial.
- For an arbitrary extension with endpoints annihilated by I, the middle term E only satisfies EI⊆the displayed kernel. Equality need not hold. A split extension with a nonzero S_f summand is already a B-module, so EI=0 while the chosen kernel is nonzero.
- An arbitrary chosen extension kernel need not be preserved by all middle-term maps. In the split middle term S_f⊕S_f, an automorphism exchanging the two summands moves the designated first summand.
- Equivalence of extensions with fixed endpoint identities implies isomorphism of middle terms, but the converse need not hold. The candidate correctly avoids identifying these classification problems.

Neither finite ideal count nor this description of every object proves that a single indecomposable pair has two independent extension classes after quotienting by endpoint radicals. No such inference occurs in the checked argument.

## Required and optional precision edits

1. State at the outset that every module considered is finite-dimensional, and change “any right A-module” to “any finite-dimensional right A-module.” Without this restriction, take M to be an infinite direct sum of nonzero copies of B: then MI=0 and N=M cannot be a finite direct sum of finite-dimensional W_j. The proof does not cover that literal scope.
2. Specify one fixed complete orthogonal primitive system before the corner decomposition and the product bound. The product ranges over its n^2 ordered pairs, not over all primitive idempotents in A.
3. Prefer to display the canonical sequence with MI and M/MI, then state its form after choosing MI≅S_f^r. It is also useful to name Ext_A explicitly when describing the extension problem.

With these scope and presentation clarifications, the reduction passes without a substantive proof repair. This audit created only this scratch report and made no canonical edits or data/ outputs.

The [durable proof](2026-09-09-092719-finite-quotients-and-the-extension-detection-boundary.md) incorporates all scope and presentation clarifications listed above.
