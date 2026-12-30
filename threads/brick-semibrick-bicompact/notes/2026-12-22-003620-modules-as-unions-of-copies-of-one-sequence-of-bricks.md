# Modules as unions of copies of one sequence of bricks

Date: 2026-12-22T00:36:20+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be finite-dimensional and E-finite over an algebraically closed
field k. Let (t,f) be any torsion pair in finite left modules with t
not functorially finite. Use the [core](../../large-torsion-fibers/LEDGER.md)

    D(t) = {M∈Mod A : Hom(t,M)=0=Hom(M,f)}.

There is a single sequence U₁,U₂,… of finite bricks such that
**all modules over the free associative algebra on countably many
generators** embed fully faithfully and exactly in D(t) as unions
of copies of these Uᵢ. The functor preserves arbitrary colimits,
sends every short exact sequence to a pure one and has the following
size formula for X≠0,

    dimₖ Φ(X) = max(ℵ₀, dimₖ X).

It restricts to the same type of embedding for every countably
generated k-algebra by taking a quotient of the free algebra.
In particular it works for all modules over every finite-dimensional
k-algebra. The image is closed under kernels and cokernels in Mod A.
No assertion of closure under arbitrary ambient extensions is
needed for this statement.

The same conclusions hold over any field k for a **split** E-finite
algebra, i.e. each simple module has endomorphism ring k. The
proof uses [branching of negative labels](2026-12-22-003426-branching-of-relative-simples-at-every-infinite-torsion-cut.md)
and [Claim 109 on evaluation](2026-12-20-050045-joint-injectivity-from-variation-of-an-extension.md).
The earlier [Kronecker construction at maximal classes](../../lpac-implications/notes/2026-11-21-184155-independent-audit-of-single-generation.md)
uses two infinite ends and extension classes. Here the pair is
arbitrary and the operators are read directly from a single
system of finite modules.

## The inclusions

Choose Uᵢ as in the branching theorem, strictly increasing in
dimension with hom(Uᵢ,Uᵢ₊₁)≥2. Each Uᵢ is negative, meaning it
belongs to f and all proper quotients belong to t. Write ℱ=t^⊥
in Mod A. The only input on evaluation is

    Uᵢ ⊗ₖ Hom(Uᵢ,Y) → Y is injective for every Y∈ℱ.           (1)

Indeed nonzero maps are monic. For algebraically closed k apply
Claim 109 first on finite submodules of Y. These suffice since
every relation uses finitely many images. For split A extend to
an algebraic closure K. By [Claim 10](../CLAIMS.md#10-endolength-and-scalar-extension)
E-finiteness persists and Uᵢ has scalar endomorphisms. Here is why
the monomorphism property persists for finite Y. If a nonzero
map over K has nonzero kernel, take a brick submodule of the image over K that is also its quotient,
by using the image of an endomorphism of least positive rank.
It descends to k by Claim 10. Write it B_K. Then B embeds over K
in Y_K, and B_K is a quotient of (Uᵢ)_K of smaller dimension.

As an A-module Y_K is a direct sum of copies of Y, so restriction
of B_K belongs to ℱ and B∈f. There is a nonzero map Uᵢ→B by finite Hom
base change applied to the epimorphism over K. This is already
impossible by dimension. Thus all nonzero maps over K are monic,
and (1) descends. The same argument uses only descent of the brick,
not of any specified embedding or quotient map.

Fix independent maps aᵢ,bᵢ:Uᵢ→Uᵢ₊₁. For a k-space V with any
sequence of operators Tᵢ define

    M(V,T) = colim ( Uᵢ⊗V  --aᵢ⊗1 + bᵢ⊗Tᵢ→  Uᵢ₊₁⊗V ).       (2)

Each arrow is monic by (1). This gives the size formula. It also
gives modules in ℱ by finite presentation of the tests. There is
no map to a fixed F∈f because Hom(Uᵢ,F)=0 as soon as |Uᵢ|>|F|.
Thus (2) lies in D(t).

## Recovering morphisms

The 2^{j−i} word maps Uᵢ→Uⱼ using a or b at every step
are linearly independent. Their joint evaluation is monic by
iterating the monic rows (aᵣ,bᵣ). In (2) the coefficient of
the all-a word is the identity. The coefficient of the word
with just one b at position r is Tᵣ.

For an arbitrary A-map g:M(V,T)→M(W,S), fix v∈V and any i.
For all sufficiently large j≥i the image of Uᵢ⊗v lies in
Uⱼ⊗W. In the target module the latter subspace is the
evaluation on Uⱼ of the canonical copy of W in
Hom(Uⱼ,M(W,S)). By (1) every element of that Hom space can
be used as an independent coefficient after choosing a basis
extending a basis of W.

Expand g on Uᵢ⊗v through level j. In the tensor product

    Hom(Uᵢ,Uⱼ) ⊗ Hom(Uⱼ,M(W,S))

it is the sum of the word maps times the restrictions of g
to Uⱼ with the corresponding coefficient vectors of v. This
tensor is unique, since composition is injective by applying
Hom(Uᵢ,−) to (1). It belongs to Hom(Uᵢ,Uⱼ)⊗W by the choice
of j. Independence of words shows that each of its coefficients
belongs to W. In particular the all-a word gives

    g|_{Uⱼ⊗v} = 1⊗wⱼ(v)       for every sufficiently large j.    (3)

Here the right side denotes u↦u⊗wⱼ(v) at level j. The one-b
word at j in the passage to j+1 gives the same type of expression
on Uⱼ₊₁⊗Tⱼv. Comparing the two evaluations at j+1 gives

    wⱼ₊₁(v)=wⱼ(v),       wⱼ₊₁(Tⱼv)=Sⱼ wⱼ(v),                  (4)

where the second coefficient is the actual one at that level,
without yet asserting its eventual value. By using a common
threshold for any finite list of vectors we obtain a linear
map w:V→W from the eventual values in (3).

List the free generators as x₁,x₂,… and choose a sequence
r(j) of positive integers containing each value infinitely often.
Take Tⱼ and Sⱼ to be the actions of x_{r(j)} on the respective
modules. For each fixed v and each fixed generator x, apply
(4) arbitrarily late with x_{r(j)}=x. Both v and xv are fixed
vectors, so w(xv)=xw(v). The map induced by 1⊗w
is g. In fact whenever the restriction to Uⱼ⊗u lands in Uⱼ⊗W
and is given by some w′∈W, the expansion at j+1 and uniqueness
of its all-a coefficient force the restriction to Uⱼ₊₁⊗u to be
given by the same w′. Thus w′=w(u). Take any i and v, and choose
j as in the argument for (3). All coefficients of that expansion
land in W and are therefore the values of w on the corresponding
vectors. The two maps agree on Uᵢ⊗v, proving fullness.
Faithfulness follows
from the monic stage inclusions. This argument allows the stage
threshold to depend on v, including for arbitrarily large V.

At a fixed stage the underlying functor is tensor over k. The
construction preserves colimits because tensor and colimits do.
Any short exact sequence is split as an A-sequence at each fixed
stage by vector-space splitting. Its filtered colimit is pure
exact, i.e. exact after applying Hom(C,−) for every finite C.
The image assertions follow from fullness, exactness and
preservation of sums.

## A semibrick of the largest possible countable size

For V=k in (2), allow an arbitrary scalar sequence λ. The
result H_λ has scalar endomorphisms, and Hom(H_λ,H_μ) is zero
unless λ and μ agree eventually, in which case it has dimension
one and every nonzero map is invertible. Indeed (3)–(4) force
a scalar intertwining the two sequences eventually and (3)
determines the map. Eventual agreement identifies the tails.

There are κ=|k|^{ℵ₀} distinct such tail classes by repeating
every position of a given sequence infinitely often. This is
also the upper bound on the number of isoclasses of countably
dimensional modules by counting action matrices. Thus the
core contains a semibrick of κ countably infinite-dimensional
scalar bricks, with every member a union of the **same**
finite bricks. Every quotient by a nonzero submodule belongs
to Gen(t) since it is a union of images of the stages after
the first nonzero intersection. No simplicity assertion in
an ambient tilted heart is needed.

By using an additional repeated scalar coordinate to distinguish
families, there are κ copies of the whole embedding in (2)
pairwise Hom-orthogonal on their objects. The construction can
be restricted throughout to any one minimal set of labels in
the branching theorem.
