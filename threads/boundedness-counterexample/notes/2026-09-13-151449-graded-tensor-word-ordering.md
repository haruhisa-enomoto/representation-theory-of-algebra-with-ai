# Graded ordering excludes every tensor power of a negative-Euler source family

Date: 2026-09-13T15:14:49+09:00
Agent: /root
Status: proved/agent; the displayed profile certificate is also verified-computationally over GF(2)

## A graded ordering criterion

Let A be a split finite-dimensional algebra of finite global dimension and
let E_1,...,E_m be nonzero perfect complexes. Suppose each E_i is exceptional:
its self-Hom is k in degree zero and zero in every other degree. For a
nonzero total graded Hom space define

    d(i,j)=max{q:Hom(E_i,E_j[q])≠0}.

Suppose there are rational numbers φ_i such that

    d(i,j)>φ_j−φ_i  whenever i≠j and RHom(E_i,E_j)≠0.       (1)

For every t≥1, a basic presilting family of shifted tensor words

    (E_(i_1) tensor_k ... tensor_k E_(i_t))[s],  s∈Z,

has at most |A|^t members. All integer shifts and all words are allowed.

Indeed, the highest nonzero Hom degree between two words is the sum of
the coordinate highest degrees, unless a coordinate has zero total Hom,
in which case total Hom between the words is zero. For different words
u,v with nonzero total Hom, (1) gives

    d(u,v)>Φ(v)−Φ(u),  Φ(u)=Σ_j φ_(u_j).

Presilting compatibility of u[s_u] and v[s_v] requires
d(u,v)≤s_v−s_u. Consequently every nonzero total Hom between different
compatible words strictly increases the number s_u−Φ(u).
Repeated occurrences of the same word cannot have different shifts in
a presilting family, since its identity would give positive Hom in one
direction. Order the family by s_u−Φ(u). Its Euler matrix is upper
triangular with diagonal entries one. The Euler form factors through
K_0(A^⊗t), which has rank |A|^t. The claimed bound follows.

This also shows that different shifted words cannot become isomorphic:
an isomorphism would give nonzero Hom in both directions, contrary to
the strict inequalities. Tensor words themselves are exceptional by
the graded Künneth formula.

The same bound applies to a second family F_i over a split algebra B of
the same rank when each F_i is presilting with End(F_i)=k and

    Hom(E_i,E_j[q])≠0 implies Hom(F_i,F_j[q])≠0             (2)

for all i,j,q. Compatibility of F-words then implies compatibility of
the corresponding E-words. Tensor F-words have endomorphism ring k:
their degree-zero self-Hom can only use degree-zero factors, since no
factor has positive self-Hom. Thus these words are indecomposable.
Their possible additional identifications only reduce the basic count.

## The negative-Euler source

For any field k and integer r≥0, let A_r have vertices 0,1,2,3, arrows

    f:0→1,  h:2→3,  g:0→3,  t_1,...,t_r:1→2,

and relations f t_i=t_i h=0 for every i. It is a radical-square-zero
algebra of dimension r+7. For r≥1 its simple projective dimensions are
3,2,1,0, so its global dimension is three. For r=0 it is a hereditary
algebra with underlying graph A_4. All algebras are split of rank four.

Write P_i for the indecomposable right projective at vertex i. Let F_r
be the following ten complexes. Stalks are in degree zero; nonstalk
complexes are in degrees zero and one. The arrow label on a map of
projectives denotes the corresponding path from the target vertex to
the source vertex.

| Name | Complex |
| --- | --- |
| P0,P1,P2,P3 | The four projective stalks |
| f | P_1 → P_0, map f |
| g | P_3 → P_0, map g |
| h | P_3 → P_2, map h |
| fg | P_1⊕P_3 → P_0, column maps f,g |
| gh | P_3 → P_0⊕P_2, components g,h |
| fgh | P_1⊕P_3 → P_0⊕P_2, row-action block matrix [[f,0],[g,h]] |

Every member of F_r is indecomposable presilting and has endomorphism
ring k in the homotopy category. In particular, the last complex C_r
satisfies

    Hom(C_r,C_r[q]) = k^r for q=−1,
                       k   for q=0,
                       0   otherwise.

Its Euler self-pairing is 1−r, which is arbitrarily negative. To check
this directly, its degree-one Hom space is the three-dimensional space
of its displayed nonzero arrow blocks. The four diagonal vertex scalars
map onto that space, with one-dimensional kernel. The r maps
P_2→P_1 give its degree-minus-one Hom, and all their compositions with
the differential are zero. No homotopy kills them. The same elementary
calculation for the other five nonstalk shapes gives End=k and no
positive self-Hom. Stalks are immediate.

Negative Euler self-pairing therefore does not by itself exclude an
indecomposable presilting complex, even over an acyclic algebra of
finite global dimension. This observation is not a Boundedness
counterexample.

## Specialization and the explicit certificate

The ten complexes over A_0 are exceptional. Passing from A_0 to A_r
adds only the r-dimensional space of projective maps P_2→P_1. Every
new map composes to zero with f,g,h, since the radical squares to zero.
In the Hom complex between any two of the ten displayed objects, these
new basis maps therefore form a direct summand with zero differential.
The differential of an old basis map has no new-arrow component.
Thus the Hom complexes split as

    Hom_complex over A_r = Hom_complex over A_0
                           ⊕ (new-arrow graded space with zero differential).

This proves (2) over every field, in every degree and for arbitrary r.

In the order of the table, a certificate for (1) over A_0 is

    5φ = (0,1,0,1,4,3,2,2,4,3).

All graded Hom is in degrees −1,0,1; over A_0 there is no degree-minus-one
Hom between any two of these ten objects. For distinct objects, every
nonzero degree-zero Hom goes from a larger displayed numerator to a
smaller one. Degree-one Hom automatically satisfies (1), since the
numerators lie between zero and four.

These statements can be checked directly in the Hom complexes over the
radical-square-zero quiver. Their bases are vertex identities and the
three arrows f,g,h. Differentials send identities to signed arrow
combinations and send arrows to zero. The differential from degree zero
to degree one is a transpose of a graph incidence matrix, possibly with
rows grounded by a missing endpoint variable. Its ranks are independent
of the field. In degree minus one, distinct identity columns have disjoint
supports, with nonzero coefficients ±1; its rank is likewise independent
of the field. This gives a field-independent way to check the certificate,
not an inference from a finite-field rank calculation alone.

The [verifier](../../../experiments/boundedness-counterexample/graded-square-zero-pool.py)
computes all 100 ordered-pair graded profiles over GF(2) for r=0 and r=2
using QPA. It checks the displayed potential, the exceptional A_0
diagonals, Hom-support inclusion, and the negative self-Hom of C_2.
The [computation record](../../../results/boundedness-counterexample/graded-square-zero-pool.md)
links the complete matrices and encodings.

Combining (1) and (2), for every field, every r≥0 and every t≥1,

    a basic presilting family of shifted length-t words from F_r
    has at most 4^t members.

This includes arbitrary integer shifts and all tensor lengths. It does
not include other presilting complexes over A_r.

## Canonical implications

Universal Boundedness remains unresolved. The negative-Euler source
family cannot give an oversized presilting object by tensor products
and shifts. Increasing r, tensor length or shift range does not escape
this obstruction. A new graded tensor construction must avoid the
Hom-support comparison with an exceptional family admitting (1), or
use additional source complexes outside the ten-object family.

An unshifted tensor-square diagnostic attained the expected rank, but
the subsequent shifted graph and integer-shift solver runs were stopped
after this stronger proof was established. They are not negative solver
certificates. The universal-in-t conclusion rests on the argument above.
