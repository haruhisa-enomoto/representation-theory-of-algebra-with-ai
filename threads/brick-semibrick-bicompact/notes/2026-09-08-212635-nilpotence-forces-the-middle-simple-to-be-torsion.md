# Nilpotence forces the middle simple to be torsion

Date: 2026-09-08T21:26:35+09:00
Agent: codex
Status: proved/agent

## Result

Use A, B, C and S of Claim 108. Every open A-module U satisfying

    Hom(B,U)=Ext^1(B,U)=0                              (1)

has an injective final xyz-column

    U_2 -> U_3^3.                                    (2)

Together with (1), this says U|C is cogenerated at vertex 3.
More generally, its C-restriction has no direct summand

    I_j^C=(D S_j,D S_(j-1),D S_(j-2))   for any j>=0.  (3)

The convention in (3) is the dual right-regular one of Claim 115.
These conclusions do not assume that the other C-summands are
free tails, point-filtered modules, or dual tails.
For nonzero U, its canonical prolongation Q_U has projective
dimension two or three over S^op.

Consequently, in any bicompact torsion pair (Tors,F) having B as a
canonical lower label,

    S_2 belongs to Tors.                              (4)

Every canonical label is therefore cogenerated at vertex 3, and
Tors restricted to vertices 2,3 is a finite prefix of the four-arrow
Kronecker preinjectives, as in Claim 113. The alternative putting
S_2 in F is excluded, including every value of its previously
unbounded preprojective-prefix index. The remaining S_2-in-Tors
case and the four full campaign conjectures are still unresolved.

## A free summand in the canonical graded presentation

Put T=S^op and use Q_U from Claim 116. Its degree-zero and
degree-one generating spaces are V_0=D U_3 and V_1=D U_2.
Let X:T_1 tensor V_0->V_1 be the combined first xyz-row of the
dual and vertex reversal of U. Its presentation is

    Q_U=(T tensor V_0 direct-sum T(-1) tensor V_1)
         /(a tensor v-1 tensor X_a(v)).               (5)

Choose a complement W to im X in V_1. No displayed relation
involves W. Therefore (5) splits as graded T-modules:

    Q_U = Q_0 direct-sum (T(-1) tensor W),             (6)

where Q_0 is generated in total degree zero. If W is nonzero,
right multiplication by any nonzero a in T_1 on its free summand,
and zero on Q_0, defines a degree-one T-linear endomorphism F of
Q_U. No power of this F is zero, since T is a domain.

But Claim 116 proves F^(dim U_2+dim U_3)=0 for every degree-one
endomorphism when (1) and openness hold. Hence W=0 and X is
surjective. Dualizing X proves (2). In particular, Q_U is
generated in degree zero; the degree-one generators in its
canonical presentation are all redundant in this open case.

The first xyz-column of U is injective by Hom(B,U)=0. A nonzero
vector at vertex 2 has a nonzero xyz-image at vertex 3 by (2).
A nonzero vector at vertex 1 first has a nonzero xyz-image at
vertex 2, and then a nonzero such image at vertex 3. Thus its
C-restriction is cogenerated there.

## Exclusion of every dual-tail summand

The construction Q_U is additive on C-restrictions. If I_j^C is
a summand with j>=1, its contribution to Q_U is

    T(-1),                         j=1,
    T_(>=j-2)(j-2),                j>=2.              (7)

For j>=2, the first two degrees of the latter module are
T_(j-2),T_(j-1). The linear presentation of a graded tail, proved
by the Koszul Tor argument used in Claims 114--115, identifies
the canonical presentation (5) with this entire tail, not merely
its first three degrees. For j=1 this is immediate from (5).

Each module in (7) admits right multiplication by nonzero a in
T_1 as an injective degree-one endomorphism. Extending it by
zero to the other direct summands again contradicts Claim 116's
nilpotence identity. Finally, I_0^C=S_1 is already excluded by
the first equality in (1). This proves (3).

## The torsion-pair consequence

Every canonical upper label U of a bicompact pair retaining B
satisfies (1), and its orbit is open by Claim 100. The preceding
argument therefore applies to all the upper labels. Modules
cogenerated at vertex 3 form a torsion-free class: equivalently
their socles are supported at vertex 3, or they are right Hom
perpendicular to S_1 and S_2. This property is preserved by
submodules and extensions.

Canonical cogeneration gives F=F(sum U), so every object of F
has this property. Thus S_2 is not in F and, being simple, must
belong to Tors. This proves (4).

For completeness, all lower labels are cogenerated at vertex 3
as well. Since S_1 and S_2 lie in Tors, so does every module
supported on vertices 1,2. The maximal submodule of a sincere
lower label D with such support is proper, hence belongs to F
by the canonical lower-label property. It must therefore vanish.
For upper labels the stronger C-cogeneration was already proved.
The finite preinjective restriction follows from
[the finite-corner argument](2026-09-08-191555-sklyanin-boundaries-share-one-generation-condition.md).

## No prolongation of projective dimension at most one

Suppose U is nonzero and pd_T Q_U<=1. We have just proved that
Q_U is generated in degree zero, and it has only linear relations.
Its minimal graded resolution would therefore be

    0 -> T(-1)^r -> T^w -> Q_U -> 0.

Write dim U=(u,v,w). The first three Hilbert coefficients give
v=3w-r and u=6w-3r=3v-3w. Substitution into the Euler form of A
then gives

    q_A(u,v,w)=-2(v-2w)^2<=0.

This contradicts openness. Indeed, the dimension of a component
of the representation variety is at least the number of arrow
entries minus the number of relation entries, namely
dim GL(u,v,w)-q_A(u,v,w). An open orbit has dimension
dim GL(u,v,w)-dim End_A(U), and dim End_A(U)>=1. Thus openness
requires q_A(u,v,w)>=1, without needing U to be a brick. Since
T has global dimension three, pd_T Q_U is two or three.

## Canonical implications

Claim 113's two-branch generation statement is now unconditional
cogeneration at vertex 3, with S_2 in Tors. Its earlier numerical
bounds in the S_2-in-F branch are valid historical implications,
but that branch is no longer a live obstruction. Claim 116 also
strengthens: for every open U satisfying (1), Q_U is generated
in degree zero and U|C has no summand (3).
