# A common word for the row and column minima and the faithful profile

Date: 2026-12-31T18:43:47+09:00
Agent: Codex /root/fac (constructing agent)
Status: proved/agent, no independent audit or owner check.

This addresses O2 and O4. We keep the two families of embedded
factorization ideals in *one* costable algebra. A single word with one
position per costable vertex gives a bijection of the two sets of
nonzero minimal ideals, and more generally of saturated coordinate
sets of each size. The word need not be reduced. Its finite directed
version gives a Bruhat interval with an explicit Demazure maximum.
The general formula has a finite cutoff in terms of radical layers.

## The coordinate ideals

Let \(A\) be a basic representation-finite Artin algebra. Use right
modules, \(V=\operatorname{ind}A\), \(N=|V|\), and write \(P,I\) for
the sets of projectives and injectives. In
\[
 B=\operatorname{End}_A(\bigoplus V)^{\rm op}/[I]
\]
use composition in reading order, with \([I]\) the ideal of maps
factoring through sums of injectives. Its surviving coordinates form
\(U=V\setminus I\). Write \(p,t\) for the sums of idempotents at
\(P\setminus I\) and \(\tau(I\setminus P)\), respectively. Put
\[
  L_u=pBe_uB\subseteq pB,\qquad R_u=Be_uBt\subseteq Bt\quad (u\in U).
\]
Define \(C_L(X)=\{u:L_u\subseteq\sum_{x\in X} L_x\}\) for \(X\subseteq U\),
and \(C_R\) dually. Zero coordinates are included in the closures.
Write \(\rho(u)=\tau^{-1}u\), a bijection \(U\to V\setminus P\).

We have
\[
 \begin{split}
 C_L(X)&= U\cap\operatorname{ind}\operatorname{Fac}(I\cup X),\\
 C_R(X)&=\rho^{-1}\big((V\setminus P)\cap
                  \operatorname{ind}\operatorname{Sub}(P\cup\rho X)\big).
 \end{split}                                                     \tag{1}
\]
Indeed the first containment test is equality of the whole \(u\)-coordinate
\(pBe_u\) with \(\sum_{x\in X}pBe_xBe_u\). Factoring out this sum kills
all maps through \(I\cup X\). Evaluation from the regular module gives
the quotient of \(u\) by the trace of those objects. It vanishes exactly
for collective generation. For columns, use the equivalence from the
stable to the costable category induced by \(\tau\); it carries the
nonprojective injective coordinates to \(t\). Transporting back and
dualizing gives the joint-kernel test, as in
[the boundary comparison](2026-07-11-1450-claude-fl1-alternation.md).
Thus the fixed sets of the two closures, enlarged respectively by
\(I\) or by applying \(\rho\) and adding \(P\), are precisely the
faithful closed subcategories on their respective sides. This uses
the faithful normal form in claim 1.

In fact *every sum of composition images* can be measured in each
terminal coordinate. Let \(z,u\in U\), and put
\(F_K(z,u)=\ell_{\operatorname{End}(z)}
 ((\operatorname{mod} A)/[K])(z,u)\) with length taken by precomposition.
Use zero at a deleted object. Then
\[
 \ell_{\operatorname{End}(z)}
   \Big(\sum_{x\in X}e_zBe_xBe_u\Big)
       =F_I(z,u)-F_{I\cup X}(z,u).                              \tag{2}
\]
Indeed the sum is the kernel of passing from one factor category to the
other on this Hom group. The analogous formula uses postcomposition at
the terminal coordinate for columns. The
[valued factor ladder](../../op-invariance/notes/2026-09-12-224139-finite-ar-reconstruction-and-enomoto-question-audit.md)
computes both normalized lengths from the valued AR graph, including
when \(X\) is not closed. Thus (2) measures partial spanning even in the
[earlier obstruction](2026-07-11-1928-stable-socle-top-obstruction.md).
Over a field multiply by the dimension of the corresponding residue
division algebra to get vector-space dimensions.

## A common periodic word

Use the [valued AR lift](../../op-invariance/notes/2026-12-15-222135-quotient-submodule-equidistribution-artin-algebras.md),
Sections 3–6, proved/agent. Recall its conventions. Each height
\(h\in\mathbb Z\) has one position \((v,h)\) per \(v\in V\).
Arrows raise height by one and \(\tau\) lowers it by two. The letters
are the full translation orbits upstairs. Read in increasing height,
breaking ties by any fixed vertex order. Orbits joined by an arrow
carry the Coxeter edge with the original valuations as in Section 4
there. Letters at a common height commute. Translation of all heights
by one acts by relabelling. We retain the same Coxeter system throughout.

Form \(Z\) by erasing the injective positions in each height. A
subset of \(U\) gives a periodic mask of \(Z\) by repeating it at all
heights. Call such a mask left sorted if on each finite interval its
selected subword is reduced and lexicographically first for its product,
and right sorted if it is reduced and last when compared from the right.
Then
\[
 \begin{array}{rcl}
 C_L(X)=X &\Longleftrightarrow& U\setminus X
                                \text{ is left sorted in }Z,\\
 C_R(X)=X &\Longleftrightarrow& U\setminus X
                                \text{ is right sorted in }Z.
 \end{array}                                                     \tag{3}
\]
Here and below the indicated subset supplies the selected positions,
so the word counts **missing** objects.

For the first assertion use (1) and the backward test of the valued
AR lift. In the original word all injectives are skipped. The test at a
start \(a\), whether selected or skipped, requires the letter at \(a\)
followed by the selected portion strictly after \(a\) in the interval
to be reduced. The test at a skipped injective is automatic once the
selected tail is reduced, since this letter never occurs again. Indeed
the injective is the last occurrence of its orbit. Thus erasing the
injectives gives precisely the left sorting test on \(Z\). Dually erase
the projectives for the right test. The bijection
\[
    (u,h)\longmapsto (\rho u,h+2)
\]
identifies the noninjective positions with the nonprojective positions
in order up to commuting ties, with *the same lifted letter*. This
proves (3).

By [middle sorting](../../op-invariance/notes/2026-12-15-225827-middle-of-a-long-word-sorting-bijection.md),
Sections 1–4, proved/agent, right sorting a sufficiently long interval
and reading the middle gives a size-preserving bijection from the first
mask family to the second, inverted by left sorting. This result allows
an ambient word which is not reduced. Its finite-parabolic hypothesis
holds since the recurring labels are a subset of those in Section 4
of the valued lift. Commuting adjacent distinct commuting letters does
not change the choices at the corresponding positions, by the descent
test. Thus the rule depends only on the marked valued AR graph.

In particular, let \(Z_L=C_L(\varnothing)\), \(Z_R=C_R(\varnothing)\).
The bijection matches these unique smallest closed sets and hence they
have equal sizes. Distinct nonzero coordinate ideals on the same side
are distinct as subspaces. Indeed equality \(L_x=L_y\) with \(x\ne y\)
would imply
\(pBe_x=pBe_xBe_yBe_x\), impossible since
\(e_xBe_yBe_x\subseteq\operatorname{rad}(e_xBe_x)\); apply Nakayama.
The column proof is dual. Consequently \(L_x\) is minimal nonzero
exactly when \(Z_L\cup\{x\}\) is closed and \(x\notin Z_L\).
Apply (3) and middle sorting to the complement of this set and take the
unique new column coordinate above \(Z_R\). This gives the promised
bijection of row and column minima. It neither identifies the two
inclusion orders nor assumes equality of the partial ranks in (2)
between the two sides. In particular the matched coordinates can have
different translation orbits.

## Finite evaluation of all coefficients

Let \(H=K^{-1}\) be the full inverse mesh matrix on the height lift,
and choose \(L\) bounding its support in height difference, for example
the last possible nonzero full radical layer as in the valued lift,
Section 3. Work in \(L+3\) consecutive heights of \(Z\). For each
\(D\subseteq U\), select precisely \(D\) in every height, and put
\(b(D)=1\) if this is the leftmost reduced subword for its product
on this finite window, \(b(D)=0\) otherwise. Then
\[
    F_Q(A;q)=F_S(A;q)
        =\sum_{D\subseteq U} b(D)\, q^{N-|D|}.                    \tag{4}
\]
This is a finite Coxeter test without annihilator enumeration, a prior
calculation of the core, or any restriction on the relations of \(A\).
In particular it applies directly to representation-finite bound
quotients. The number of selected positions in one height gives the
exponent correction in (4).

To justify the cutoff, a passing mask passes every subinterval of the
window by the descent test. Translate the window and reinsert skipped
injectives. All backward tests at height differences at most \(L+2\)
now pass. Use the mixed matrix \(M\) with columns \(K e_d\) at selected
positions and \(e_x\) elsewhere, and put \(T=M^{-1}\). Sections 5–6
of the valued lift give \(T(a,x)\ge0\) at all these differences,
by applying the reduced principal inverse lemma to the start followed
by the selected tail. For fixed \(x\), the identity \(H=HMT\) gives
\[
 H(-,x)=\sum_{e\ {\rm skipped}} T(e,x)H(-,e)
            +\sum_{d\ {\rm selected}} T(d,x)e_d .
\]
At a row within those differences every contributing position is between
the row and \(x\). Since \(H\ge0\) with unit diagonal,
\(0\le T(a,x)\le H(a,x)\) there. Hence \(T(-,x)\) vanishes at the two
successive height differences \(L+1,L+2\). The equation \(MT=1\)
propagates the vanishing to all larger differences, as every off-diagonal
entry of \(M\) has difference one or two. Thus \(T\ge0\) everywhere,
which is the quotient-closure criterion in Section 3 of the valued
lift. The converse follows by restriction. This proves (4).

## A single Bruhat interval in directed type

For a representation-directed algebra over an algebraically closed
field, use alternatively the [finite AR word](../../op-invariance/representation-directed-graded-op-categorical-proof.tex),
lines 193–230 and 972–1120, proved/agent. Erase all injectives, again
writing \(Z\) for the resulting word. Erasing projectives gives the same
word up to commutations, under \(u\mapsto\rho u\). Indeed equal labels
are ordered along a translation chain. For neighboring labels the
two-orbit arrow pattern orders them by the alternating ladder, including
the initial or terminal runs of one label. Shifting both indices up by
one preserves this order. All other changes exchange commuting letters.
The skipped endpoint argument above now proves (3) with finite sorting.

Form \(d=\delta(Z)\) by starting at the identity and appending a letter
on the right precisely when length increases, the Demazure product.
Then
\[
  F_Q(A;q)=F_S(A;q)=q^N B_d(q^{-1}),\qquad
  m=N-\ell(d),\qquad
  f_Q^1=f_S^1=\#\{x\lessdot d\}_{\rm Bruhat}.                    \tag{5}
\]
Indeed the elements occurring as reduced subwords of any word \(Z\)
form exactly the interval below \(\delta(Z)\). For an appended ascent
this follows from the subword criterion applied to the new reduced
maximum. For a descent \(s\) of the old maximum \(d'\), a reduced word
for \(d'\) ending in \(s\) contains the subwords for both \(x\) and
\(xs\) whenever \(x\le d'\) and \(xs>x\): a reduced subword for \(x\)
cannot use that last \(s\), so append it. Thus the interval does not
change. Each element gives exactly one leftmost and one rightmost mask,
proving (5). The two masks of the same coatom explicitly pair the
corresponding coordinate minima. Even for a nonreduced interior word no
word-product in place of the Demazure product is required.

## Linear descent

For the linearly oriented \(A_j\) over any field the indecomposables
are the intervals \([a,b]\). Those with a given top \(a\) form a
quotient chain. Because each target top is simple, any epimorphism from
a direct sum has an epic component, by taking tops and applying
Nakayama's lemma. Thus the whole closure is downward closure in this
disjoint union of chains. The injectives are exactly \([1,b]\) when
the arrows point right. They form the first whole chain, so the
faithful relative geometry is literally the remaining chains,
identified by \([a,b]\mapsto[a-1,b-1]\) with the quotient geometry of
the linearly oriented \(A_{j-1}\). This proves the linear descent of
claim 18 in every rank \(j\ge2\). Reverse and dualize for submodules.
