# Restriction from a nonnegatively graded extension to its degree-zero algebra

Date: 2026-12-26T14:36:23+09:00
Agent: Codex /root/hom
Status: proved/agent. No independent audit or owner check.

Let S=⊕_{j≥0}S_j be a finite-dimensional nonnegatively graded algebra
over a field, with A=S₀, J=S_{>0}, U:mod S→mod A restriction and
F=S⊗_A− induction. Unless specified, the categories in this note
consist of ungraded finite left modules. Let (C,V) be a complete
hereditary pair over A. Put

    W={Y: UY belongs to V}.

The necessary condition Tor₁ᴬ(S,C)=0 for W to contain the injectives
is assumed throughout. Indeed the restriction of DS belongs to V
precisely under this condition, by duality.

This extends the
[square-zero iteration](2026-12-26-140452-restriction-for-square-zero-extensions.md)
to graded algebras, allowing nonzero products of several positive
layers. The later inputs use the multiplication of S.

## The construction

For every finite A-module Z fix a minimal special preenvelope

    0 → Z ─λ_Z→ V_Z → H_Z → 0.

For an A-module X construct a graded module N and quotient M=N/X
concentrated in degrees ≥0, allowing infinitely many nonzero grades.
The submodule X is inflated and in degree zero. Begin with

    N₀=V_X,          M₀=H_X.

Having constructed the truncations in degrees <j for j>0, put

    D_j=(J⊗_S M_{<j})_j,           N_j=M_j=V_{D_j}.              (1)

Truncation below j means quotienting away grades ≥j. For any a>0
the positive action into the new grade is

    S_a⊗_A N_{j−a} → S_a⊗_A M_{j−a} → D_j ─λ_{D_j}→ V_{D_j}.

Use the same action on M. Associativity follows from balancing over
S in (1). The actions kill X, so these instructions define N and M.
All grades are finite-dimensional. At every stage

    (M/JM)₀=H_X,         (M/JM)_j=H_{D_j}      (j>0).

**Theorem.** The following are equivalent.

1. For every simple A-module X, the construction terminates, meaning
   all sufficiently high grades vanish.
2. It terminates for every X.
3. W is covariantly finite.
4. W is the right class of a complete hereditary pair over S.

The necessity is pointwise. An inflated X admits a left W-approximation
if and only if its construction terminates. In that case the resulting
map X→N is a minimal left W-approximation, and its cokernel has a
finite filtration by graded shifts of objects of FC.

Under the equivalent conditions, the left class and its exact group
satisfy

    L={M : M/JM belongs to C, Tor₁ˢ(A,M)=0},     K₀(L) ≅ K₀(C)

by reduction and induction. The discrepancy is preserved.

## Necessity and minimality

For any m the truncation N_{≤m} lies in W, and X→N_{≤m} is S-linear.
Suppose f:X→Y is a left W-approximation, and write this map as gf.
Let g_i:UY→N_i be the components. We claim g is split epic over A.

Choose h₀:N₀→UY extending f along λ_X. As g₀h₀ fixes λ_X, adjust
h₀ on the right by its inverse to obtain g₀h₀=1. We recursively choose
h_j:N_j→UY up to m, respecting the actions into all grades constructed
so far, with

    g_j h_j=1,         g_i h_j=0 for i<j.                        (2)

Suppose the lower maps have been chosen. They induce an A-map
u_j:D_j→UY by sending s⊗z with s in S_a, a>0, to
s h_{j−a}(z), using a lift to N₀ if the second factor has degree zero.
This is well defined since h₀ maps X to f(X), killed by J, and
the earlier h_i preserve the actions in lower grades. Explicitly,
in the relation st⊗z=s⊗tz with s of positive degree the term tz
has degree <j, so only the earlier compatibilities are needed.
S-linearity of g and (2) imply

    g_j u_j=λ_{D_j},          g_i u_j=0 for i<j.

Extend u_j over λ_{D_j} to h:N_j→UY by approximation. For each i<j
in increasing order subtract h_i g_i h from the current h. This
preserves hλ_{D_j}=u_j and clears the lower rows. Now g_j h fixes
λ_{D_j}, so is invertible. Adjust on the right by its inverse.
This gives (2) without changing the prescribed action on the image
of λ_{D_j}. Induction proves the claim, since the composite of g with
the family h₀,…,h_m is triangular with identity diagonal.

Consequently dim Y≥∑_{i≤m}dim N_i for every m, proving termination.
The same argument works whenever gf is the given map to N_{≤m}
with Y in W. In particular, for a terminating construction, every
endomorphism of N fixing the map from X is surjective, hence invertible.

## The filtration for graded modules

Suppose B is a finite graded S-module with B/JB in C and
Tor₁ˢ(A,B)=0. We first explain the filtration comparison, which
also applies to ungraded B. Put S_{≥j}=⊕_{a≥j}S_a. The bimodule S_j
viewed on the right via A satisfies

    Tor₁ˢ(S_j,B)=Tor₁ᴬ(S_j,B/JB)=0.

Indeed take an S-projective resolution of B and reduce by J. Exactness
through the first positive degree is sufficient for computing the
first Tor group, and the reduced terms are projective over A.
The second equality holds since S_j splits off S as a right A-module.
Tensoring the filtration sequences with B gives injections
S_{≥j}⊗_S B→B and isomorphisms

    S_{≥j}B/S_{≥j+1}B ≅ S_j⊗_A (B/JB).                        (3)

Together these identify the associated graded S-module with F(B/JB),
by multiplication.

For graded B let d be its least nonzero degree. The submodule B_d
over A is a summand of B/JB. Multiplication F(B_d)→B, using the
appropriate degree shift, is injective. Indeed on the filtration (3)
it induces the split inclusion from that summand. The cokernel again
satisfies the two conditions on B by reduction and the Tor sequence,
since B_d→B/JB is injective. Iterating gives the asserted filtration
by induced objects.

If construction (1) terminates then M satisfies these hypotheses.
The condition on the reduction is built in, and multiplication
J⊗_S M→M is injective since in each positive degree it is λ_{D_j}.
Indeed computing that degree of the balanced tensor product only
uses lower grades of M. This proves the Tor condition.

## Sufficiency

Dimension shifting gives Torⁿᴬ(S,C)=0 for all n>0, hence
Extⁿ_S(FC₀,Y)=Extⁿ_A(C₀,UY) for C₀ in C. Thus W=(FC)^⊥₁ is
coresolving and L={}^⊥₁ W is resolving with FC contained in L.
Whenever the construction terminates, X→N is a special W-preenvelope
by the preceding filtration argument. All simple S-modules are
inflated from A. The
[special horseshoe](2026-12-26-110518-simple-approximations-and-deleting-core-simples.md)
therefore gives special preenvelopes on all finite modules from
condition 1, using Ext²_S(L,W)=0. The pushout from a projective
presentation gives special precovers. This proves all equivalences
and the pointwise assertion. Moreover every member of L is a
summand of an object filtered by FC, since the preenvelope cokernels
and the S-projectives have this property.

## Ungraded lifts and the exact group

The class defined by the two displayed conditions on L in the theorem
is closed under extensions and summands by the Tor sequence and contains
FC. Thus every B in L satisfies them and reduction on L is exact.

Conversely suppose an ungraded B satisfies the conditions. The
filtration (3) gives a polynomial family of S-modules B(t) with
B(1)=B and B(0)=F(B/JB). To see this split the filtration as vector
spaces and index the resulting summands by j. For s in S_a multiply
the block of its action from index j to index l by t^{l−j−a}.
Only nonnegative exponents occur on nonzero blocks. For t invertible
this is the twist by the grading automorphism s↦t^{−a}s followed by
conjugation by t^j on the jth summand. The formulas define the family
also at t=0 by multiplication of blocks.

Choose a finite test W₀ in W with L={}^⊥₁ W₀, for example the sum
of the kernels of special precovers of the simples, by the simple
test cited above. Since B(0) lies in L, Ext¹_S(B(t),W₀) vanishes
on a nonempty open set of parameters. Concretely the degree-zero
and degree-one coboundary maps computing Ext by the ordinary bar
resolution have polynomial entries. The sum of their ranks is
bounded by the dimension of the middle cochain group and reaches
that value at zero, proving the open condition.

Over an infinite field choose a nonzero scalar in this open set.
Then B(t) belongs to L, and twisting back shows B belongs to L since
the grading automorphisms preserve W. Over a finite field take such
a scalar in a finite extension K. The same test after scalar extension
shows that B(t), restricted from S_K to S, belongs to L. Indeed
coinduction of W₀ to S_K is isomorphic to K⊗ₖW₀ by finite field
duality, and the Ext adjunction applies by freeness. For any Y in W
the K-linear twist Y(t) of K⊗ₖY by that same grading automorphism
still restricts to a member of W since it is unchanged over A.
Thus every S_K-extension of B(t) by Y(t) splits over S and hence
over S_K by separability. For instance one can average the splitting
with the separability idempotent of K/k. Untwisting and faithful
scalar extension give Ext¹_S(B,Y)=0. This proves the asserted equality
of classes over every field.

Finally, for Y in W the dimension of Hom_S(B(t),Y) agrees at 0
and 1. Indeed Ext¹ vanishes at both points so the two polynomial
coboundary maps just used each have generic rank at both points.
The [perfect Hom pairing](2026-10-21-005957-perfect-hom-pairing-and-exact-ranks.md)
gives [B]=[F(B/JB)] in K₀(L). This proves the exact group identity,
and equality of discrepancies follows by the exact rank theorem
since J is nilpotent.

## Canonical implications

The criterion allows more than one positive layer and explicitly
retains all their products in (1). It gives a necessary and sufficient
test for the prescribed restriction class, not an assertion that a
general graded scalar extension admits a compatible complete pair.
