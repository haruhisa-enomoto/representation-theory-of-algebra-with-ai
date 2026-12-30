# The first maps missed by the heart are the first negative cohomology at infinity

Date: 2026-12-16T16:03:02+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Let L be a smooth connective dg algebra over a field, locally finite
in cohomology, with finite-dimensional split basic H⁰L=A. Use left
modules and cochains. Suppose f on D_fd(L) is a fully faithful matrix
substitution on unshifted vertex sums, t-exact, with strictly positive
multiplicity matrix. Use closed vertex idempotents in a dg model.
Write F for its action on finite A-modules, extended by the same
formula to all modules. It suffices that each power's
underlying right module contain every vertex projective in its sum.
The example of interest is the [five-level construction](2026-12-12-gorenstein-symmetry-simplified-proof.md)
before or after adding the [tensor letters](2026-12-16-104618-a-tensor-algebra-for-a-fully-faithful-functor-and-the-conormal-of-a-flag.md).

Set

    𝓥 = colim (D_fd(L), f),          𝓗 = colim (A-mod, F).

The colimit 𝓥 has a bounded t-structure with heart 𝓗. Use the
enhanced functor

    real : Dᵇ(𝓗) → 𝓥

induced by restriction L→A at every stage. Indeed bounded complexes,
quasi-isomorphisms and the finite diagrams for roofs and equality of
roofs in the heart all occur at finite stages. Thus Dᵇ(𝓗) is the
corresponding filtered colimit using the exact functor F. One can
also take the colimit of the dg quotients of bounded complexes by
acyclic complexes. The ordinary triangulated description suffices
for the calculations on maps.

Write M_m for the matrix bimodule of the m-th iterate. It is a finite
sum of vertex projectives on the right. Set

    L_m = End_{right L}(M_m),      L₀=L,       B = colim_m L_m,

where maps apply the substitution to entries. Equivalently add the
next tensor factor on the right of M_m. All endomorphisms are derived
and the colimit is homotopy coherent. For strict matrices these are
ordinary endomorphism dg algebras and a filtered colimit. The same
argument applies if M₁ is only equivalent on the right to the
prescribed sum, as for the tensor letters. Use a cofibrant bimodule
to form the tensor powers and tensor the endomorphisms with its
identity. All M_m are then cofibrant on the right. The indicated
sums in the derived category give exactly the same statements on
cohomology and the Morita equivalences below.
For L replaced by the tensor
algebra T, this B is the [derived algebra of infinite predecessors](2026-12-16-131837-restoring-invertibility-and-an-exact-calabi-yau-algebra-of-the-orbits.md#1-localizing-by-all-the-kernels).
In general H⁰B is the [ordinary predecessor ring](2026-12-16-130847-infinite-predecessors-a-simple-ring-and-the-von-neumann-continuous-factor.md),
the union in the colimit sense of End_{right A}(F^m A). The negative
groups of B have a quite different interpretation.

**Theorem.** The functor real is an equivalence if and only if B
has no negative cohomology. More precisely, if h≥1 is the least
integer with H^{−h}B≠0, then

    Ext^r_𝓗(X,Y) → Hom_𝓥(X,Y[r])                                    (1)

is an isomorphism for all heart objects through r=h, and injective
but not always surjective for r=h+1. This prescription for the
first failure is finite. It uses just the maps on the spaces

    Z_r=Hom_L(A,DA[r])              (r≥2),

where D is duality over k. Only finitely many of these are nonzero.
At the first failure we identify the kernel of the test on each
space of maps with the **image** of (1).

## 1. Passing to projective sources and injective targets

Call an element of Z_r a test value. Given z∈Z_r form the linear
operators

    z ↦ b f(z) a,            a:A→F A,       b:F DA→DA,                 (2)

with the shift of b understood. Take bases of the two ordinary Hom
spaces. Starting with Z_r, replace a space by the sum of its images
under (2) and repeat. It is a descending chain. Call the stationary
space Z_r^∞. It is reached in at most dim Z_r steps. At step m
the space is precisely the span of

    b f^m(z) a,           a:A→F^m A,       b:F^m DA→DA.               (3)

To see equality, choose epimorphisms from finite free modules onto
F^m A and monomorphisms of F^m DA into finite sums of DA. Apply F,
then lift arbitrary maps from A and extend arbitrary maps to DA.
This expresses the next step by the preceding one and (2). The
same argument allows any finite projective and any finite injective
in the initial pair of arguments.

Here is the individual test on q:X→Y[r]. Represent everything at
one finite stage. For some m≥0 require

    b f^m(q) a = 0       for every a:A→F^m X and b:F^m Y→DA.           (4)

This persists at every later stage by the lifting argument. Every
Yoneda class for r>0 passes the test: it is killed on pulling back
along some epimorphism in 𝓗, and the epimorphism occurs at a finite
stage. Conversely suppose (1) is onto in positive degrees below r.
Then (4) implies q is Yoneda. Indeed at that stage take a surjection
P→F^m X from a sum of A and an injection F^m Y→I into a sum of DA.
On P the map comes from a degree r−1 map to I/F^m Y by the triangle
of the injection. This map is Yoneda by hypothesis. Thus the pullback
of q is Yoneda and can be killed by a further epimorphism. Factoring
q by the boundary for the composite epimorphism and using the same
lower-degree hypothesis shows that q itself is Yoneda.

Under this lower-degree hypothesis the comparison (1) in degree r
is also injective. Degree one is automatic. Inductively write a
Yoneda class as the boundary of a degree r−1 class on the kernel of
an epimorphism P′→X. If it goes to zero, the latter class lifts in
𝓥 to one on P′. Lift that one to Yoneda by surjectivity and use
injectivity in degree r−1 on the kernel. This proves injectivity.

All q pass (4) if Z_r^∞ vanishes: first precompose and postcompose
by a projective cover and an injective embedding at the original
stage, then use (3) and lift and extend at stage m. Conversely if
each element of Z_r passes (4), take the maximum of the required
indices for a basis and use (3). Consequently the first possible
failure of (1) is exactly the first r with Z_r^∞≠0. This argument
does not require a dg presentation if a realization functor and
the exact stages are already given. One must distinguish the
stationary **image** in (3) from the quotient by all individual
elements satisfying (4).

## 2. What the test computes

Put A_m=H⁰L_m and E=H⁰B. Consider the reduced diagonals

    Δ_m=A_m ⊗ᴸ_{L_m} A_m,          Δ=E ⊗ᴸ_B E.

The latter is the filtered colimit of the former on complexes over
k, by the two-sided bar construction. The Hom-tensor pairing gives

    D H^{−r}Δ_m = Hom_{L_m}(A_m,D A_m[r]).

From m to 0 the dual map is restriction along L→L_m, precomposition
with A→A_m and postcomposition with its dual. This follows directly
by applying the bar map on both outer factors and every inner one.
Its image is exactly the space in (3), as we now check.

Write C=F^m A as a right A-module, Q=Hom_{right A}(C,A). The
Morita equivalence from L to L_m given by M_m identifies the
ordinary equivalence on hearts with C⊗_A−. Thus the regular A_m
on the left corresponds to the projective Q, and its k-dual to
the injective D C. Indeed A_m=C⊗_A Q and its dual is C⊗_A D C.
Restriction back to L after the Morita functor is f^m. This gives
one inclusion in (3). For the other, any a in (3) is specified by
an element c∈C. It factors as A→A_m followed by F^m of evaluation
at c on Q. Likewise any b is D of A→A_m after F^m of a map
DA→D C, by the dual formula: maps F^m DA→DA are linear functionals
on C⊗_A DA and these are precisely Q. Inserting the two maps on
either side of z proves the reverse inclusion.

By finite-dimensional duality, H^{−r}Δ₀ maps to zero in H^{−r}Δ
exactly when Z_r^∞=0. This detects the entire colimit. Indeed
starting at any m the same computation takes the projective and
injective generators Q,D C in place of A,DA. More explicitly,
the Morita equivalences at stages m and m+l carry restriction from
m+l to m to f^l, since M_{m+l}=M_m⊗_L M_l. Thus the comparison
of a later generator pair to Q,D C uses l-fold substitutions with
arbitrary maps from a projective and to an injective. If the spaces
in (3) vanish at l, all these comparisons are zero as well, by
finite direct sums and summands. We obtain

    Z_r^∞≠0   ⇔   H^{−r}(E⊗ᴸ_B E)≠0.                                 (5)

All terms needed in §1 are finite. Smoothness makes finite-total
modules perfect, so the total space of maps between any two of them
is finite. The same holds after passage to 𝓥 by full faithfulness.

## 3. The shift by one

For a connective B with first negative group in degree −h, the
fibre J of B→E has top cohomology H^{−h}B. Apply −⊗ᴸ_B E to
J→B→E. The first term still has this top group, since tensor with
the degree-zero quotient preserves the top possible cohomology of
a bounded-above object. For example use the truncation triangle and
the right t-exactness of tensor with E. Thus the first negative
group of Δ is

    H^{−h−1}Δ ≃ H^{−h}B.

If J=0 then Δ=E. This proves the claimed first degree by (5).
Finally (1) being an isomorphism in all degrees suffices for real
to be an equivalence, by bounded truncations on both sides.

## 4. A finite factorization interpretation

In the finite triangular models of the five-level example, vanishing
of the negative cohomology of B has another equivalent meaning. Some
iterate of the action factors in the enhanced sense as

    D_fd(L) → Dᵇ(A-mod) → D_fd(L),                                  (6)

with last arrow restriction. The first arrow acts on the heart by
F^m for this iterate.

Indeed if B is concentrated in degree zero up to quasi-isomorphism,
the dg map L→B factors up to homotopy through A in the category of
dg algebras. Here is a finite-stage argument. Use a finite triangular
semi-free resolution P of A over the vertex fields. One is the
reduced bar-cobar resolution, since the radical paths in the bar
inputs are directed and have bounded length. Its generators are
nonempty tensors of composable radical entries in degree 1 minus
their length, with differential merging adjacent entries and splitting
the tensor. The standard resolution can also be checked by filtering
by total tensor length. On the associated graded only splitting
survives, giving the contractible complex of cuts of each word of
length ≥2 and leaving the radical and the vertices. Lift L→A
to P on successive generators by acyclicity of the kernel of P→A.
Use the images of the original vertex idempotents for the vertex
ring at every later stage.

Construct P→B by lifting the prescribed H⁰ map. For degree −1
generators the required boundaries vanish in H⁰ and thereafter
the obstructions are in negative cohomology. The composite from L
is homotopic to the original map: use a degree −1 derivation between
the two maps whose differential is their difference. Construct
it on successive generators. The required cycle is a boundary by
agreement on H⁰ in degree zero, then by the negative vanishings.
This is the usual triangular homotopy, or equivalently a map into
the triangular path object with two diagonal entries and a homotopy
in the off-diagonal entry. Only finitely many elements and equations
were used, so the map and the homotopy occur at a common finite stage
L_m. Restriction along them and Morita equivalence give (6).
Conversely (6) makes all positive-degree maps Yoneda at a later
stage, so §1 applies. Thus no unspecified infinite family of
comparisons is required.

## 5. A visible degree-two obstruction in the original construction

Take the original transfer with the positive and negative parts of
the initial directed Euler matrix for W₀,H₀. Use B₀ for the number
of auxiliary copies, to distinguish it from the algebra B here.
Let t be the sink and p the source. For **every** vertex v≠p

    Ext²_𝓗(S_v,S_p)=0,          Hom_𝓥(S_v,S_p[2]) ≃ k^{B₀}.            (7)

This holds for the original L, and for T at sufficiently large
shift d. In particular the first negative group H^{−1}B is nonzero
in each case. The size on the right of (7) can be made arbitrarily
large with the same abelian heart, twist on the heart and ordered
dimension group.

To verify (7) use [Part 3](2026-12-12-gorenstein-symmetry-simplified-proof.md#part-3-removing-the-discrepancy-by-two-extra-degrees).
There are no ordinary backward relators or W₀,H₀ symbols from v to
p by directedness. For this corner the only degree −1 symbols are
the B₀ new cycles h_{v,l} of H₊. Their differentials are zero, and
no degree −2 differential has a scalar linear entry there: W₊ has
the opposite endpoints. The simple-pair reduced diagonal therefore
gives the displayed Hom space with the dual coordinate basis.
For T take d large enough that the tensor letters do not enter these
degrees, or use the [zero-action formula](2026-12-16-104618-a-tensor-algebra-for-a-fully-faithful-functor-and-the-conormal-of-a-flag.md).

Now follow h_{v,l} through the substitution. Use the **extra** input
at v with old label v, and the output at p with old label p. This
is precisely a surviving H₊ column in the elimination of Part 3.
The projection fixes that column, both in the common-block
elimination and when the complements are cancelled. Thus the chosen
entry of the substituted cycle represents h_{v,l} itself in H^{−1}L.
This uses the actual map on cycles specifying the substitution, so
it remains true for arbitrary representative choices. Iterating
these two positions gives the identical entry on cohomology at
every iterate.

For clarity, a nonzero linear combination q of the dual coordinates
pairs nontrivially with one such h. At stage m pull f^m q back along
Ae_v→F^m S_v given by the repeated extra vector. Push to S_p along
F^m S_p→S_p given by the repeated p output. The result is nonzero:
on the cycle h the map of the reduced diagonal is the derivative
of its substituted expression, which after reducing both sides
represents precisely the entry just calculated. Equivalently use
the natural identification H^{−2}(A⊗ᴸ_L A)=H^{−1}L and evaluate at
that input and output. For this evaluation one can first take the
class h⊗e_v in the reduced diagonal tensored with Ae_v. Its image
under q is the chosen coefficient. Changes by boundaries pair to
zero. The same calculation over T uses the zero-action inclusion
on maps, since v acting on zero actions restricts to f. These are
projective-to-injective tests, so no nonzero q passes (4). The map
(1) is injective for r=2. This proves (7), including the case v=t
where the original input S_t is already projective.

In particular passing to the ordinary bounded derived category
of the coherent heart necessarily omits part of the self-embedding
construction. This does not decide whether that ordinary derived
category is itself Hom-finite in all degrees.
