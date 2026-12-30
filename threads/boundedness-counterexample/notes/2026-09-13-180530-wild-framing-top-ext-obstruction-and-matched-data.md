# Wild framing: a top-Ext obstruction and matching replacement data

Date: 2026-09-13T18:05:30+09:00
Agent: /root
Status: proved/agent for the obstruction; verified-computationally over GF(7)
for the displayed module profiles. No connecting bimodule for the replacement
data has been constructed.

Follow-up, 2026-09-13 18:34: the
[naturality audit](2026-09-13-183406-natural-first-ext-gates-and-hereditary-framing-exclusion.md)
excludes the proposed self-orthogonal realization for every connecting
bimodule. The numerical profiles and projective head maps below remain
valid. The realization discussion records the earlier construction
stage; it is no longer an open route to self-orthogonal lifts.

## A framing family with singular Hom matrix

Let C be the three-arrow Kronecker algebra x,y,z:0→1 over GF(7).
Use λ_i=i for 0≤i≤5. Let R_i=(k,k;1,λ_i,0), and define V_i of
dimension (6,6) by

    x=I_6, y=diag(0,1,2,3,4,5),
    (z_i)_(a,b)=1 if a=i and b≠i, and zero otherwise.

There is an exact sequence

    0→⊕_(l≠i) R_l → V_i → R_i →0.                  (1)

Write W_i=⊕_(l≠i)R_l for the indicated submodule. The diagonal
eigenvalues force a Hom map V_i→V_j to be diagonal in these bases.
The z equation then leaves only scalar identities if i=j and only
the i-th diagonal entry if i≠j. Hence

    Homdim(V_i,V_j)=1,
    Homdim(V_i,W_j)=1−δ_ij,
    Homdim(V_i,R_j)=δ_ij.

The hereditary Euler form gives Ext¹dim(V_i,V_j)=37 and
Ext¹dim(V_i,R_j)=6+δ_ij. In particular the V_i are pairwise
nonisomorphic bricks, though not self-orthogonal. Their off-diagonal
maps compose to zero.

If an old-corner Hom-orthogonal brick family M_i can be lifted with
adjoint framing maps V_i→Hom_H(L,M_i) having kernels W_i, its final
Hom matrix is I+(J−I)=J. Thus this wild framing escapes the positive
determinant obstruction for regular two-arrow framing. It does not
by itself supply Ext vanishing.

## The first actual five-simple lift fails

Use the old fourteen-dimensional three-simple algebra and six modules
from [claim 108's note](2026-09-13-144239-six-maximal-self-orthogonal-bricks.md),
now over GF(7). Their matrices, in the binary order from the original
verifier, are

    Hom=I, Ext¹=P, Ext²=J−I+P,

where P reverses the six labels. The new verifier checks these profiles
directly over GF(7).

The simplest C–H-bimodule has L_0=L_1=⊕M_i, with the left actions
of x,y,z equal to identity, diag(λ_i), and zero. The six lifts use
the top quotients V_i→R_i on their C-parts and M_i on their H-parts.
The [fixed-lift verifier](../../../experiments/boundedness-counterexample/wild-regular-framing.py)
constructs the resulting bound quiver algebra and all six modules
with QPA. The algebra has dimension 55 and five simples; each lift
has dimension vector (6,6,1,1,1), and their Hom matrix is J. However,
their four computed positive Ext matrices are

    Ext¹=31J−I,  Ext²=0,  Ext³=6J+P,  Ext⁴=37J−I+P.  (2)

In particular each lift has self-Ext dimensions 30 and 36 in degrees
one and four. It is not a Boundedness counterexample.

## Why no bimodule repairs these particular old inputs

The failure is stronger than (2). Keep the six V_i fixed, and let H
have global dimension two. Suppose the old modules M_i are individually
self-orthogonal. For an arbitrary C–H-bimodule L and arbitrary framing
maps, assume the lifts U_i are mutually self-orthogonal. Put

    F_j^q=Ext_H^q(L,M_j),

with its right C-module structure. The triangular-module mapping
triangle is

    RHom_Γ(U_i,U_j) → RHom_H(M_i,M_j) ⊕ RHom_C(V_i,V_j)
      → RHom_C(V_i,RHom_H(L,M_j)) → .               (3)

It follows by resolving the C-part and applying Hom to the standard
induction triangle; it uses derived tensor, so no flatness of L is
assumed. Since C is hereditary, the dimensions on the last term are

    dim H^p = Homdim_C(V_i,F_j^p)
              + Ext¹dim_C(V_i,F_j^(p−1)).           (4)

The last term has no degree above three. Vanishing of Ext⁴_Γ gives
Ext¹_C(V_i,F_j²)=0 for every i,j. Vanishing in degrees two and three
identifies H² of that last term with Ext²_H(M_i,M_j). On the diagonal
the latter is zero, so Hom_C(V_j,F_j²)=0 as well. All V_i have the
same dimension vector. Their Euler pairings with a fixed F_j² are
therefore equal; the established Ext¹ vanishing implies

    RHom_C(V_i,F_j²)=0 for all i,j,
    Ext¹dim_C(V_i,F_j¹)=Ext²dim_H(M_i,M_j).           (5)

Now let Z be any C-module with Ext¹_C(V_j,Z)=0. Sequence (1) forces
Ext¹_C(R_l,Z)=0 for every l≠j. For i≠j, the long exact sequence
for (1) at i consequently gives

    Ext¹_C(V_i,Z) ≅ Ext¹_C(R_j,Z).                  (6)

Thus every off-diagonal entry in column j of the last matrix in (5)
must be equal. The old matrix J−I+P fails this condition: one such
entry is two and the other four are one. No C–H-bimodule and no
framing maps can make those six old inputs self-orthogonal with these
V_i. This conclusion is not just a failure of the separable choice
of L used in (2).

## A replacement old corner passes the obstruction

Over GF(7), let H' again have three arrows a_0,a_1,a_2:0→1 and
b_0,b_1,b_2:1→2. Its four relations have the following coefficient
rows in the order a_0b_0,a_0b_1,...,a_2b_2:

    (1,1,0,5,4,4,0,0,0),
    (5,2,0,2,1,0,4,0,0),
    (6,3,6,0,6,0,0,4,0),
    (1,0,4,1,0,0,0,0,4).

Take six thin modules, with the following a and b rows:

    (0,1,3); (1,0,4)
    (1,0,1); (1,6,6)
    (1,4,3); (1,4,1)
    (1,4,5); (1,5,3)
    (1,5,4); (0,1,0)
    (1,5,5); (1,5,5).

The [replacement verifier](../../../experiments/boundedness-counterexample/wild-framing-compatible-ext-data.py)
checks that H' has dimension 14 and simple projective dimensions
2,1,0. The six modules have

    Hom=I, Ext¹=0, Ext²=J−I.                         (7)

They are individually exceptional, not mutually self-orthogonal.
The generator found this input by taking five random rank-one
coefficient vectors over GF(7), using their four-dimensional annihilator
as relation space, and checking the resulting thin points. The fixed
candidate is now verified separately; no completeness of that random
discovery is claimed.

There are explicit C-modules Z_j of dimension (9,2) satisfying

    Homdim(V_i,Z_j)=31−δ_ij,
    Ext¹dim(V_i,Z_j)=1−δ_ij.                         (8)

Their first five matrix rows are

    x: (1,0), (0,1), (0,0), (0,0), (0,0),
    y: (λ_j,0), (0,λ_j), (0,0), (1,0), (0,1),
    z: (0,0), (0,0), (1,0), (0,1), (0,0),

and the last four rows are zero. Thus Z_j is the displayed (5,2)
module plus four copies of the injective simple at vertex 0. QPA
checks all 36 Hom and Ext¹ pairs in (8). The Ext¹ matrix in (8)
equals the old-corner Ext² matrix in (7), exactly as required by (5).

## The unresolved realization problem

A concrete sufficient target is one C–H'-bimodule L with

    Hom_H'(L,M_j) ≅ R_j,
    Ext¹_H'(L,M_j) ≅ Z_j,
    Ext²_H'(L,M_j)=0                                (9)

as C-modules, together with the natural top framing maps. With (9),
the dimension profiles on the two right-hand terms of (3) allow
exact cancellation: in degrees zero, one, two their dimensions are
respectively (1+δ_ij,37,1−δ_ij) and (δ_ij,37,1−δ_ij).
But the induced maps in degrees one and two must actually be
isomorphisms. Neither (9) nor those map conditions has been realized.
The values for different j cannot be chosen independently: they must
come from the same bimodule and its three actual structure maps.

The degree-zero part can already be realized by projective maps.
Let X,Y:P_2→P_0 have path coefficient rows

    X=(0,1,0,2,3,3,3,6,4),
    Y=(0,0,5,1,4,1,1,0,4).

Their evaluations on the six modules are respectively

    (1,6,4,5,5,3), (0,6,1,1,6,1).

The first row has no zero, and the ratios of the second to the first
are 0,1,2,3,4,5. Thus the two projective arrows X,Y, with third
arrow zero, induce exactly the R_j after rescaling. The verifier
checks these evaluations; no extension field is required.

A remaining component-level construction is to take

    L_1=P_2⊕S_1,  L_0=P_0⊕N,

where Hom_H'(N,M_j)=0, Ext¹_H'(N,M_j) has dimension nine and
Ext²_H'(N,M_j)=0. Three maps S_1→N must induce the prescribed Z_j
on Ext¹; here Ext¹_H'(S_1,M_j) has dimension two. The projective head
maps are the X,Y just displayed. Maps P_2→N can couple head and
tail without altering the separate Hom and Ext¹ action matrices.
They cannot simply be omitted: a direct-sum head/tail bimodule makes
the framing map zero on the tail, so the required cancellation maps
into that tail remain zero. The induced degree-one and degree-two
maps still need to be computed for any proposed coupling.

Nontrivial maps from S_1 into modules with vertex-0 support may be
needed to make the induced Ext¹ arrows vary with j. This is a
construction lead, not an existence assertion for N or L.

## Canonical implications

The old six-module input is excluded for this entire wild framing
family, with arbitrary connecting bimodule. The replacement has a
different old-corner algebra and passes that obstruction, with explicit
matching C-module Ext profiles. Universal Boundedness remains unresolved.
An actual six-module self-orthogonal lift over the five-simple algebra
would refute it, but none has been constructed here.

The subsequent naturality audit proves that these specific lifts cannot
be self-orthogonal: their first self-Ext dimension is at least 30.
It also excludes any equal-class framing over a hereditary algebra for
the displayed old semibrick, and any hereditary framing with at most
two simples even when the framing classes differ. This correction
changes the research allocation, not the checked Hom/Ext tables.
