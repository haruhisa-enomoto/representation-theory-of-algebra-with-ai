Date: 2026-09-09T09:19:34+09:00
Agent: Codex

# An extension criterion with nonscalar endpoints

Status: proved/agent; independently audited. Work with finite-
dimensional right modules over a finite-dimensional algebra A over an
algebraically closed field k of any characteristic. Equivalently use left
modules over A^op when writing action matrices.

Let U,V be indecomposable with Hom_A(U,V)=0. Put R=End_A(U), S=End_A(V),
E=Ext_A^1(V,U), and E_rad=(rad R)E+E(rad S). Suppose e_1,...,e_r have independent
images in E/E_rad. Then there is an exact faithful representation embedding
F:rep K_r -> mod A, where K_r has r arrows from its first to its second vertex,
with F(0,k)=U and F(k,0)=V. It multiplies a dimension vector (a,b) into the
composition length a length(V)+b length(U). It is full if and only if U,V
are mutually Hom-orthogonal bricks. For r>=2 it supplies an exact representation
embedding from finite-dimensional k[t]-modules and affine Jordan-parameter
families of length n(length U+length V) for every n>=1.

This is a reconstruction of Bongartz, *Representation embeddings and the
second Brauer-Thrall conjecture*, arXiv:1611.02017v5, section 3.3, Theorem 3,
local source `references/items/arxiv/1611.02017v5/source/arxiv-source.tex`,
lines 426-556. No assertion of a new existence theorem is made. The objective
of the surrounding program is the additional detection statement that the
remaining distributive minimal representation-infinite algebras supply U,V.
That statement is not proved by this conditional theorem.

## Construction

Use left representations of A^op for the following matrices and retain the
same module names. Let u(a),v(a) be their actions. Choose derivations
z_i:A^op -> Hom_k(V,U) representing e_i, so

z_i(ab)=u(a)z_i(b)+z_i(a)v(b).

For W=(X,Y;phi_1,...,phi_r), take F(W)=(U tensor Y) direct_sum (V tensor X),
with action

[ u(a) tensor id_Y    sum_i z_i(a) tensor phi_i ]
[        0                   v(a) tensor id_X  ].

The derivation equation proves multiplicativity. On a morphism (x,y):W->W'
put F(x,y)=diag(id_U tensor y,id_V tensor x). The identities
y phi_i=phi_i' x verify A-linearity. This gives a k-linear faithful functor
which is exact on underlying vector spaces. Its designated short exact
sequence is

0 -> U tensor Y -> F(W) -> V tensor X -> 0,

with Yoneda class sum_i e_i tensor phi_i. Tensor-matrix identifications for
Hom and Ext here follow from their additivity on finite direct sums; no
higher categorical realization theorem is required.

## Recovery modulo endpoint radicals

For any A-map h:F(W)->F(W'), the composite U tensor Y -> F(W') -> V tensor X'
is zero because Hom(U,V)=0. Therefore h preserves the designated submodule
and induces maps p on U tensor Y and s on V tensor X. Write

p in R tensor Hom(Y,Y'), s in S tensor Hom(X,X').

Since R,S are finite-dimensional local k-algebras with residue field k,
reduction modulo their radicals gives scalar matrices y and x, respectively.
The extension compatibility equation is

p_* (sum e_i tensor phi_i) = s^* (sum e_i tensor phi_i').

Modulo E_rad this becomes

sum_i bar(e_i) tensor (y phi_i-phi_i' x)=0.

Independence of the bar(e_i) gives a morphism (x,y):W->W'. Restrictions,
quotients and residue maps commute with composition, so for W=W' this
constructs a surjective unital algebra map

rho_W:End_A(F(W)) -> End_(K_r)(W).

It has the section F. If (rad R)^p=0 and (rad S)^q=0, its kernel has
nilpotence exponent at most p+q. Indeed a product of q kernel maps is zero
on the quotient V tensor X and therefore lands in the designated submodule.
A subsequent product of p kernel maps kills that submodule, as their
restricted maps have coefficients in rad R. This applies to products of
distinct kernel maps, so it proves nilpotence of the whole ideal.

If W is indecomposable, End(W) is local by Fitting. A finite-dimensional
algebra with a nilpotent ideal and local quotient is local: the ideal is
contained in its Jacobson radical, and invertibility lifts from the quotient.
Hence F(W) is indecomposable. If h is an isomorphism between F(W) and F(W'),
applying the same construction to h and its inverse produces inverse
Kronecker morphisms. Thus F reflects isomorphisms. This proves the
representation embedding assertion without calculating every matrix entry.

## Fullness and families

If F is full, the endomorphism rings and both Hom spaces of the images of
the two Kronecker simples agree with those of the simples. Thus End(U)=End(V)=k
and Hom(V,U)=0, in addition to the assumed Hom(U,V)=0. Conversely under those
conditions the induced diagonal maps of an arbitrary h are already scalar
matrices x,y satisfying the Kronecker identities. Subtract F(x,y). The
remaining map has zero restriction and quotient map, so factors through a
map V tensor X -> U tensor Y'. This vanishes by Hom(V,U)=0. Hence F is full.

For r>=2 compose mod k[t] -> rep K_2 -> rep K_r -> mod A. The first
functor sends (Z,T) to (Z,Z;id_Z,T); the second adds zero arrows.
The first functor is full exact and preserves/reflects
indecomposables and isomorphisms: its morphisms are exactly intertwiners of
T. The composite with F therefore has the asserted properties. For
T=J_n(lambda) its source endomorphism ring is k[t]/((t-lambda)^n), which is
local; distinct lambda give distinct isomorphism classes. The block action
matrices above are affine in lambda. The underlying dimension and hence
composition length is n(length U+length V) when A is basic; for arbitrary A
the composition-length formula follows from the exact sequence directly.
These lengths alone are not a no-gap proof.

## The source's bimodule radical

To match the source hypothesis exactly, set Lambda=R tensor S^op. The ideal
N=(rad R) tensor S^op + R tensor rad(S^op) is nilpotent: its two summand
ideals commute and N^(p+q-1)=0. Its quotient is k. Thus N=rad Lambda,
and the module radical of E is NE=(rad R)E+E(rad S)=E_rad.

## Source endpoints and test

The proof uses only derivations for extensions, additivity on finite direct
sums, local endomorphism rings of indecomposables, and nilpotent ideals. The
cited local proof branch can be checked directly and does not require the
full embedding theorem later in the paper, no-gap, BT II, multiplicative
bases, standardness, or covering theory. No characteristic restriction occurs.

The explicit test in
`threads/multiplicative-basis-conceptual-proof/notes/2026-09-09-084658-a-distributive-minimal-infinite-algebra-with-finitely-many-bricks.md`
has U=S_b and the specified V of length five with e->f=id. Its Hom(U,V) is
zero and E=k^2 with trivial endpoint-radical action, although End(V) is the
dual numbers. The construction here therefore applies and gives families of
length 6n. This test verifies the relevance of nonscalar endpoints; it is not
evidence for universal detection beyond that particular algebra.

Independent proof and source audit: [2026-09-09-091934-independent-audit-of-the-extension-criterion.md](2026-09-09-091934-independent-audit-of-the-extension-criterion.md).
