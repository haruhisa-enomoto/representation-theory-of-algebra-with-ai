# Weak order gives Peckness for type A and separated paths

Date: 2026-12-31T18:25:15+09:00

Agent: Codex /root/fac (constructing agent)
Status: proved/agent, without independent audit or owner check.

## Theorem

Over an algebraically closed field the following lattices of quotient-closed
additive subcategories of finite-dimensional right modules are Peck.

1. All path algebras of disjoint unions of Dynkin quivers of type A,
   with arbitrary orientations.
2. All radical-square-zero algebras whose full separated graph is a
   disjoint union of paths, allowing isolated vertices.

The argument for (1) gives a comparison with right weak order for every
Dynkin type. The Sperner input used here has type A scope.

## Weak order inside sorting order

Use Oppermann–Reiten–Thomas, *Quotient closed subcategories of quiver
representations*, Theorem 2.1, DOI `10.1112/S0010437X14007623`, in the
[sink-first conventions of Q4, Section 2](../../result-audit/notes/2026-07-11-1415-q4-hereditary-schubert-audit.md).
For a Dynkin quiver, the class \(C_w\) indexed by a Weyl group element \(w\)
omits exactly the indecomposables in the lexicographically first reduced
support of \(w\) in the infinite repetitions of the sink-first Coxeter
word. In particular the first occurrences are the projectives with the
respective labels, and \(|C_w|=|\operatorname{ind} A|-\ell(w)\).

Suppose \(x\le_R y\) in right weak order, i.e. \(y=xz\) length-additively.
Scan the word simultaneously for the two remainders, deleting a left
descent from a remainder whenever possible. This selects precisely the
lexicographically first reduced supports, since any reduced suffix may
be placed later in the infinite word. The weak comparison persists.
A left descent of \(x\) is one of \(y\), and removing both preserves the
factorization. For a left descent \(s\) of \(y\) alone the exchange condition
deletes one letter from a concatenated reduced expression for \(xz\)
to express \(sy\). It cannot delete in \(x\), since cancelling \(z\) would
shorten \(sx\). Thus \(x\le_R sy\). The remaining case changes neither
element. Consequently every position selected for \(x\) is selected for
\(y\), so \(C_y\subseteq C_x\).

An order extension on the same elements and levels preserves strong
Sperner because any family without a long chain in the larger relation
has none in the smaller. Rank reversal also preserves Peckness.
For type \(A_{m-1}\) use Gaetz and Gao,
[A combinatorial sl2-action and the Sperner property for the weak order](https://arxiv.org/abs/1811.05501v2),
`arxiv-v2.tex` lines 98–122, in particular `thm:main-theorem`. Their
order is right weak order on \(S_m\) and is Peck. This proves (1) on
connected components. We explain products below.

## Removing the sink simples

Take a basic representative \(A=kQ/\operatorname{rad}(kQ)^2\), and let
\(B\) be the path algebra of the separated quiver with arrows
\(i^+\to j^-\) for \(i\to j\) in \(Q\). Isolated copies are retained.
By [the separated-quiver argument, Sections 1–3](../../result-audit/notes/2026-07-11-1354-q1-radical-square-zero-audit.md),
\(L_Q(A)\) identifies, preserving inclusion, with the slice of \(L_Q(B)\)
containing all minus simples. Indeed the nonsimple indecomposables have
the same generation test on the two sides, the original simples correspond
to plus simples, and the minus simples are independent free choices.
Adjoining the entire fixed set of minus simples shifts the rank by its
cardinality.

Write \(J\) for the minus vertices. They are sinks and pairwise nonadjacent,
so the sink-first word for \(B\) can begin with the commuting reflections
in \(J\). In the sorting description the slice requires every position in
this initial block to be omitted from the sorting support. Equivalently,
\(w\) has no left descent in \(J\). This yields exactly the minimal
representatives for left cosets \(W_J\backslash W\), ordered at least
by right weak order after reversing the slice. The rank on this weak
order is length. In particular its reversal agrees with the module rank
up to the fixed shift already accounted for above.

In a symmetric group these representatives form the right weak interval
\([e,w_Jw_0]_R\), with \(w_J,w_0\) the two longest elements. In fact the
permitted permutations shuffle increasing blocks of consecutive values.
Any permitted permutation can be moved to the one with the blocks in
reverse order by adjacent increasing swaps between blocks. Conversely
no right weak prefix of that maximum can reverse a pair of values in
the same block, since each increasing swap adds just one inverted value
pair. The maximum avoids 132, since the first two entries of any
hypothetical 132 triple would have to lie in the same increasing block,
but a later entry is either larger than both or smaller than both.

Apply Gaetz and Tung,
[The Sperner property for 132-avoiding intervals in the weak order](https://arxiv.org/abs/2006.16359v2),
`main.tex` lines 94–116, 154 and 277–283, especially `thm:sl2` and
`cor:sperner`. Their interval is in right weak order and the lowering
operator \(F\) is supported on its covers. Its \(\mathfrak{sl}_2\) action
has weight \(2i-r\) at rank \(i\) for maximum rank \(r\), giving rank
symmetry and unimodality as well as strong Sperner.

## Products

The Gaetz–Tung action includes the full symmetric group by taking \(w_0\).
For a product, tensor the actions, using the sum of the lowering operators.
The weights remain \(2i-r\) for total rank \(i\) and total maximum \(r\),
and lowering still uses only covers. Finite-dimensional
\(\mathfrak{sl}_2(\mathbb C)\) theory gives symmetry and injectivity
downwards above the middle. In the actual basis of poset elements, a
nonzero maximal minor gives a matching in the support. Below the middle
the lowering map is surjective, giving the opposite saturation by the
same argument. Concatenating these matchings partitions the product
into chains meeting a middle rank, hence gives Sperner. One can tensor
also with a chain of any length \(p\) (the usual \(p\)-dimensional
irreducible action). A family containing no chain of size \(p+1\)
becomes an antichain there by assigning the reversed longest-chain
length ending at each element of the family. The largest product rank
is the sum of the \(p\) largest original rank sizes by symmetry and
unimodality. This proves strong Sperner, completing both assertions.
