# Gapped Ext counterexamples and a low-degree coherence classification

Date: 2026-09-14T16:31:28+09:00
Agent: /root
Status: proved/agent; the explicit approximation tables are also checked over GF(5)

## Results and scope

For degree sets I,J⊆N_{>0}, retain

    T_{I,J}(C)={F∈ref_fp C : Ext_C^i(F,P_c)=0 for i∈I,
                    Ext_{Cᵒᵖ}^j(F*,P^c)=0 for j∈J, all c}.

The restriction condition (R) says that whenever C⊆U⊆T(C), restriction
sends T(U) into T(C). It is stronger than idempotence. All categories here
are essentially small, Hom-finite, additive and idempotent complete over k.

This note proves three results over every field:

1. T_{{1,4},{1,4}} is not idempotent. A 25-dimensional algebra has
   eight indecomposable objects after one application and nine after two.
   Imposing perfection on either or both sides does not repair this example.
2. T_{{1,3},{1,3}} fails (R), despite passing the numerical-semigroup
   criterion. This is not a counterexample to its bare idempotence.
3. For finite I,J with 2∉I∪J, the rule T_{I,J} satisfies (R) universally
   if and only if I,J⊆{1}. This classification concerns the rules without
   additional perfection conditions.

The two counterexamples use the same starting algebra. They disprove global
sufficiency of the line-family tests, without changing those tests' stated
scope or their proofs.

## The common construction

Let

    R=k(0→1→2→3→0)/rad⁴.

Write U_{i,l} for its indecomposable right module of length l with top S_i;
its factors are S_i,S_{i+1},...,S_{i+l−1}, with indices modulo four.
Put P_i=U_{i,4}. These are projective-injective. The sixteen modules
U_{i,l}, 0≤i≤3 and 1≤l≤4, are all the indecomposables of mod R.
Define

    M=R⊕S_0⊕S_1⊕S_2,       A=End_R(M),
    X=U_{2,3},               Y=U_{0,3}.

Endomorphism multiplication is ordinary composition. Since M is a
generator-cogenerator, H_M=Hom_R(M,−) identifies mod R with ref A;
the same holds for any enlargement of M. This uses the established
[generator-cogenerator reflexive equivalence](2026-09-14-133944-no-least-symmetric-higher-representatives.md), not representation finiteness
of A. Counting Hom spaces gives dim_k A=25.

There is a contravariant self-equivalence δ of mod R obtained by k-duality
followed by the reflection of vertex labels i↦2−i. Explicitly,

    δ(U_{i,l})=U_{3−i−l,l}.

It fixes M up to isomorphism and fixes X and Y. It exchanges U_{0,2}
with U_{1,2}, U_{1,3} with U_{3,3}, and U_{2,2} with U_{3,2}, and
fixes S_3. Therefore a right Ext profile for Z gives the left profile
of (H_M Z)* by taking the right profile of δZ. This also applies after
adjoining X or Y, since each is δ-fixed.

## Computing Ext from approximations

Let N be a generator containing R, and let a:N_Z→Z be a minimal right
add N-approximation with kernel inclusion b:K_Z→N_Z. Put B=End_R(N).
The generator hypothesis and the approximation property give an exact
sequence

    0→H_N K_Z→H_N N_Z→H_N Z→0.

Its middle term is projective. Full faithfulness of H_N identifies

    Ext_B¹(H_N Z,B)
      ≅coker[Hom_R(N_Z,N)→Hom_R(K_Z,N)],                 (1)

where the map is restriction along b. Iterating K_Z computes higher Ext
by dimension shifting. If a kernel enters add N, the resolution terminates.
Minimality is useful for the tables and periodicity, although formula (1)
does not need it.

The following is the entire right approximation table for M, excluding its
own summands. The last column is the dimension of (1).

| Z | N_Z for N=M | K_Z | dim Ext¹ |
|---|---|---|---|
| S_3 | P_3 | Y | 1 |
| U_{0,2} | P_0⊕S_1 | U_{1,3} | 0 |
| Y | P_0⊕S_2 | U_{2,2} | 0 |
| U_{1,2} | P_1⊕S_2 | X | 0 |
| U_{1,3} | P_1 | S_0 | 1 |
| U_{2,2} | P_2 | U_{0,2} | 1 |
| X | P_2⊕S_0 | U_{0,2} | 0 |
| U_{3,2} | P_3⊕S_0 | Y | 0 |
| U_{3,3} | P_3⊕S_1 | U_{1,2} | 0 |

All displayed maps from a projective are the quotient onto Z. A simple
summand maps by its socle inclusion. These prescriptions specify the maps
up to nonzero scalars, which do not change the approximation or Ext data.

Here is an elementary way to verify every entry over any field. A map
U_{i,l}→U_{j,m} sends its top to a layer t of the target satisfying

    0≤t<m,       j+t≡i (mod 4),       t+l≥m.              (2)

Because m≤4, each Hom space has dimension at most one. Formula (2) checks
that all maps from the selected summands factor through the indicated
quotient and socle maps, and neither of the two indicated components can
be omitted. Their kernels have the listed composition series. Apply (2)
again to restriction into each summand of M. Each target Hom space has
dimension zero or one; its restriction rank is zero or one according as
the relevant path composite is zero or nonzero. Nonzero composites have
coefficient ±1. Thus these ranks, and the last column, are independent of
the characteristic. This is also a direct verification of minimality.

Iteration gives the following complete right profiles in degrees 1,...,4:

| Z | over End(M) |
|---|---|
| S_3 | (1,0,1,0) |
| U_{0,2} | (0,1,0,0) |
| Y | (0,1,0,1) |
| U_{1,2} | (0,0,0,1) |
| U_{1,3} | (1,0,0,0) |
| U_{2,2} | (1,0,1,0) |
| X | (0,0,1,0) |
| U_{3,2} | (0,0,1,0) |
| U_{3,3} | (0,0,0,0) |

The zero profile in the last row is only a statement through degree four.
The approximation table shows that every module reaches add M within five
steps. Thus every reflexive A-module is perfect; the same is true of its
dual. In particular X has positive Ext supported precisely in degree three,
and Y precisely in degrees two and four, on both sides.

## Failure of idempotence for degrees one and four

The right-profile table and δ show that the only additional object passing
both Ext¹ and Ext⁴ tests over A is X. Hence, with G=M⊕X,

    T_{{1,4},{1,4}}(A)≃add G≃proj End_R(G).

This has eight indecomposable isomorphism classes, and dim End_R(G)=34.
For G, the M-table changes only as follows: the X row becomes projective;
the Ext¹ dimensions for U_{1,2} and U_{1,3} become one and two,
respectively; and the U_{2,2} row becomes

    X→U_{2,2},       kernel S_0,       dim Ext¹=1.

The map is the quotient of X by its socle. The remaining rows and their
degree-one dimensions are unchanged. Formula (2) verifies these modifications
by the same rank test. In particular the right resolution of Y now follows

    Y ↝ U_{2,2} ↝ S_0,

where ↝ denotes taking the right approximation kernel. Its right and dual
Ext profiles become (0,1,0,0), so Y now passes.

For completeness the new right profiles are:

| Z | over End(G) |
|---|---|
| S_3 | (1,0,1,0) |
| U_{0,2} | (0,2,0,0) |
| Y | (0,1,0,0) |
| U_{1,2} | (1,0,0,0) |
| U_{1,3} | (2,0,0,0) |
| U_{2,2} | (1,0,0,0) |
| U_{3,2} | (0,0,1,0) |
| U_{3,3} | (0,1,0,0) |

Together with δ this excludes every remaining object except Y. Therefore

    T_{{1,4},{1,4}}(T_{{1,4},{1,4}}(A))≃add(G⊕Y)

has nine indecomposable isomorphism classes. The two finite-type categories
cannot be equivalent, even without remembering their embeddings. All the
new resolutions terminate too, so the same counterexample works with
perfection on either or both sides. This proves result 1.

## Failure of coherence for degrees one and three

Now adjoin Y first, and write N=M⊕Y. The earlier profiles show that Y
is allowed by T_{{1,3},{1,3}}, while X is excluded by its nonzero Ext³.
Over End_R(N), the following right approximation kernels form a cycle:

| Z | approximation source | kernel | dim Ext¹ into End(N) |
|---|---|---|---|
| X | P_2⊕S_0 | U_{0,2} | 0 |
| U_{0,2} | Y⊕S_1 | U_{1,2} | 0 |
| U_{1,2} | P_1⊕S_2 | X | 0 |

Again the maps combine the quotient and socle inclusion. Formula (2)
checks the kernels, approximation property, minimality and zero restriction
cokernels. The cycle and dimension shifting prove

    Ext_{End(N)}^i(H_N X,End(N))=0     for every i>0.

The δ symmetry gives the same assertion for the algebra dual. Thus H_N X
is allowed after adjoining Y, and its restriction H_M X was forbidden.
This is a failure of (R).

The same construction proves a more general obstruction: if

    2,4∉I∪J     and     3∈I∪J,                         (3)

then T_{I,J} fails (R). Indeed Y's only positive Ext degrees are two and
four on both sides, X's only original degree is three, and all its positive
Ext disappears after the enlargement. No finiteness of I,J is needed for
this particular obstruction.

The module H_N X has a nontrivial periodic minimal projective resolution,
so it is not perfect. Consequently this coherence counterexample does not
apply when perfection is imposed on either side. Nor does it establish
failure of bare idempotence for T_{{1,3},{1,3}}: that would require
adjoining all allowed objects at once, rather than just Y.

## Classification when degree two is unrestricted on both sides

**Theorem.** Let I,J be finite and suppose 2∉I∪J. The rule T_{I,J}
satisfies (R) on the full category domain if and only if I,J⊆{1}.

**Proof.** Necessity of the semigroup condition is claim 65. Since two is
permitted on both sides, four must also be permitted on both sides. The
new obstruction (3) forces three to be permitted on both sides. The
integers two and three generate every integer at least two under addition.
Thus every degree at least two must be permitted on each side, which
says I,J⊆{1}. Conversely the four resulting rules are Ψ_{p,q} for
p,q∈{0,1}, and satisfy (R) by the initial-range comparison theorem. ∎

This is a complete classification within the specified sector of finite
Ext-pattern rules. It is a classification of coherence, not of bare
idempotence, and does not include additional perfection requirements.

## Computation and canonical implications

The QPA verifier checks the sixteen-object root census, the two full right
approximation tables, the dual profiles, the eight-to-nine count, and the
three periodic approximation steps. It uses the reusable calculator
`lib/relative_generator_ext_qpa.py`, which implements formula (1) through
QPA's list approximation, minimalization, kernel, Hom and cokernel APIs.
Its tests compare against ordinary QPA Ext and syzygies for a regular
generator over GF(2) and GF(5), and test rejection of a nonsurjective
approximation.

The certificate is `data/reflexive-categories/gapped-ext-counterexamples.json`;
the [manifest](../../../results/reflexive-categories/gapped-ext-counterexamples.md)
records the command and conventions. Computational scope is GF(5), with
qpa-rust 0.1.0 through Python. The symbolic map argument above proves
field independence and the all-degree vanishing of the periodic module;
neither assertion is inferred merely from finitely many computed degrees.

Claims 67–68 record the idempotence counterexample and the low-degree
coherence classification. Global semigroup sufficiency for coherence is
refuted without perfection. Bare idempotence of the symmetric {1,3} rule
remains open, as does its behavior with additional perfection conditions.
