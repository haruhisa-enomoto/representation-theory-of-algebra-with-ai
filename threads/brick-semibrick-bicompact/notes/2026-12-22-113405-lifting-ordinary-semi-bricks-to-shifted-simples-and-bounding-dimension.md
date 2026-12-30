# Lifting ordinary semibricks to shifted simples and bounding dimension

Date: 2026-12-22T11:34:05+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let h=f[1]∗t be a noetherian small tilt for finite modules
over a finite-dimensional algebra A over any field k.
Let 𝒮 be **any** Serre subcategory, W its corresponding
wide category in mod A. Use [finite wide supports](2026-12-22-112050-finite-wide-supports-at-noetherian-tilts.md).
Write C for the finite set of ordinary W-simple constituents
of all objects in t∩W, and 𝒞⊆𝒮 for the Serre closure of
t∩W. Its wide category consists of the objects in W
supported on C.

## A bijection preserving endomorphisms

The following sets are in bijection.

* Ordinary W-simple types R outside C.
* Simple types in 𝒮 outside 𝒞. These are all shifted.

The bijection has the form R↦N_R[1] with

    0 → U_R → R[1] → N_R[1] → 0       in h,
    0 → R → N_R → U_R → 0             in W.                   (1)

Here U_R∈t is the largest 𝒞-subobject of R[1]. In W the
simple R is the entire socle of N_R. We have canonical
isomorphisms

    End_A(R) ≅ End_A(N_R)
    Ext¹_A(T,R) ≅ Hom_A(T,U_R)       for T∈t∩W.

In particular N_R for the indicated R form a semibrick
of ordinary modules.

Indeed R∈f as the pair restricts to W. Every proper
subobject of R[1] in h is in degree zero. Its H⁻¹ would
otherwise map isomorphically to R by W-simplicity, and
then the cohomology sequence forces the subobject to be
the whole R[1]. Thus all proper subobjects lie in 𝒞,
whereas R[1] itself is outside. Finite sums remain proper
by Serre closure. Noetherianity gives their maximum U_R.
The top is simple and shifted by the cohomology sequence,
giving (1). Any nonzero W-simple subobject B⊆N_R belongs
to f and maps after shifting onto this top. It cannot
belong to C by Serre closure, so is contained in R by
the second sequence. Restricting endomorphisms to R
is injective since Hom(U_R,N_R)=0 and is surjective by
functoriality of the largest subobject in (1). Applying
Hom_h(T,−) to the first sequence gives the Ext formula
since Hom_h(T,N_R[1])=0 by simplicity outside 𝒞.

Conversely any simple in 𝒮 outside 𝒞 has the form N[1].
Take a W-simple subobject R⊆N. Again R[1] maps onto N[1]
so R is outside C and N≅N_R. The W-socle computation gives
uniqueness, and the semibrick claim follows by shifting
back.

## Uniform size when 𝒞 has finite length on every object

Assume now that 𝒞 is a length category, allowing infinitely
many objects. Fix d. There is a bound depending just on
d and the fixed categories such that

    dim_F N_R is bounded whenever dim_F R ≤ d,               (2)

where F ranges over **all finite extension fields of k
acting on R by module endomorphisms**. Use the induced
action on N_R in (1). This includes F=k, and gives uniform
control of endolength whenever the endomorphism fields
of the R are commutative. There is no separability
assumption. One may also use a bound on the degrees
of the division algebras over their centers together
with a bound on endolength, by taking F the center.

Here is the proof, including why the statement is uniform
over field extensions of unbounded degree. Write S_i
for the simple types of 𝒞, a finite set since the rank of
K₀(𝒞) is |C|. The case 𝒞=0 is immediate. Put

    e_i=dimₖ End S_i,       e=max_i e_i.

For m≥1 the full subcategory of objects of Loewy length
at most m in 𝒞 is abelian, closed under subquotients
and has finite projective covers P_{i,m} of S_i. Indeed
Hom and Ext¹ are finite-dimensional in h, and the proof
by taking objects of maximal length with given simple
top under a Loewy bound works here. Each radical layer
bounds the next by the Ext¹ dimensions between simples.
A nonsplit extension of an object of maximal length for
a fixed simple top by a simple, within this subcategory,
would have the same top, a contradiction. Projectivity
follows by induction on length. See the [bounded Loewy
argument](2026-12-22-031710-wide-restriction-on-subquotients-of-a-tilted-heart.md).

Every map P_{i,m}→R[1] factors through the m-th socle
soc_m U_R in 𝒞 by its image. Moreover

    Hom_h(P_{i,m},R[1]) ≅ Ext¹_A(H⁰P_{i,m},R),

because Hom_A(H⁻¹P_{i,m},R)=0 by disjoint W-support.
This is an F-linear isomorphism. Exact Hom from the
projective covers therefore gives

    ℓ_𝒞(soc_m U_R) / [F:k]
       = Σ_i dim_F Ext¹_A(H⁰P_{i,m},R) / e_i.                 (3)

Each nonzero socle layer of U_R has length at least
[F:k]/e. Indeed its Hom from some S_i is a nonzero
F-space since the layer is invariant under the field
action. Thus for any integer a≥1,

    ℓ_𝒞(U_R) / [F:k] ≥ a
    ⇔ the right side of (3) for m=ae is ≥ a.                 (4)

If the layers last that long the lower bound holds
already on those layers, and otherwise they exhaust U_R.

Choose an embedding of F in an algebraic closure of k,
and write R over F in an F-basis. The resulting points in
the union of the affine representation schemes in sizes
at most d over the algebraic closure form a noetherian
subspace in the Zariski topology, with no constructibility
requirement on this subset. Each dimension on the right
of (3) is the dimension of an ordinary Ext¹ over the
algebraic closure after extending the fixed first argument
from k and the matrix representation from F. Indeed compute
by a finite initial segment of a projective resolution
of H⁰P_{i,m} over k. These dimensions are upper
semicontinuous by matrix ranks. No scalar extension of
the torsion pair is used.

Consequently (4) defines a descending sequence of closed
sets on that subspace. It is well-defined even if two
choices yield the same geometric point, by (3)–(4).
Their intersection is empty since each original U_R is
of finite length. Noetherianity gives a common bound
on ℓ_𝒞(U_R)/[F:k]. The k-dimension of the ordinary module
U_R is at most this length before division times the
maximum total cohomology dimension of an S_i by the
long cohomology sequence. Now (1) proves (2).

The length hypothesis in this argument is local to 𝒞.
No uniform size statement for (1) with unrestricted
noetherian 𝒞 is needed here.
