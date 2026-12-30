# Two disjoint bricks replace extension of functors

Date: 2026-09-11T09:05:45+09:00
Agent: GPT-6

Status: proved/agent for the construction and its application to the full
proof. The finite tame concealed input is proved/literature in the scope
specified below. No manuscript edits or computations are involved.

## Result and saving in the full proof

Both distributive branches can construct their large brick by the same
arrow formula from two fixed finite bricks with disjoint vertex supports.
The tame concealed source supplies this stronger support property, not
merely Hom-orthogonality. On the band cycle the property is immediate.

This removes the finite fully faithful embedding theorem and its
extension to arbitrary modules from the proof's tame concealed branch.
It also makes the marked-source brick calculation an instance of the
same lemma. The structural covering input and the common winding
transport remain. The non-distributive socle-quotient branch is unchanged.

## 1. The finite data and their arrow description

Let A=kQ/I be a finite-dimensional bound-quiver algebra over any field k.
Fix nonzero finite-dimensional representations P,Q' such that

    End_A(P)=End_A(Q')=k,
    P_i=0 or Q'_i=0 at every vertex i,
    dim_k Ext^1_A(P,Q') >= 2.

The prime distinguishes the module Q' from the quiver Q. All modules
are left modules; an arrow alpha:i -> j acts from vertex i to vertex j.

An extension 0 -> Q' -> E -> P -> 0 has a unique splitting at the level
of vertex spaces. If Q'_i=0, the quotient identifies E_i with P_i; if
P_i=0, the injection identifies E_i with Q'_i. Its arrow matrices are
therefore canonically of the form

    E(alpha) = [ Q'(alpha)   z_alpha ]
               [     0      P(alpha) ],
    z_alpha:P_i -> Q'_j.

Let Z be the space of all tuples z=(z_alpha) making these matrices
satisfy I. This is a vector space: a product of upper triangular
matrices has an off-diagonal block linear in the z_alpha, since every
term uses precisely one off-diagonal block. The diagonal blocks already
satisfy I. Thus the remaining relation equations are homogeneous linear
equations in z.

Equivalence of extensions cannot change z. An equivalence inducing
identities on the two ends is the identity at every vertex, by disjoint
support. Conversely the displayed matrices recover every extension.
Baer addition and scalar multiplication are addition and scalar
multiplication of their off-diagonal blocks, as is seen from the
vertexwise pullback and pushout defining these operations. Hence

    Ext^1_A(P,Q') = Z

naturally as vector spaces. In particular choose two linearly independent
tuples z_1,z_2 in Z. There is no quotient by change-of-splitting terms
to handle in the construction or its morphism calculation.

## 2. Direct construction in arbitrary dimension

For any Kronecker representation T=(V,W;a,b), with arbitrary vector
spaces and a,b:V -> W, define F(T) by

    F(T)_i = (Q'_i tensor W) direct-sum (P_i tensor V),

    F(T)(alpha) =
      [ Q'(alpha) tensor 1_W    z_1,alpha tensor a + z_2,alpha tensor b ]
      [            0                         P(alpha) tensor 1_V     ].

The same linearity of the off-diagonal relation equations proves that
F(T) satisfies I: each equation is the corresponding zero equation for
z_1 tensored with a, plus the zero equation for z_2 tensored with b.
There is an exact sequence

    0 -> Q' tensor W -> F(T) -> P tensor V -> 0.

For a Kronecker morphism (g,h):T -> T', use 1_(Q') tensor h on the
first summand and 1_P tensor g on the second. The two intertwining
equations h a=a' g and h b=b' g verify that this is an A-morphism.
This defines a k-linear functor on all Kronecker modules from the outset.
It is exact because its construction at each vertex is tensoring a
vector-space sequence with a fixed finite-dimensional space and taking
a finite direct sum. Exactness requires no extension by colimits.

## 3. All morphisms come from Kronecker morphisms

We use one elementary fact: for a nonzero finite-dimensional brick B,

    Hom_A(B tensor U, B tensor U') = 1_B tensor Hom_k(U,U')

for arbitrary U,U'. To see this, restrict a map to B tensor u for each
u in U. Its finite-dimensional image is contained in B tensor U'_0
for some finite-dimensional U'_0. Expanding in a basis of U'_0 gives
A-endomorphisms of B, all scalar. Their coefficients define a unique
vector g(u) in U'. Linearity gives a unique map g:U -> U'.

Now let f:F(T) -> F(T') be arbitrary. At every vertex only one of the
two summands can be nonzero. Thus f is block diagonal automatically;
it restricts to a map Q' tensor W -> Q' tensor W' and induces a map
P tensor V -> P tensor V'. These are A-morphisms, so the preceding
fact gives unique h:W -> W' and g:V -> V'. The remaining arrow equations
are exactly

    z_1 tensor (h a-a' g) + z_2 tensor (h b-b' g) = 0.       (*)

They hold in

    [direct-sum_(alpha:i -> j) Hom_k(P_i,Q'_j)]
      tensor Hom_k(V,W').

The first factor is finite-dimensional. Applying two linear functionals
that extract the coefficients of z_1,z_2 in (*) gives

    h a=a' g,    h b=b' g.

Consequently F is fully faithful on arbitrary modules, with

    End_A(F(T)) = End_K(T).

The proof uses neither infinite-dimensional duality nor an Ext-tensor
commutation formula involving arbitrary modules. Only finite-dimensional
coefficients z_1,z_2 are extracted; Hom_k(V,W') can be of any dimension.

Finally,

    dim F(T) = (dim Q') dim W + (dim P) dim V.

If dim V=dim W=kappa is infinite, this is exactly kappa. Therefore a
large Kronecker brick gives a large A-brick directly, with no separate
regular-module dimension estimate in this step.
More generally the formula preserves every infinite total dimension
dim V+dim W, since dim P and dim Q' are positive finite integers.

## 4. The tame concealed input has disjoint support

The checked source is Klaus Bongartz, "Representation embeddings and
the second Brauer--Thrall conjecture," arXiv:1611.02017v5, 27 May 2023.
The local catalog was checked by title. Its versioned TeX source is
`references/items/arxiv/1611.02017v5/source/arxiv-source.tex`.

The lemma at lines 797--803, with proof through line 826, states that,
up to duality, a tame concealed algebra has an exact sequence

    0 -> S(x) -> N -> V_0 -> 0,

where dim N(x)=1, S(x) is simple projective, S(x) and V_0 are bricks
orthogonal in both directions, and dim Ext^1(V_0,S(x))=2. This finite
statement is the proved/literature input. It was already used to obtain
the finite embedding in the original proof, via the source's Theorem 3.

The support consequence is immediate but useful: exactness at x and
dim N(x)=dim S(x)=1 give V_0(x)=0, while S(x) is zero elsewhere. Thus
P=V_0 and Q'=S(x) satisfy all hypotheses of Sections 1--3.

If the source supplies the sequence over the opposite algebra instead,
dualize its finite-dimensional terms and two extension classes first.
This gives over A the pair P=D S(x), Q'=D V_0, with the Ext arguments
reversed and still of dimension two. Their supports remain disjoint.
Then apply the direct formula to arbitrary V,W. No duality is applied
to the infinite Kronecker representation or its output.

For the full proof, take the fixed finite convex tame concealed algebra
C supplied by the structural reduction, use this pair to obtain F(T),
extend by zero, and apply the existing finite-support covering transport.
The brick, its exact infinite dimension, and its support in the fixed
finite set C_0 have all been established directly. The torsion-free
covering group and the radical bound downstairs are unchanged.

## 5. The band construction is the same formula

Let D be the finite cycle quiver associated with the band, and choose
a source u. It is not a directed cycle, so kD is finite-dimensional.
Set P=S_u. Let Q' have k at every vertex other than u, zero at u,
and identity maps on the remaining path D minus u. That path is
connected, so End(Q')=k; also End(P)=k and the supports are disjoint.

The only possibly nonzero maps P_i -> Q'_j occur on the two arrows
leaving u. They are independent scalar parameters. There are no bound
relations in kD, so Z=k^2. Choosing its standard basis makes F(T)
exactly the existing band representation: V at u, W elsewhere, a,b
on the two outgoing arrows, and identities on the remaining arrows.
The length-two cycle with parallel outgoing arrows is included.

Section 3 now gives its endomorphism algebra without a second brick
calculation. The existing marking argument is retained: for a large
Kronecker brick, a,b are nonisomorphisms, and u is the unique vertex
with two outgoing nonisomorphisms. The existing matching theorem then
transports the representation downstairs. Its relations, symmetry
check and uniform nilpotence bound are exactly those already proved.

## 6. Assessment for the full proof

This replaces a proof dependency, rather than supplying an additional
class of algebras. The two distributive branches together use:

1. Two finite bricks with disjoint support and two extension parameters:
   the checked tame concealed lemma, or the elementary pair on a cycle.
2. The one direct formula and morphism calculation above.
3. The already established common finite-block transport downstairs.

The finite embedding theorem, construction of an extension of that
functor, proof of its full faithfulness by gluing finite stages, and
its separate dimension estimate are unnecessary in this route. In
particular the proof no longer needs that an arbitrary finite fully
faithful exact functor extends to all modules. The
[extension-by-unions lemma](2026-09-10-200943-extend-finite-embeddings-by-unions.md)
remains valid as a general result.

Disjoint support is the reason the replacement is short: no correction
block survives, and two coefficient functionals finish the Hom proof.
The extra preliminary work is the finite arrow description of two
extension classes. Both applications use it, and no general theory of
infinite extensions is introduced. This is a net simplification of the
mathematical dependency structure; its eventual exposition length has
not been measured in a manuscript revision.

The non-distributive construction, minimal-algebra reductions, Morita
dimension estimate, structural covering theorem and finite-block
nilpotence argument remain necessary in the present full proof.
No claim of a proof without the structural cover, or historical novelty
for the extension construction, is made.

## Canonical implications

Claim 1 has a shorter route through both distributive branches. Record
the direct arbitrary-dimensional embedding as a reusable claim; it
preserves all Hom spaces, exact sequences and infinite dimensions for
the stated finite input. This is not subsumed by the two-layer transport
claim: the algebra and its modules can have arbitrary radical length,
and here the endomorphism algebra is preserved exactly.

The remaining full-proof simplification problem concerns the structural
input and common transport, not extension of finite embeddings.
