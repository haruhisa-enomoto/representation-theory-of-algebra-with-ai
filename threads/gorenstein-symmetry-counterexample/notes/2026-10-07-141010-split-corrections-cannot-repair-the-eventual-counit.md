# Split corrections cannot repair the eventual counit

Date: 2026-10-07T14:10:10+09:00
Agent: /root
Status: proved/agent

The intrinsic condition in [claim 11's evidence](2026-10-07-120744-intrinsic-counit-obstruction-for-all-auxiliary-realizations.md)
is inherited by direct summands of a derived bimodule. Consequently,
adding a separate correction complex cannot repair a complex that fails
this condition. This does not decide the condition for the source's
selection complex: its forward selection formula does not determine its
right adjoint.

## Statement

Let B be a finite-dimensional algebra of finite global dimension, and let
Q be a bounded complex of finite B-bimodules. All tensors below are
derived over B. Set

```text
Q^R = RHom_(left B)(Q,B),
epsilon_Q : Q tensor Q^R -> B.
```

Say that Q satisfies the eventual counit condition when

```text
Q^a tensor epsilon_Q : Q^(a+1) tensor Q^R -> Q^a       (1)
```

is an isomorphism for some a>=0. If Q=P direct_sum J in the derived
category of bimodules and Q satisfies (1), then P and J each satisfy
the same condition, possibly at larger exponents. Tensor-nilpotent
summands are allowed; they satisfy it trivially after their nilpotence
exponent.

## The right-module interpretation

Put K=K^b(proj-B), with right modules, and write

```text
Psi = - tensor Q,        L = - tensor Q^R.
```

Left perfection of Q gives the adjunction L dashv Psi. Its counit on a
right complex X is X tensor epsilon_Q. Under

```text
Hom_K(Psi U, Psi V) = Hom_K(L Psi U,V),
```

the map on Hom induced by Psi is precomposition with this counit at U.
Thus (1) is equivalent to

```text
Hom_K(Psi^a X,Y) -> Hom_K(Psi^(a+1) X,Psi Y)          (2)
```

being an isomorphism for all X,Y in K. For the converse, use Yoneda with
X=B: the counit on Psi^a B is an isomorphism of right complexes, hence
also an isomorphism of bimodule complexes. This proves the interpretation
directly for derived Q. For an ordinary bimodule it is also the
equivalence (3)--(4) in Minamoto--Yamaura, arXiv:1812.03746v2,
proposition `isomorphisms proposition` (local source lines 2910--2932).

## A categorical summand lemma

More generally, let K be a Hom-finite, idempotent-complete triangulated
category with a finite classical generator G. Suppose an exact functor
Psi=P_0 direct_sum J_0 satisfies (2). Then P_0 also satisfies (2) with
Psi replaced by P_0 and with some uniform exponent b. The same holds
for J_0.

Set T=thick(Psi^a G). For every Z in T and every Y in K, the natural map

```text
Hom_K(Z,Y) -> Hom_K(Psi Z,Psi Y)                      (3)
```

is an isomorphism. Indeed this holds for Psi^a G and all shifts of Y
by (2), and the set of eligible first arguments is thick. Also
Psi(T) is contained in T, since Psi G belongs to thick(G). Thus Psi
restricts to a fully faithful exact endofunctor of T.

If T=0, then Psi^a=0 and P_0^a=0, which proves the result. Otherwise
write T as a finite orthogonal direct sum of connected blocks

```text
T = T_1 direct_sum ... direct_sum T_c.                (4)
```

For completeness, such a decomposition is obtained by decomposing the
finite generator Psi^a G into indecomposables. Join two summands when
there is a nonzero Hom in some shift, in either direction, and take
thick closures of the connected components of this finite graph.
Different closures are orthogonal in every degree; their direct sum
is thick and equals T. A natural idempotent of the identity on any
T_i is either zero or the identity: on each indecomposable generator
it has those two possibilities, and every graph edge forces agreement.

For Z in T, the canonical projection of Psi Z onto P_0 Z lifts uniquely
along full faithfulness to an idempotent p_Z of Z. These lifted
idempotents are natural and commute with shifts. Therefore on each
block T_i, either

```text
P_0|_(T_i) = Psi|_(T_i),   J_0|_(T_i)=0,              (5)
```

or the reverse. Call the blocks of type (5) selected.

The functor Psi sends each T_i into one T_f(i). Indeed, it sends each
indecomposable generator to a nonzero indecomposable, by full
faithfulness; nonzero shifted Hom along graph edges remains nonzero.
Hence all those images lie in one block of (4). This defines a function
f on a set of c elements.

For any X in K, P_0^a X is a direct summand of Psi^a X and belongs to
T. A nonzero component of P_0^c(P_0^a X) has followed c consecutive
selected blocks under f. Among its c+1 visited blocks a repetition has
occurred. Every block in the resulting cycle is selected, so the final
block and every subsequent block are selected too. It follows, with
b=a+c, that

```text
Z=P_0^b X belongs to T,       J_0 Z=0.                (6)
```

Apply (3) to this Z and arbitrary Y. Because Psi acts diagonally on
maps between its summands, (3) has the form

```text
Hom_K(Z,Y) -> Hom_K(P_0 Z,P_0 Y) direct_sum Hom_K(P_0 Z,J_0 Y),
                h |-> (P_0 h,0).
```

It is an isomorphism. Thus its second target summand is zero and its
first component is an isomorphism. This is precisely the desired
version of (2) for P_0 at exponent b. Interchanging the two functors
proves the assertion for J_0. Applying the right-module interpretation
proves the bimodule statement.

## What a correction invisible to the selection modules can do

In the source's three-vertex construction, let T_0 be a bounded complex
of right projectives in the thick subcategory generated by the two
localization cones. Then

```text
T_0 tensor_B M(Y)=0
```

for every encoded group-algebra module Y: the two inverted arrows act
as identities on M(Y). For any bounded finite left B-complex N, the
bimodule complex J=N tensor_k T_0 consequently annihilates all these
encoded modules. Replacing a selection lift P by P direct_sum J leaves
its forward action on them unchanged, including the iterates, since P
preserves their thick closure.

The right adjoint does change. Explicitly,

```text
J^R = D T_0 tensor_k RHom_B(N,B),
RHom_B(J,V) = D T_0 tensor_k RHom_B(N,V).
```

Thus the forward selection data do not identify the adjoint, and the
raw selection adjoint calculation alone cannot decide the lift. But
the theorem above shows that such a split correction cannot turn a
failing P into a complex satisfying (1). A successful repair of a
known failure must change its extension or differential data, not
merely adjoin an extra summand.

## Canonical implications

Add the direct-summand inheritance theorem as a reusable intrinsic
test. Keep the source lift undecided: no failure of its actual counit
has been established here. Its adjoint, including contributions from
the localization cones, remains the relevant construction problem.
This argument produced no algebra-engine computation or data file.
