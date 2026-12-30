# Exact Grothendieck classes in families and the boundary of positivity

Date: 2026-10-21T02:17:26+09:00
Agent: /root
Constructing agent: `/root/tensor_goodness`; proof preserved without independent audit.

Status: proved/agent.
Not independently audited or owner-checked. No novelty claim.

The first statement below applies to all Artin algebras. The geometric
statement is restricted to finite-dimensional algebras over an
algebraically closed field; it is not used to claim the full Artin result.
The final example is defined over every field.

## Finite numerical fibers for bounded module length

Let (C,V) be a complete hereditary cotorsion pair in finitely generated
modules over an Artin R-algebra A, with core add T. Write

```text
X=K_0(C),   Y=K_0(V),   r=(s(A)+|T|)/2.
```

The existing Hom-pairing theorem gives free groups X,Y of rank r and a
perfect rational pairing

```text
h([M],[N])=length_R Hom_A(M,N).
```

Choose actual objects V_1,...,V_r in V whose classes form a Q-basis of
Y tensor Q. Such objects exist because object classes span Y. Then

```text
X -> Z^r,   x |-> (h(x,[V_j]))_j
```

is injective. Indeed its rationalization is injective by perfectness,
and X is torsion free.

For every M in C,

```text
0 <= h([M],[V_j])
  <= length_R Hom_R(M,V_j)
  <= length_R(M) length_R(V_j).
```

For the last inequality, filter M by simple R-modules. Left exactness
of Hom_R(-,V_j) bounds its length by the sum of the lengths obtained on
the factors. Every simple R-module is cyclic, so evaluation at a
generator embeds its Hom module into V_j.

It follows that the actual modules M in C of R-length at most N
represent at most

```text
product over j of (N length_R(V_j)+1)
```

distinct elements of K_0(C). The dual statement for V follows by choosing
actual C-objects whose classes form a rational basis. This is a finite
numerical-fiber theorem, not a bound on isomorphism classes or a proof
that rank X is at most s(A).

## Openness and local constancy

Now assume k is algebraically closed and A is a finite-dimensional
basic k-algebra. Fix primitive idempotents and a dimension vector d,
and denote the affine representation variety by Rep_A(d).
Let C_d and V_d denote the loci represented by C and V.

The complete pair has finite extension generators G_C,G_V: every
object of C, respectively V, is a summand of an object obtained by
finitely many extensions of objects in add G_C, respectively add G_V.
The uniform bound available in this setting is not needed in this
argument. Since Ext^1-perpendicular classes are closed under extensions
and summands, the cotorsion identities give

```text
C = {M : Ext^1_A(M,G_V)=0},
V = {N : Ext^1_A(G_C,N)=0}.                              (1)
```

In particular C_d and V_d are open subvarieties.

Here is also a direct reason that Hom dimensions are locally constant
on the relevant perpendicular locus. Fix V in V and begin an injective
resolution

```text
0 -> V -> I^0 -> I^1 -> I^2.
```

On Rep_A(d), the spaces Hom_A(M,I^j) form trivial vector bundles of
constant ranks n_j. Indeed each I^j is a finite sum of D(e_a A), and
the natural identification

```text
Hom_A(M,D(e_a A)) = D(e_a M)
```

uses fixed vertex vector spaces. The two induced differentials are
regular matrices in the representation coordinates. If their ranks
at M are ρ_0(M),ρ_1(M), then

```text
dim Ext^1_A(M,V)=n_1-ρ_0(M)-ρ_1(M),
dim Hom_A(M,V)=n_0-ρ_0(M).
```

Each rank is lower semicontinuous, and their sum is always at most
n_1 because the adjacent differentials compose to zero. At a point
where Ext^1 vanishes, their sum is n_1. On a sufficiently small open
neighborhood, neither rank can decrease; the bound on their sum then
forces both to remain constant. This proves both the openness of that
Ext-vanishing locus and local constancy of Hom dimension there.
The corresponding argument with a projective resolution proves the
second openness assertion in (1).

Apply this to the finitely many Hom detectors V_j chosen above.
Their Hom dimensions are locally constant on C_d and jointly determine
the class in K_0(C). Therefore:

> The exact Grothendieck class [M] is constant on every connected
> component of C_d.

The dual assertion holds for V_d. This does not assert that equality
of exact Grothendieck classes implies that two modules lie in the same
connected component.

## The component monoid

Form a commutative monoid Γ_C as follows. Its elements are the connected
components of C_d, for all dimension vectors d, and addition is induced
by direct sum. The zero-dimensional zero module gives the zero element.

This is well defined. The direct-sum operation is a morphism of
representation varieties. Varying either input within a connected
component leaves its output within a single connected component.
Changing the chosen standard block decomposition only changes the
result by base change. The base-change group product_a GL_{d_a}(k) is
connected, so isomorphic modules belong to the same connected component.
The same observation gives commutativity and associativity.

There is a canonical isomorphism of abelian groups

```text
Γ_C^gp = K_0(C),                                         (2)
```

where Γ_C^gp is the group completion.

To prove this, local constancy gives a homomorphism Γ_C^gp -> K_0(C)
sending a component to the class of any object it contains. Conversely,
send an object M of C to its component in Γ_C^gp. This assignment respects
every exact relation. In fact, choose vector-space splittings of an
exact sequence

```text
0 -> M' -> M -> M'' -> 0
```

at all vertices. Its extension is represented by upper block triangular
action matrices. Multiply each off-diagonal block by t. The defining
algebra relations remain satisfied, since the off-diagonal part of
each relation is linear in those blocks. This gives a morphism

```text
A^1_k -> Rep_A(dim M)
```

whose fiber at 0 is M' direct-sum M'', whose fiber at 1 is M, and whose
every fiber is an extension of M'' by M'. Extension closure keeps the
whole family inside C. Its image is connected, so M and M' direct-sum
M'' define the same element of Γ_C. Hence the assignment factors through
K_0(C). The two resulting homomorphisms are inverse on object generators,
which proves (2).

The missing general counting input could therefore be expressed as a
rank bound on this component group. Connectedness of each C_d is much
stronger and fails even for the projective pair in the example below.
Fixed projective-presentation spaces alone do not prove that rank
bound: fixed-rank and prescribed-kernel loci need not be irreducible.

## A small actual example limiting positivity arguments

Let k be any field. Define A=S direct-sum J as a split square-zero
extension, with

```text
S=k e_1 direct-sum k e_2,  J^2=0,
dim e_1 J e_1=0,  dim e_1 J e_2=1,
dim e_2 J e_1=2,  dim e_2 J e_2=1.
```

Multiplication on J is zero and the indicated corners specify its
S-bimodule structure. This defines a six-dimensional basic split
algebra. Its left projective Cartan matrix is

```text
C_A = [1 1]
      [2 2].
```

Both indecomposable projectives P_1=Ae_1 and P_2=Ae_2 have dimension
vector (1,2), while their tops S_1,S_2 are distinct.

Take the complete hereditary pair (proj A,mod A), with T=A and B=A.
The exact Grothendieck groups have the projective and simple bases,
and the Hom pairing is the identity matrix because
Hom_A(P_a,S_b) has dimension δ_ab. The category proj A is generated
under sums and summands by A; every module is an extension of its
semisimple top by its semisimple radical, so mod A has the finite
extension generator S_1 direct-sum S_2 with extension length at most two.

Nevertheless the right and left Cartan kernels are the distinct lines

```text
K=Q(1,-1),       L=Q(2,-1),
```

and hence K intersect L=0. The reverse Cartan pairing on these lines
is nonzero:

```text
(1,-1) C_A (2,-1)^t = -1.
```

Thus actual length functions, Hom positivity, finite extension
generation, and Loewy length two are all compatible with nonzero
transverse Cartan kernels and a perfect pairing between them. This
does not refute the more specialized criterion requiring that the
Cartan matrix on the other side be nonsingular: here both sides are
the same singular algebra, and the counts agree.

If k is algebraically closed, fix d_n=(n,2n). The projective locus
C_{d_n} consists of exactly the n+1 isomorphism classes

```text
P_1^a direct-sum P_2^{n-a},       0<=a<=n.
```

Their exact Grothendieck classes are the distinct pairs (a,n-a).
Local constancy separates their orbits into different connected
components, and each orbit is connected. Thus C_{d_n} has exactly n+1
connected components. In particular neither the number of components
nor the number of exact Grothendieck classes of a fixed dimension
vector admits a uniform bound from the fixed Loewy length and finite
extension generators. Its component group still has rank two, in
accordance with counting.

## Relation to the positive syzygy result

The [syzygy composition-factor note](2026-10-21-021314-syzygy-composition-factors-and-exact-grothendieck-basis.md) proves a rank theorem
by using composition factors of syzygies, rather than trying to force
the geometric loci above to be connected. Under its explicit hypothesis
it constructs p independent generators of K_0(C), and that hypothesis
is automatic for radical-square-zero Artin algebras.

The positivity and family statements here neither prove that hypothesis
in general nor supply a substitute for it.

Inputs are the existing exact Hom-pairing theorem and finite extension
generation for finite complete hereditary pairs. No independent audit
of those inputs was undertaken. The algebra example was checked directly
from its square-zero definition; no QPA or other computation was used.
No computational data outputs were produced.

## Canonical implications

Claim 22 gains the connected-component group description over an
algebraically closed field. The square-zero example limits positivity
and connectedness arguments; it does not meet the nonsingular-Cartan
hypothesis of the stronger kernel criterion or refute counting.
