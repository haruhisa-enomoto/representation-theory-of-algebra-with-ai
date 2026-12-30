# A boundary formula for the difference of the two traces

Date: 2026-12-27T13:49:48+09:00
Agent: Codex /root/hom
Status: proved/agent. No independent audit or owner check.

Let E be a dualizing exact category over a commutative Artin ring
with a finite projective generator P and injective cogenerator T.
Take one representative P_i,T_j of each type and let d_i,δ_j be
the lengths of their residual division rings. Put A=mod(add P),
with J:E→A the projective evaluation. All lengths use the Artin base.
Take the matrices Z,G from the [integer
presentations](2026-12-27-130400-integer-matrices-from-presentations-without-functorial-lifts.md),
using minimal presentations for the simples S_i of A. Take minimal
right and left almost-split maps

    b_i:B_i→P_i,              a_j:T_j→U_j

and put

    L_i=ker(J b_i),           N_j=coker(J a_j).

**Formula.** One has

    (|P|−|T|)/2 = tr G − tr Z
                = Σ_i length A(JP_i,L_i)/d_i
                  − Σ_j length A(N_j,JT_j)/δ_j.                (1)

The two sums are the lengths of the relations in the incoming and
outgoing almost-split maps at their respective boundary vertices,
normalized by their residual division lengths.

## Two kernels over a simple

Write h_X=E(−,X). For a simple S_i of A take the minimal presentation

    0→K_i→h_{C_i}→A(J−,S_i)→0

with K_i exact, and let V_i=K_i(P) be the corresponding kernel
in A. In the exact category of exact contravariant functors choose
a minimal deflation

    h_{D_i}→K_i

with D_i in add T. This exists by the
[Artin presentation theorem](2026-12-27-115849-artin-presentations-and-the-evaluation-pairing.md).
Its kernel is again exact.

**First assertion.** Evaluating this last deflation at P gives

    0→L_i→JD_i→V_i→0.                                         (2)

Indeed let q:JP_i→S_i be the cover and f:P_i→C_i any lift.
Let u:D_i→C_i be the map induced by the deflation. The morphism
(f,u):P_i⊕D_i→C_i is a deflation. Projective evaluation makes
it epic, which implies the assertion by factoring a projective
deflation through it and using the obscure axiom. Let B be its
kernel. The projection b:B→P_i is right almost split: for any
nonretraction x:X→P_i the composite q Jx is zero, since otherwise
Jx would be epic and therefore split. Hence f x belongs
to K_i(X) and lifts through u. Conversely a retraction could not
have this property.

For minimality, a summand X of B killed by b would give an inflation
(0,w):X→P_i⊕D_i with u w=0.
The exact kernel of h_{D_i}→K_i allows w to extend, still killed by u,
along X→P_i⊕D_i to a map r:P_i⊕D_i→D_i. Its restriction to D_i
is a self-map v with u v=0 and v w=w. Minimality of the deflation
forces 1−v invertible, contradicting w≠0. Thus b is minimal, and
its projected kernel in A is the kernel of JD_i→V_i, proving (2).

## The tops measured by the source maps

Let m_{ji} be the multiplicity of T_j in D_i. Then

    length A(N_j,S_i) = δ_j m_{ji}.                           (3)

In fact A(N_j,J−) is exact on E by the
[redundancy formula](2026-12-27-130851-redundant-injectives-from-left-almost-split-maps.md).
Thus every map N_j→JX factors through a projective of A. No
composite N_j→JX→S_i can be nonzero. Otherwise some map to an
indecomposable projective with top S_i would be epic by Nakayama,
so N_j would have a projective summand. Such a summand would split
off JU_j with projection killing J a_j, contrary to minimality.

Apply the snake lemma to the presentation of S_i evaluated at U_j
and T_j and the maps induced by a_j. The map on the kernels
A(N_j,JC_i)→A(N_j,S_i) vanishes as just proved. The map

    K_i(T_j) → coker(E(U_j,C_i)→E(T_j,C_i))

also vanishes, since its image would detect a redundant T_j
summand in the minimal presentation. Therefore

    A(N_j,S_i) ≅ coker(K_i(U_j)→K_i(T_j)).

The right side is the top of K_i at T_j, since a_j is left almost
split. The minimal representable deflation h_{D_i}→K_i induces an
isomorphism on these tops, by minimality and the objectwise
surjectivity. This proves (3).

## The traces

Write E_j for the projective cover of N_j in A. Its JP_i
multiplicity is δ_j m_{ji}/d_i by (3). Consequently

    Σ_j length A(E_j,JT_j)/δ_j
        = Σ_i length A(JP_i,JD_i)/d_i
        = tr Z + Σ_i length A(JP_i,L_i)/d_i,

by (2). The redundancy formula says to subtract
Σ_j length A(N_j,JT_j)/δ_j on the left to get tr G. This proves
the second equality of (1). The first is the integer trace formula.

## Transposing the entire correction matrix

A superscript o denotes the corresponding constructions on the
opposite category. In particular K_j^o is the exact covariant
kernel of the minimal presentation of

    L_j^o(X)=A^o(J^o X,S_j^o),

where A^o is the module category on the exact projectives of
Eᵒᵖ and S_j^o is its simple at T_j. It is important that A^o
here uses the other boundary.

For every X in E one has

    δ_j b_j(JX) = length K_j^o(X).                            (4)

Consequently, writing Δ for the diagonal matrix of the δ_j,

    Δ G = (Z^o)ᵗ Δ,        tr G = tr Z^o.

To prove this, let D be Artin duality and put L_i=A(J−,S_i).
In mod E,

    length Ext¹(L_i,D L_j^o) = δ_j m_{ji} = d_i m^o_{ij}.     (5)

Indeed the first projective terms resolving L_i are h_{C_i},
h_{D_i}, then representables on add T by resolving the exact
kernel K_i. On that additive subcategory D L_j^o is the simple
at T_j. Thus the differential out of the degree-one Hom term
vanishes by minimality. The differential into this term vanishes
as well. Every element of D L_j^o(C_i) comes from a map C_i→T_j,
because D L_j^o is the top component of the projective evaluation
in the opposite category, i.e. the quotient of E(−,T_j) by sums
of composites through radical arrows of add T to T_j. The
composite of D_i→C_i with any map C_i→T_j is radical on each
summand, since a section from a T summand to C_i killed by the
minimal presentation is impossible. This proves the first equality.
Use duality on the Ext group for the other equality.

By (3) and (5), the projective cover E_j of N_j in A therefore
has multiplicities m^o_{ij}, so E_j ≅ J D_j^o. The kernel
calculation proving (2) worked already as a functor on E:
the kernel of h_{D_i}→K_i was the kernel of h_{B_i}→h_{P_i}.
Apply that calculation to Eᵒᵖ. It gives an objectwise exact sequence

    0→A(N_j,J−)→A(E_j,J−)→K_j^o→0

after identifying the middle term. Its lengths are exactly (4)
by the redundancy formula. At X=T_k the length on the right is
δ_k Z^o_{kj}, as stated.

The same Ext calculation gives δ_j m_{ji,n}=d_i m^o_{ij,n} at
each higher stage n of the minimal resolutions of L_i,L_j^o,
using the corresponding multiplicities of terms in add T, add P.
This does not require alternating summation of those resolutions.
