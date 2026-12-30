# Coding subspaces by pure essential submodules of injective modules

Date: 2026-12-22T14:56:48+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Suppose R is a simple locally finite-dimensional k-algebra
of countably infinite dimension whose left injective envelope
U is superdecomposable and isomorphic to each of its nonzero
summands. Put L=Z(R), the center field. Use the
[independent sequences in Q](2026-12-22-145606-independent-sequences-in-a-maximal-ring-of-quotients.md),
where Q=Q_l(R) and U={}_R Q.

## Statement

The category of vector spaces V over L with a given countable
list of subspaces V_i, maps preserving all of them, admits
a fully faithful L-linear functor

    (V,(V_i)) ↦ X(V,(V_i)) ⊆ Q⊗_L V

to R-Mod taking sequences exact both on the spaces and on
each named subspace to pure exact sequences. It preserves
direct sums and filtered colimits. Each inclusion displayed
above is pure, and R⊗_L V is contained in X. Thus X belongs
to Def U. Both the ordinary injective envelope and the
pure-injective envelope of X are the injective envelope of
R⊗_L V. The k-dimension of X for V≠0 is between

    max(ℵ₀,dimₖ V)    and    max(ℵ₀,|k|,dimₖ V).

When R is von Neumann regular one can attain the lower
bound by using S of countable dimension in the coordinate
lemma. The formula below for X uses only countably many
further generators on the left of the tensor sign.

One fixed choice of the construction gives for all these X
natural pure exact sequences

    0 → C⊗_L V → X → ⊕_i C_i⊗_L V_i → 0,                     (1)

with nonzero C,C_i independent of V and its subspaces.

The construction uses the idea of prescribing which
endomorphisms preserve a submodule of a larger module.
The linear tests forcing ordinary maps to be scalar on
the first coordinate are given explicitly below.

## The common coordinates

There is a countable set ℰ of nonzero idempotents of R,
closed under nonzero complements, which generates R as a
k-algebra. Indeed choose a nontrivial idempotent e. To see
existence, every nonzero left ideal contains a nonzero
idempotent, and R is not a division ring since U has no
indecomposable summand. Each off-diagonal element for e is
a difference of idempotents by adding e. Every diagonal
element is a sum of products of off-diagonal ones, by
fullness of both e and 1−e. Use a countable basis.

The centralizer of R in Q is L. Indeed for any q commuting
with R the essential left ideal of r satisfying rq∈R is
two-sided, hence R, and q∈L. Conversely each element of L
is central even in Q by testing on an essential left ideal
of R on which the other factor has products in R.

Choose S and the z variables of the independent sequence
lemma. Use variables z_{e,j} for e∈ℰ and j≥1, and w_i for
the named subspaces, all with distinct indices.

Take left R-submodules of Q given by

    C = S + Σ_{e,j} S z_{e,j} e,        C_i = (S+S w_i)/S.

They are stable under L and the C_i are nonzero by the
coordinate lemma. Put

    X = C⊗_L V + Σ_i (S w_i)⊗_L V_i        ⊆ Q⊗_L V.

The sum of the indicated cyclic S-submodules for distinct
variables is direct modulo S in the sense of (1) of the
coordinate lemma. Hence the displayed formula gives (1),
by tensoring over the field. It also proves the dimension
bounds and preservation of direct sums and filtered colimits.
Taking bases, an element w_i⊗v lies in X exactly when v∈V_i.

## Ordinary homomorphisms

Let f:X(V,(V_i))→X(W,(W_i)) be an arbitrary R-linear map.
For v∈V set q=f(1⊗v) in Q⊗_L W. For every a∈Q with
a⊗v in the source one has

    f(a⊗v)=a q.

Test on the essential left ideal of r∈R with ra∈R and
use nonsingularity of Q⊗_L W. On the right, multiplication
by a acts on Q in the first factor.

Take a coordinate q₀∈Q of q in a basis of W. It is a finite
sum with coefficients from S and the chosen variables as
in the formula for X. For e∈ℰ pick j such that z=z_{e,j}
does not occur in this expression. Since ze⊗v is in the
source, ze q₀ has another expression of the indicated kind,
using the variables from the target. In it any term involving
z ends in e. Multiply the equality on the right by 1−e.
We obtain

    z e q₀ (1−e) = an expression not involving z.

This is a polynomial identity in the chosen variables at
their specified values, with coefficients in S. Change
just one sufficiently late coordinate of z by 1. Subtraction
gives u_n e q₀(1−e)=0, hence e q₀(1−e)=0 by the left
inverse of u_n. Using the complement too gives commutation
with e. Thus q₀∈L.

It follows that f(1⊗v)=1⊗g(v) for an L-linear map g:V→W.
On each pure tensor in the generating formula for X we now
have f(a⊗v)=a⊗g(v). The test with w_i gives g(V_i)⊆W_i.
Conversely every such g induces the required map, proving
full faithfulness.

## Purity and envelopes

Every left S-submodule of Q⊗_L V is pure in it over R.
Indeed if My=b is solvable there with constants in the
submodule, Db is a solution in the submodule by MDM=M.
This gives purity of C⊗_L V and X there, hence also purity
in (1). The formula (1) gives exactness for pointwise exact
sequences by the two outside terms. The first map for such
a sequence is pure since it embeds into the larger spaces
by a split map on the V coordinate and the sources are pure
in those larger spaces. Also Q⊗_L V is a direct sum of
copies of U, so X∈Def U.

Finally R⊗_L V is essential in Q⊗_L V by essentiality in
each summand. Embed the latter in the injective envelope of
the former. This inclusion is pure, since finite subsums
are injective and every finite system uses only finitely
many coordinates of constants. The envelope is therefore
a pure-injective extension of X and is minimal even for
ordinary embeddings by essentiality. This proves the two
envelope assertions.
