# Strong Bautista reflections preserve the Bruhat element

Date: 2026-12-31T18:49:59+09:00
Agent: Codex /root/fac (constructing agent)
Status: proved/agent, no independent audit or owner check.

## Consequence of the word comparison

Let \(A\) be basic representation-directed over an algebraically closed
field. Suppose \(S\) is simple projective and noninjective, and
\(\operatorname{Hom}_A(\tau^{-1}S,A)=0\). Write \(A^\#\) for its APR
reflection, \(E\) for the exceptional simple injective, and \(F\)
for the equivalence on the common indecomposables. Then the AR words
in corresponding Hom-forward orders can be written
\[
          \Omega=s_i\sigma,\qquad \Omega^\#=\sigma s_j,
          \qquad s_i u=u s_j,\quad u=\langle\sigma\rangle .     \tag{1}
\]
They have the same Coxeter graph and represent the same element.
For tilted hearts this applies to the precise AIRT words by the
[tilted word comparison](2026-12-31-184848-tilted-root-words-are-ar-words.md).

Consequently \(R_Q(A;q)=R_S(A^\#;q)\). There is even an explicit
size-preserving bijection matching omission of \(S\) with omission of
\(E\). In the [July notation](2026-07-12-1620-codex-cyclic-one-sided-apr-reduction.md),
the Boolean Hall coordinate right-ideal profile of the old category
equals the coordinate left-ideal profile of the new category. This
solves the categorical cyclic comparison at every strong step, hence
also along any finite sequence of them. It makes no assertion about
arbitrary reduced words in a quantum group. Transfer to a generic
quantum PBW table requires the Hall-cell identification for the tables
concerned, exactly as in the July formulation.

## The common block

Put \(Y=\tau^{-1}S\) and \(T=Y\oplus\bigoplus_{P\ne S}P\), summing
over the other indecomposable projectives. We use Bautista,
*On algebras close to hereditary Artin algebras*, Theorem 4.1,
local text,
lines 2141–2166, with sides arranged for right modules. The functor
\(F=\operatorname{Hom}_A(T,-)\) identifies the full subcategories
without summands \(S\), respectively \(E\). The new projectives are
the images of the summands of \(T\). In particular \(E\) is not
projective. The strong vanishing hypothesis is used here.

The old order may start with \(S\), since a nonzero map to \(S\)
would split. Put the other indecomposables in a Hom-forward order,
transfer them by \(F\), and end with \(E\), since a nonzero map from
\(E\) would split. These are Hom-forward orders on both sides and
\(A^\#\) is again representation-directed, since the common full
subcategory is directed and \(E\) is a sink with scalar endomorphisms.

Use the [directed AR word theorem](../../op-invariance/representation-directed-graded-op-categorical-proof.tex),
lines 972–1208 and 2193–2229 (`op-invariance:14`, proved/agent).
The common orders have the same Hom matrix, which is upper
unitriangular. Its inverse is the corresponding contiguous block of the
inverse Hom matrix on either side. In the full inverse, the positive
off-diagonal entries are precisely pairs of consecutive occurrences
of one letter. The negative ones join consecutive positions in the
two-letter projection to adjacent labels. This follows from the almost
split mesh identity and the window lemma there.

Thus the common block alone recovers its partition into letters by
the positive entries. No label disappears on deleting the endpoint.
Indeed \(S\) is noninjective and \(E\) is nonprojective, so each deleted
letter still occurs. For every adjacent pair of labels there is a
switch between them in their nonempty two-letter projection in the
common block. Its negative entry detects that edge. Thus the common
block recovers the entire orbit graph and the same word \(\sigma\)
in both presentations.

## The last root

For a directed algebra with word \(s_{i_1}\cdots s_{i_N}\), denote
its prefix inversion roots by \(\beta_x\). There is a linear map \(b\)
from the real Grothendieck group of the module category to the simple
root space sending \([M_x]\) to \(\beta_x\) for every \(x\).
To see this, the projective classes are a basis by the triangular
Hom matrix on projectives and exactness of their Hom functors.
Prescribe \(b\) on them. For a repeated letter \(i_x\) with preceding
position \(p\), telescope the image of \(\alpha_{i_x}\) under the
growing prefix. At \(p\) it becomes \(-\beta_p\), and each intervening
adjacent letter contributes its positive prefix root. The window
lemma identifies precisely those positions with the middle summands
of the almost split sequence. Thus
\[
           \beta_x+\beta_p=\sum_{M_z\mid\theta M_x}\beta_z.
\]
These are exactly the relations of the module classes at nonprojectives.
Induction proves the assertion. This argument needs no Euler isometry.

There is also a linear class map \(f\) from the old category to the
new one sending \([X]\) to \([FX]\) for \(X\ne S\) indecomposable and
\([S]\) to \(-[E]\). Here is an elementary verification. In the almost
split sequence starting at \(S\) every middle summand is projective.
Otherwise an irreducible map from \(S\) to a nonprojective summand
would lift through its projective cover. Irreducibility forces the
lift to split, making \(S\) a summand of the cover, impossible since
a map from that indecomposable to \(S\) would then be a split epimorphism.
Thus \(Y\) has projective dimension at most one. For each summand
\(T_l\) of \(T\) take the additive coordinate
\[
          \dim\operatorname{Hom}(T_l,-)
          -\dim\operatorname{Ext}^1(T_l,-)
\]
in the new basis of simple classes. By AR duality
\(\operatorname{Ext}^1(Y,X)=D\overline{\operatorname{Hom}}(X,S)\),
zero on the common indecomposables and one-dimensional at \(S\)
since \(S\) is noninjective. Also \(\operatorname{Hom}(T,S)=0\).
The new simple at the \(Y\)-coordinate must be \(E\). If it were
\(FX\) for a common indecomposable, all old projective coordinates
of \(X\) apart from \(S\) would vanish. Then \(X\) has only factors
\(S\), so it is a sum of copies of that projective simple, impossible.
This proves the class formula.

The common indecomposable classes span the old Grothendieck group.
In the sequence \(0\to S\to I(S)\to I(S)/S\to0\), neither of the last
two objects has \(S\) as a summand, by noninjectivity and projectivity
of \(S\), respectively. On the common coordinates the two root
assignments satisfy
\[
          b^\# f=s_i b,
\]
since the old prefixes start with \(s_i\). By spanning this holds on
\([S]\) as well. Hence the new last root is
\[
       u\alpha_j=b^\#[E]=-s_i b[S]=-s_i\alpha_i=\alpha_i.
\]
Conjugating the simple reflection gives (1).

## The exceptional coordinate

Write \(w=s_i u=u s_j\). Both words are reduced. For \(x\le w\)
in Bruhat order, left multiplication by \(s_i\) and right multiplication
by \(s_j\) preserve the interval, by the lifting property. Set
\[
   l(x)=[\ell(s_i x)<\ell(x)],\qquad
   r(x)=[\ell(x s_j)<\ell(x)].
\]
Define \(\pi x=x\) if these flags agree, and
\(\pi x=s_i x s_j\) otherwise. This is a length-preserving involution
interchanging the flags. Indeed in the unequal case
\(x\alpha_j\ne\pm\alpha_i\), since equality up to sign would give
\(s_i x=x s_j\). Thus multiplying on the left does not change the
right flag, because a simple reflection preserves the signs of all
other roots. The same argument works on the other side. The two
length changes therefore cancel and both flags flip.

Take a quotient-closed set for \(A\), read its omitted leftmost support
as \(x\le w\), and use the rightmost support of \(\pi x\) as the
omitted positions for \(A^\#\). This is the claimed bijection. Leftmost
sorting uses the first position exactly when \(l(x)=1\), and rightmost
sorting uses the last exactly when \(r(\pi x)=1\). Therefore it also
pairs the old quotient-closed sets avoiding \(S\) with the new
submodule-closed sets avoiding \(E\). By
[the July boundary equivalence](2026-07-12-1405-codex-airt-projective-adapted-root-word.md),
Section 5, this resolves the corresponding exceptional-boundary profile.
It does not require a permutation of common module coordinates.

Finally, the [Boolean Hall criterion](2026-07-12-1430-codex-hall-pbw-bridge-audit.md)
and its dual use arbitrary finite sums. Thus the two one-sided
families have the same polynomial \(\sum_{x\le w}t^{\ell(x)}\)
in forbidden-coordinate grading. Along any finite chain of strong steps
the graph identifications transport the same \(w\) by induction.
No assumption that a chain reaches a hereditary algebra is needed.
