# Varying an infinite simple with its finite submodules fixed

Date: 2026-12-22T01:20:45+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be E-finite over a field k. Put κ=|k|^{ℵ₀} and let d
be the least common multiple of the endomorphism dimensions
of the ordinary simples. Choose a torsion pair (t,f) in
finite modules and write 𝒯=Gen t and ℱ=t^⊥ in Mod A.
Use [the finite Hom tests](2026-12-22-011906-finite-hom-tests-and-pure-extensions-between-infinite-simples.md)
on the infinite almost torsion modules H, namely the ones
with H[1] simple in the large HRS heart. These form a semibrick.
Write s_H for the finite modules with zero Hom into H and b_H
for those with finite-dimensional Hom into H.

## The alternatives

Partition the infinite almost torsion modules by their
finite submodule types, i.e. by s_H. Each part has exactly
one of the following forms.

* One isomorphism class H. Some finite module has positive
  finite Hom dimension into H. The endomorphism dimension of
  H divides d and its pure self-extension group is zero.
* Exactly κ isomorphism classes. Every nonzero Hom from
  a finite module into any member is infinite-dimensional.
  Into each member one can simultaneously embed countably
  many copies of any countable list of its finite submodules.
  The pure and ordinary first extension spaces between any
  two members, **including self-pairs**, have dimension κ.
  There are κ members of endomorphism dimension dividing d.

Every inclusion-maximal s_H gives the second case. In particular
if the set is nonempty then the second case occurs. By the
[existence and count theorem](2026-12-22-005414-infinite-simple-objects-at-every-non-functorially-finite-pair.md)
this means precisely t is not functorially finite. We do not
assert that the singleton case occurs for an E-finite algebra.

The finite Hom tests already prove the assertion in the
presence of a positive finite Hom dimension. They also give
the extension dimensions and show that no two different
members in one part can have even one positive finite test.
For a maximal s_H the existence theorem gives distinct
sources with nonzero pure extensions by H, and these sources
must have annihilator containing s_H by the order test. Thus
this part is not a singleton.

Suppose now that s=s_H=b_H. To see the simultaneous embedding
assertion, given finite B⊆H nonzero choose finite Y⊆H
containing B with Y/N∈t for every nonzero N⊆B, as in the
finite Hom tests. All nonzero maps Y→H are injective on B.
Their space is infinite-dimensional. Given a previously used
finite-dimensional subspace in H, compose with a k-linear
projection onto that subspace. A nonzero map in the kernel
gives a new copy of B disjoint from it. Repeat countably.

We will construct κ types with precisely the same finite
submodules as H. This is stronger than detecting H by a
family of sources for pure extensions. We also record the
finite tests needed to vary several copies at once.

## Two finite enlargement tests

Take 0≠B⊆H finite and a finite list of nonzero modules Q in
t. There is a finite X⊆H containing B such that

1. X/N∈t for all nonzero N⊆B.
2. For every extension of any listed Q by B, its pushout to
   X either splits or has middle term in t.

Here X may also contain any prescribed finite part of H.
For the second test consider the linear map
Ext¹(Q,B)→Ext¹(Q,H). Its kernel dies at a finite stage
since the domain is finite-dimensional and Q is finitely
presented with finite relations at the next step too.
Equivalently choose splittings of finitely many pushed-out
basis classes and include the finite data they use.

For a class outside the kernel, push it to H. The middle
term E belongs to 𝒯. Otherwise the torsion-free quotient
of E receives a nonzero map from H, necessarily monic by
the proper quotient test. Its quotient by H lies in ℱ
by almost torsion and is a quotient of Q, hence zero.
This would split the extension. Consequently we can put
the original finite middle term inside a finite t-submodule
of E, whose intersection with H gives a finite X′⊇B
with middle term in t after pushout to X′. The same fixed X′
works on an open neighborhood of the class in Ext¹(Q,B).
Indeed represent classes by a linear section to off-diagonal
blocks on B⊕Q, using the cocycle presentation of extensions.
After pushout these blocks are composed with B→X′.
Vanishing of Hom from the resulting middle module to one
finite cogenerator tests membership in a compact torsion
class inside t containing the given middle term. It is an
open rank condition, by functorial finiteness of compact
torsion classes. Use a finite subcover of the complement of
the kernel, with its Noetherian subspace topology.

There are finitely many X′ so obtained. Use simultaneous
enlargement inside H, as in the finite Hom tests, to include
all these X′ with X/X′∈t, also imposing 1 and the kernel
conditions. An extension with middle term in t then keeps
that property, since its pushout enlarges that term by X/X′.
This proves the tests.

### Several copies when End(H)=k

In the scalar case we can impose the following simultaneously,
for **all** positive integers m.

* If z∈B^m has k-linearly independent coordinates in B, then
  X^m/Az∈t.
* Every extension of a listed Q by B^m, on pushing out to X^m,
  has a t-submodule of the middle term surjecting onto Q.

For the first assertion H^m/Az belongs to 𝒯. The map
(Az)[1]→H^m[1] in the heart is epic. Otherwise a nonzero
linear combination of the projections onto H[1] would kill it,
which is excluded by independence. The heart cokernel is the
shift of the torsion-free quotient of H^m/Az. Thus choose a
finite t-submodule of H^m/Az containing B^m/Az, and take
its preimage Y⊆H^m. Its projections lie in some X′⊆H
finite with B⊆X′ and X′/B∈t, by enlargement. Since Y
contains B^m, the quotient (X′)^m/Y is in t. Thus
(X′)^m/Az∈t. This condition is open in z by testing maps
(X′)^m→J killing z for one finite cogenerator J as before.
Use finite subcovers and a common enlargement with torsion
quotients. Only m≤dim B occurs.

For the second assertion first take tuples of classes whose
images in Ext¹(Q,H) are linearly independent. The map
Q→H^m[1] in the heart is epic by the same simple-quotient
test and the identification with ordinary Ext¹. This means
the middle term in Mod A is in 𝒯, by the cohomology of the
extension triangle. As above choose a finite t-submodule in
it containing the original middle term. Its intersection with
H^m contains B^m. Enlarge the projections of this intersection
to one X′ with X′/B∈t. This puts the pushout middle term in
t, by the same quotient argument as for Y. Again take finite
subcovers on the independence locus. Only m≤dim Ext¹(Q,B)
is needed. Kill the kernel at a finite stage as before. Any
tuple, of arbitrary size, can be reduced by a scalar change
of coordinates to independent image classes followed by
kernel classes. After pushout it is the extension on the
independent coordinates plus a direct summand of the kernel
module on the remaining coordinates. In particular the middle
term has a t-submodule surjecting onto Q, also in the entirely
split case. All the simultaneous requirements involve just
finitely many enlargements with torsion quotients.

## Interpolating with bricks

Return to arbitrary k and s=s_H=b_H. For any finite
0≠Y⊆H there is a finite brick W⊆H into which Y embeds
(possibly by a different embedding), with the properties

    W∈s^⊥,    all proper quotients of W belong to s,
    Hom(W,Z) ⊗_{End(W)} W → Z   monic for every Z∈s^⊥.          (1)

In fact enlarge Y in H to V with V/N∈t for every nonzero
N⊆Y. The torsion class generated by V is outside s. Take
the first cover leaving the subclasses of s along a finite
chain of functorially finite covers from zero to this class.
By the [cover construction](2026-12-22-004535-alternating-chains-and-infinite-semibricks-over-arbitrary-fields.md)
its label W satisfies (1). It receives a nonzero map V→W
since it belongs to the torsion class generated by V.
That map is monic on Y by the choice of V. Also W maps
nontrivially to H by W∉s and hence embeds by (1).

Start with any such W₁. Enumerate the positive labels at t,
i.e. the finite nonzero Q∈t with all proper submodules in f.
They are bricks so there are at most countably many. Every
nonzero module of 𝒯 contains one, by taking a smallest
nonzero t-submodule inside a finite one. At stage i choose
X_i⊇W_i by tests 1 and 2 with the first i of these labels
(or all if fewer). Since s=b_H, there is a subspace of
Hom(X_i,H) of finite dimension greater than d². Include the
sum of its images together with the i-th term of a fixed
finite-submodule exhaustion of H in a finite Y_i⊆H.
Embed Y_i into W_{i+1} by (1). This gives a space L_i of
arrows W_i→W_{i+1} by restricting to W_i and composing with
that embedding. Its dimension is unchanged since X_i/W_i∈t.
All its arrows extend to X_i. They can be chosen in any
prescribed finite number of independent directions by
increasing the dimension at this step.

## The unions

Choose any nonzero arrow u_i∈L_i at each step. They are monic
by (1). Their union G belongs to s^⊥, and the finite
submodules of G and H coincide up to isomorphism by the
construction with the Y_i. In particular G is infinite.
Every proper quotient belongs to 𝒯. Indeed for a nonzero
element z killed by the quotient, at every sufficiently late
stage the image of W_i in that quotient is contained in the
image of X_i/Az∈t, using the extension of u_i to X_i.

For the second almost torsion condition suppose G⊆Z∈ℱ
and Z/G contains a nonzero t-submodule. Pick one of the
positive labels Q there. The extension of Q by G obtained
in Z comes by pushout from some W_i, since Q is finite.
Choose i large enough to include Q in the tests. By test 2
and the factorization through X_i, the extension by G has a
t-submodule surjecting onto Q. Indeed a splitting stays split,
and the image of a torsion middle term still surjects onto Q.
This contradicts Z∈ℱ. Thus G is almost torsion.

Finally the [tail description of maps](2026-12-22-004535-alternating-chains-and-infinite-semibricks-over-arbitrary-fields.md)
uses only the monic joint evaluations (1) and monicity of
nonzero maps of the unions. The latter holds by simplicity
of the shifts. Thus every map of unions is given on a tail
by endomorphisms of the W_i intertwining the chosen arrows.
The same proof bounds endomorphism dimensions by divisors of
d. Choosing representatives of different double orbits in
L_i and coding sequences up to eventual equality gives κ
pairwise nonisomorphic unions. The orbit span bound is d².
This completes the alternatives.

For split A one can now start again with a scalar H in any
part of size κ, using the matrix tests for X_i. The W_i are
scalar by Claim 10 in that case. This version retains
control of all finite sums, not only of individual unions.
