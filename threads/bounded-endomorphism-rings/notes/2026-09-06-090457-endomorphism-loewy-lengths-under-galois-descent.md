# Endomorphism Loewy lengths under Galois descent

Date: 2026-09-06T09:04:57+09:00
Agent: codex

## Theorem

Let A be a finite-dimensional k-algebra such that A/rad A is separable
over k. Then A is representation-finite if and only if the Loewy lengths
of End_A(Y) are bounded as Y ranges over indecomposable finite-dimensional
left A-modules. In particular this holds over every perfect field,
including finite fields and characteristic-zero fields, without requiring
A to be split.

Status: **proved/agent**. This proves the frozen Atlas FDA23-003 in the
stated scope. It extends the split-algebra Loewy-length consequence of
Claim 3. Claim 3's stronger assertion about individual radical elements
of every prescribed nilpotency index is not asserted in this larger scope.

## Proof

Choose a finite Galois splitting field L/k for A/rad A, of degree m, and
put B=L tensor_k A. The splitting and finite-type reflection arguments in
the [Galois descent note](../../auslander-reiten-smalo-book-problems/notes/2026-09-06-090317-composition-factors-and-galois-descent.md)
show that B is split and representation-infinite whenever A is
representation-infinite.

Assume A is representation-infinite. Bongartz's representation embedding

    H = P tensor_{L[t]} - : mod L[t] -> mod B

has P free of finite positive rank over L[t]. For every n>=1, put

    X_n = H(L[t]/(t^n)).

This is indecomposable, and the endomorphism x_n induced by multiplication
by t has nilpotency index exactly n. Indeed, tensoring with a nonzero free
right module is faithful on maps.

By [ARS Claim 5](../../auslander-reiten-smalo-book-problems/CLAIMS.md), its
restriction has the form R(X_n)=Y_n^{a_n}, with Y_n indecomposable and
1<=a_n<=m. Consequently x_n, considered simply as an A-endomorphism,
belongs to

    End_A(R(X_n)) = M_{a_n}(E_n),       E_n=End_A(Y_n).

The algebra E_n is local. Write J_n=rad E_n and let b_n be its Loewy
length, so J_n^{b_n}=0. The image of x_n in the semisimple quotient

    M_{a_n}(E_n/J_n)

is a nilpotent matrix over a division ring. Such a matrix has nilpotency
index at most a_n, by the strictly increasing kernel filtration of a
nilpotent linear operator on a division-ring vector space of dimension
a_n. Hence

    x_n^{a_n} in M_{a_n}(J_n).

The b_n-th power of that ideal is zero. Therefore x_n^{a_n b_n}=0, and the
exact nilpotency index gives

    n <= a_n b_n <= m b_n,
    Loewy(E_n) = b_n >= ceil(n/m).

Thus the endomorphism Loewy lengths are unbounded. The estimate need not
be optimal; it is enough to settle the boundedness question.

Conversely, representation-finite A has only finitely many indecomposable
isomorphism classes. Each endomorphism algebra is finite-dimensional and
has finite Loewy length, so their maximum gives a uniform bound.

## Scope, checks, and sources

The proof does not assume that a nilpotent matrix over a local algebra
already lies in the matrix radical. Passing first to its a_n-th power
avoids that unjustified step. Left and right regular Loewy lengths of a
finite-dimensional ring both equal its radical nilpotency length, so the
side of the regular endomorphism module in the Atlas does not change the
conclusion.

The only representation-theoretic source input is Klaus Bongartz,
*Representation embeddings and the second Brauer--Thrall conjecture*,
arXiv:1611.02017v5, source arxiv-source.tex lines 21--22, 54--66 and
754--769. The split scope, freeness, current version, and relevant
forward-citation search are recorded in the linked Galois descent note.
The Galois restriction lemma has a self-contained agent proof there.

The [finite verification](../../../results/auslander-reiten-smalo-book-problems/composition-factor-descent.md)
checks twelve Jordan-family restrictions from F_4 to F_2, their isotypic
multiplicities, endomorphism dimensions and radical dimensions. It is not
a census of nonsplit algebras or computational evidence for a universal
nilpotency bound.

The authoring agent checked the splitting-field assumption, exact
nilpotency after the tensor functor and restriction, the isotypic rather
than arbitrary direct-sum conclusion, the matrix radical formula, and the
division-ring nilpotency bound. No owner check is asserted. This is an
explicit consequence of a classical embedding and Galois descent; no
standalone publication-novelty claim is supported.

## Canonical implications

- FDA23-003 is proved/agent whenever A/rad A is separable, including all
  finite-dimensional algebras over perfect fields.
- The remaining boundary is an inseparable semisimple quotient over an
  imperfect field; the full Artin-algebra Loewy-length strengthening is
  likewise not claimed.
