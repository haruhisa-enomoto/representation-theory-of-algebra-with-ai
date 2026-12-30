# Level-three structural counterexample and faithful-core coefficient repair

Date: 2026-08-01T00:40:49+09:00
Agent: Codex
Type: correction and refutation

## Scope

This note audits the assertion in `paper/op_conjecture/level-four.tex` that
the quotient chain of every length-three uniserial module is closed under
quotients of arbitrary finite direct sums.  It gives a representation-finite
counterexample, identifies the omitted quotient-closed replacement support,
separates the refuted structural proof from the currently unverified
numerical formula,
and repairs the numerical coefficient equality by a different faithful-core
argument.

The algebraic statements below have evidence status `proved/agent`.  The
dimension-shifting mechanism is also formalized in Lean.  The faithful-core
repair was independently audited in
[`2026-08-01-004106-faithful-core-bottom-coefficient-repair-independent-audit.md`](2026-08-01-004106-faithful-core-bottom-coefficient-repair-independent-audit.md).

## The algebra and its seven indecomposables

Let \(K\) be an algebraically closed field and

\[
 A=KQ/(x^2),\qquad Q:\;1\xrightarrow{a}2,\quad x:2\to2.
\]

We use finite-dimensional right modules, so a module is a diagram

\[
 M_1\xrightarrow{a_M}M_2,\qquad x_M:M_2\to M_2,\qquad x_M^2=0.
\]

This is a string algebra.  Up to inversion its strings are

\[
 e_1,\ e_2,\ a,\ x,\ ax,\ ax^{-1},\ axa^{-1}.
\]

There are no longer strings: vertex \(1\) cannot be an interior vertex of a
reduced walk, and two consecutive loop letters either cancel or meet
\(x^2\) (or its inverse).  There is no band for the same reason.  The
string--band classification therefore gives exactly seven indecomposables,
which we denote

\[
 S_1,S_2,V,X,U,W,P.
\]

In coordinates, with \(Jt_1=t_2\) and \(Jt_2=0\),

\[
\begin{array}{c|c|c|c}
 &M_1&M_2&(a_M,x_M)\\ \hline
S_1&K&0&(0,0)\\
S_2&0&K&(0,0)\\
V&K&K&(\mathrm{id},0)\\
X&0&K^2&(0,J)\\
U&K&K^2&(1\mapsto t_1,J)\\
W&K&K^2&(1\mapsto t_2,J)\\
P&K^2&K^2&(\mathrm{id},J).
\end{array}
\]

The length-three module \(U=e_1A=M(ax)\) is uniserial.  Its submodules are

\[
 0<S_2<X<U,
\]

so its nonzero indecomposable quotients are exactly

\[
 U,\qquad V=U/\operatorname{soc}U,\qquad S_1.
\]

Thus the manuscript's objectwise quotient-chain description is correct.

## The collective quotient outside the chain

Use bases \(e_1,e_2\) at vertex \(1\) of \(U^2\), and
\(u_1,v_1,u_2,v_2\) at vertex \(2\), with
\(a(e_i)=u_i\), \(x(u_i)=v_i\), and \(x(v_i)=0\).
Use bases \(p_1,p_2\) and \(t_1,t_2\) for the two vertex spaces of \(P\).
Define

\[
\begin{aligned}
 f_1(e_1)&=p_1,&f_1(e_2)&=p_2,\\
 f_2(u_1)&=t_1,&f_2(v_1)&=t_2,&
 f_2(u_2)&=t_2,&f_2(v_2)&=0.
\end{aligned}
\]

The two arrow squares commute and both vertex maps are surjective.  Hence

\[
 U^2\twoheadrightarrow P
\]

is an epimorphism.  Its kernel is the loop module \(X\), spanned at vertex
\(2\) by \(v_1-u_2,v_2\).

An endomorphism of \(P\) is a pair \((C,D)\).  Since \(a_P\) is the
identity, \(C=D\); commuting with the loop says \(CJ=JC\).  Therefore

\[
 \operatorname{End}_A(P)=K[J]\cong K[\epsilon]/(\epsilon^2),
\]

which is local, so \(P\) is indecomposable.  Its dimension vector \((2,2)\)
differs from those of \(U,V,S_1\).  Consequently

\[
 P\in\operatorname{Fac}(U)
 \setminus\{U,V,S_1\}.
\]

Every quotient of a sum of copies of \(U,V,S_1\) has
\(S_1\)-isotypic top.  Of the seven indecomposables, exactly
\(U,V,S_1,P\) have this property.  Hence

\[
 q\{U,V,S_1\}=\{U,V,S_1,P\}.
\]

The uniserial quotient-chain support is not collectively quotient closed.

## Exact third-level replacement in this algebra

The quotient-closed three-supports are exactly

\[
\{V,S_1,S_2\},\quad
\{X,S_1,S_2\},\quad
\{W,S_1,S_2\},\quad
\{P,V,S_1\}.
\]

For the first two supports, respectively \(x=0\) and \(a=0\) are preserved
by quotients.  For the third, \(\operatorname{im}a\subseteq
\operatorname{im}x\) is preserved by quotients; maps from its generators
to \(X\) have image in \(\operatorname{soc}X\), so they cannot jointly
cover \(X\).  For the fourth, surjectivity of \(a\) is preserved by
quotients, and among the seven indecomposables precisely \(P,V,S_1\) have
surjective \(a\).  These observations prove collective closedness directly.

Hence \(q_3(A)=4\).  Here

\[
 v=2,\quad m=2,\quad
 \operatorname{outdeg}=(1,1),\quad
 \operatorname{indeg}=(0,2),\quad u_3=1,
\]

so the manuscript's displayed numerical expression also equals \(4\).
The false support \(\{U,V,S_1\}\) is replaced one-for-one by
\(\{P,V,S_1\}\).  This example therefore refutes the asserted five-family
classification and its proof, but it does not refute the numerical
level-three equality or formula.

The manuscript's later exceptional algebra

\[
 B_1=K(\text{loop at }1,\ 1\xrightarrow a2)/(x^2)
\]

is opposite to \(A\) after swapping the vertices.  Under finite-dimensional
duality, its displayed submodule core \(\{P,S_2,A\}\) becomes exactly the
replacement quotient core \(\{P,S_1,V\}\).  Thus the later \(B_1\) table is
consistent, but it is internally incompatible with the preceding
five-family exhaustiveness claim.

## The proposed Ext bound also fails

Put \(X=\operatorname{rad}U\).  The projective presentation

\[
 0\longrightarrow X\longrightarrow U\longrightarrow S_1\longrightarrow0
\]

has \(\operatorname{Hom}_A(U,X)=0\), while
\(\operatorname{End}_A(X)\cong K[\epsilon]/(\epsilon^2)\).  Dimension
shifting gives

\[
 \operatorname{Ext}^1_A(S_1,X)
 \cong \operatorname{End}_A(X),
\qquad
 \dim_K\operatorname{Ext}^1_A(S_1,X)=2.
\]

Thus the proposed universal input
\(\dim_K\operatorname{Ext}^1_A(\operatorname{top}U,\operatorname{rad}U)
\leq1\) is false in exactly this example.  The generic connecting
isomorphism and finrank consequence compile in
`formalization/op_conjecture/OpConjecture/RepresentationTheory/UniserialUpperExtObstruction.lean`.

## Repair of the numerical third and fourth coefficients

The counterexample invalidates the structural proof, but not the numerical
coefficient equality.  That equality admits a different proof using the
already established annihilator and faithful-core machinery.

For a representation-finite algebra \(B\), write

\[
 c_*^j(B)=|\mathcal L_*^j(B)|,\qquad
 f_*^j(B)=|\{\mathcal C\in\mathcal L_*^j(B):
                    \operatorname{ann}\mathcal C=0\}|,
 \qquad *=\mathrm q,\mathrm s.
\]

Annihilator localization gives

\[
 c_*^j(B)=\sum_{I\lhd B} f_*^j(B/I).                 \tag{1}
\]

The unique minimal faithful cores are

\[
 \mathcal K_{\mathrm q}(B)=\operatorname{ind}\operatorname{Fac}(DB),
 \qquad
 \mathcal K_{\mathrm s}(B)=\operatorname{ind}\operatorname{Sub}(B).
\]

Ringel's torsionless--cotorsionless theorem gives their common cardinality
\(d\).  Consequently, if \(d>j\), both faithful degree-\(j\) counts vanish,
and if \(d=j\), the two cores are the unique faithful \(j\)-sets.

The annihilator and faithful-core statements are claim 8 in
[`../CLAIMS.md`](../CLAIMS.md).  The small-core classification and its
independent audit are
[`2026-07-13-0455-codex-bottom-rank4-via-small-torsionless-core.md`](2026-07-13-0455-codex-bottom-rank4-via-small-torsionless-core.md)
and
[`2026-07-13-0507-codex-bottom-rank4-independent-adversarial-audit.md`](2026-07-13-0507-codex-bottom-rank4-independent-adversarial-audit.md).
Only their connected small-core classification and lollipop tables are used
here.  Their old disconnected degree-four step imports the now-invalid
five-family degree-three proof and is superseded by the faithful-polynomial
argument below.

For a connected algebra with \(d<j\), let \(v\) be the number of simples.
The audited small-core classification says:

- if \(v=d\), then the algebra is hereditary Dynkin;
- if \(v=1\), then it is Nakayama;
- the only remaining case with \(d\leq3\) is \(v=2,d=3\), where, up to
  opposite, the algebra is Nakayama or one of the two square-zero
  lollipops \(L_0,L_1\).

The Dynkin-quotient and Nakayama theorems give equality of the faithful
profiles in the first two cases.  For a lollipop, \(d=3\), so the two
faithful third-level counts are both one; the direct trace and joint-kernel
tables give two faithful fourth-level supports on each side.

For a disconnected algebra the faithful polynomial is the product of those
of its blocks and \(d\) is the sum of the block-core sizes.  When \(d\leq3\),
every block is already in the hereditary-Dynkin or Nakayama cases unless the
algebra consists of a single lollipop block.  The cases \(d=4\) and \(d>4\)
are handled by uniqueness or vanishing of the core as above.  It follows
that

\[
 f_{\mathrm q}^j(B)=f_{\mathrm s}^j(B)
 \quad\text{for }j=3,4
\]

for every \(B\) in the stated algebraically closed representation-finite
scope.  Applying this equality to each factor \(A/I\) in (1) proves

\[
 c_{\mathrm q}^j(A)=c_{\mathrm s}^j(A)
 \quad\text{for }j=3,4.
\]

This repairs the numerical bottom-level theorem and removes the invalid
degree-three dependency from the old disconnected degree-four induction.
It does not prove the displayed degree-three formula.

## Canonical implications

- The statement that every length-three uniserial quotient chain is
  collectively quotient closed is `refuted`.
- The five-family exhaustive classification used in the proof of
  Proposition `prop:bottom-three` is `refuted`: it includes one nonclosed
  support and omits one closed support in this algebra.
- The proposed upper-radical rank-one route is `refuted`.
- The numerical quotient--submodule equalities in bottom degrees three and
  four remain `proved/agent` by the faithful-core repair above, so the
  numerical through-level-four theorem and its \(N\leq9\) consequence
  survive.
- The displayed third-level formula is not refuted by this example, but no
  proof remains; it is `unverified`.
- Any structural or formula claim which imports the five-family
  classification must not cite the old low-level audit as valid evidence.
