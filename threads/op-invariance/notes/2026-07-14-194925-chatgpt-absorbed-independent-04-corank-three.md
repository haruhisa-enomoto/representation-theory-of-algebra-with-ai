Date: 2026-07-14T19:49:25+09:00
Agent: chatgpt-absorbed
Type: theory
Campaign: independent OP global-mechanism audit source
Source installment: 4 of 9 (owner-provided ChatGPT web transcript)
Import-format notice: Mathematical display delimiters and escapes are preserved as supplied; this wrapper records provenance, not certification.

# The codimension-three coefficient is equal

The path–fork obstruction from the previous step can be resolved completely. The result is:

## Theorem

Let

[
n=\left|\operatorname{ind}(\operatorname{mod}A)\right|.
]

Then, for every representation-finite algebra (A) over an algebraically closed field,

[
\boxed{a_{n-3}^{Q}=a_{n-3}^{S}.}
]

Together with the earlier calculations,

[
a_i^Q=a_i^S
\qquad
\text{for }
i\in{0,1,2,n-3,n-2,n-1,n}.
]

The new proof has two ingredients:

1. a three-object factorization lemma reducing the one-boundary case to sectional paths and boundary forks;
2. a purely translation-quiver identity in which path/fork terms cancel, including all shortcut-triangle overcounting.

The second ingredient is the first genuine higher boundary-pivot identity.

---

# 1. Notation

Let

[
\mathsf X=\operatorname{ind}(\operatorname{mod}A),
]

and put

[
\mathsf P=\operatorname{ind}\operatorname{proj}A,
\qquad
\mathsf I=\operatorname{ind}\operatorname{inj}A.
]

Write

[
\mathsf N_P=\mathsf X\setminus\mathsf P,
\qquad
\mathsf N_I=\mathsf X\setminus\mathsf I.
]

The Auslander–Reiten translation is a bijection

[
\tau:\mathsf N_P\longrightarrow\mathsf N_I.
]

Write

[
X\longrightarrow Y
]

when

[
\operatorname{Irr}_A(X,Y)\neq0.
]

Only adjacency of indecomposable vertices is counted, not the dimension of the irreducible-morphism space. Over an algebraically closed field in finite representation type, the AR quiver is trivially valued.

A path

[
X_0\longrightarrow X_1\longrightarrow X_2
]

is sectional when

[
X_0\not\cong\tau X_2
]

whenever (X_2) is nonprojective.

For (F\subseteq\mathsf X), put

[
\mathcal C_F
============

\operatorname{add}(\mathsf X\setminus F).
]

Thus (a_{n-r}^Q) counts the (r)-element subsets (F) for which (\mathcal C_F) is quotient-closed.

---

# 2. The exact three-object mesh lemma

Recall the boundary-map criterion:

[
\mathcal C_F\text{ is quotient-closed}
\iff
\overline{\pi}_X\neq0
\quad\text{for every }X\in F,
\tag{2.1}
]

where

[
\pi_X:P(X)\twoheadrightarrow X
]

is the projective cover and the bar denotes the image in

[
\operatorname{mod}A/[\mathcal C_F].
]

There is a particularly simple factorization test when only three vertices survive.

## Lemma 2.1: sectional survival

Suppose

[
P\longrightarrow X\longrightarrow Y
]

is a path of irreducible morphisms, where (P) is projective and (X,Y) are nonprojective. Let

[
F={P,X,Y}.
]

Then the composite has nonzero image in

[
\frac{\operatorname{Hom}_A(P,Y)}
{[\mathcal C_F](P,Y)}
]

if the path is sectional.

If

[
P\cong\tau Y
]

and (P\nrightarrow Y), then

[
\frac{\operatorname{Hom}_A(P,Y)}
{[\mathcal C_F](P,Y)}
=0.
]

### Proof

Let

[
0\longrightarrow\tau Y
\xrightarrow{a}
E_Y
\xrightarrow{b}
Y
\longrightarrow0
\tag{2.2}
]

be the almost split sequence ending at (Y).

The associated simple-functor resolution is

[
0\longrightarrow
\operatorname{Hom}*A(-,\tau Y)
\longrightarrow
\bigoplus*{Z\to Y}\operatorname{Hom}_A(-,Z)
\longrightarrow
\operatorname{rad}_A(-,Y)
\longrightarrow0.
\tag{2.3}
]

In radical degree two, the only relation among paths ending at (Y) is the mesh relation beginning at (\tau Y).

If (P\not\cong\tau Y), every map

[
P\longrightarrow\tau Y
]

lies in the radical. Hence its image under the first map in (2.3) has radical degree at least three. It produces no relation in

[
\operatorname{rad}^2(P,Y)/
\operatorname{rad}^3(P,Y).
]

Consequently, the degree-two class of the sectional path

[
P\longrightarrow X\longrightarrow Y
]

cannot be expressed through vertices outside (F). Its image modulo ([\mathcal C_F]) is nonzero.

Now suppose (P=\tau Y). Since (P\nrightarrow Y), every middle-term summand of (E_Y) except (X) belongs to (\mathcal C_F). The mesh relation gives

[
(P\to X\to Y)
=============

-\sum_{Z\neq X}(P\to Z\to Y),
\tag{2.4}
]

and every term on the right factors through (\mathcal C_F). Thus the hook

[
P\longrightarrow X\longrightarrow Y
]

vanishes in the quotient category.

Moreover, every map (P\to Y) factors through (E_Y), because (P) is projective. In the three-object quotient, any path from (P) to (Y) must eventually contain the hook (P\to X\to Y). Since the radical is nilpotent, iterating (2.4) gives

[
\overline{\operatorname{Hom}}(P,Y)=0.
]

∎

This argument uses the actual almost split sequence, so higher-radical or nonstandard relations do not invalidate it.

---

# 3. Complete classification of one-projective triples

The complements of quotient-closed subcategories form an antimatroid. In particular, every nonempty feasible set has a feasible subset obtained by removing one element.

We also know the two-element classification:

[
{P,X}\text{ is quotient-feasible}
\iff
P\in\mathsf P,\ X\in\mathsf N_P,\ P\to X.
\tag{3.1}
]

## Proposition 3.1

Let

[
F={P,X,Y},
]

where (P\in\mathsf P) and (X,Y\in\mathsf N_P). Then (\mathcal C_F) is quotient-closed precisely in one of the following situations:

1. (P\to X) and (P\to Y);
2. after interchanging (X) and (Y),

   [
   P\longrightarrow X\longrightarrow Y
   ]

   is sectional and

   [
   P\nrightarrow Y.
   ]

### Proof

Suppose first that both

[
P\to X,\qquad P\to Y.
]

Then (\mathcal C_{{P,X}}) and (\mathcal C_{{P,Y}}) are quotient-closed. Their intersection is

[
\mathcal C_F,
]

so (\mathcal C_F) is quotient-closed.

Conversely, suppose (F) is quotient-feasible. Accessibility gives a feasible two-element subset of (F). Since a nonempty quotient-feasible set must contain a projective, after interchanging (X,Y) we have

[
P\to X.
]

If (P\to Y), we are in the first case.

Suppose (P\nrightarrow Y). The class of the projective-cover map of (Y) must survive. That map factors through the minimal right almost split morphism

[
E_Y\longrightarrow Y.
]

In the three-object quotient, the only possible surviving middle-term summand is (X). Hence

[
X\to Y.
]

The corresponding composite

[
P\to X\to Y
]

must survive; by Lemma 2.1, it must be sectional.

Conversely, suppose

[
P\to X\to Y
]

is sectional. The pair ({P,X}) is feasible, so the boundary map of (X) survives. Lemma 2.1 gives a map

[
P\longrightarrow Y
]

which does not factor through (\mathcal C_F). If the projective-cover map of (Y) factored through (\mathcal C_F), then every map (P\to Y) would do so, since (P) lifts through the projective cover. Therefore the projective-cover map survives as well. ∎

Dually:

## Proposition 3.2

Let

[
F={X,Y,I},
]

where (I\in\mathsf I) and (X,Y\in\mathsf N_I). Then (\mathcal C_F) is submodule-closed precisely when either

[
X\to I,\qquad Y\to I,
]

or, after interchanging (X,Y),

[
X\longrightarrow Y\longrightarrow I
]

is sectional and

[
X\nrightarrow I.
]

---

# 4. The codimension-three decomposition

Define the already established common boundary-arrow number

[
\beta
=====

# #{(P,Z)\in\mathsf P\times\mathsf N_P:P\to Z}

#{(Z,I)\in\mathsf N_I\times\mathsf I:Z\to I}.
\tag{4.1}
]

For (Z\in\mathsf N_P), put

[
d_Q(Z)
======

#{P\in\mathsf P:P\to Z},
]

and define

[
\kappa_Q
========

\sum_{Z\in\mathsf N_P}
\binom{d_Q(Z)}2.
\tag{4.2}
]

Dually,

[
d_S(Z)
======

#{I\in\mathsf I:Z\to I},
\qquad
\kappa_S
========

\sum_{Z\in\mathsf N_I}
\binom{d_S(Z)}2.
\tag{4.3}
]

Let (\gamma_Q) be the number of quotient-feasible triples containing exactly one projective, and let (\gamma_S) be the number of submodule-feasible triples containing exactly one injective.

As established previously,

[
a_{n-3}^Q
=========

\binom{s}{3}
+(s-1)\beta
-\kappa_Q
+\gamma_Q,
\tag{4.4}
]

and

[
a_{n-3}^S
=========

\binom{s}{3}
+(s-1)\beta
-\kappa_S
+\gamma_S,
\tag{4.5}
]

where (s=|\mathsf P|=|\mathsf I|).

Thus it remains to prove

[
\boxed{\gamma_Q-\kappa_Q=\gamma_S-\kappa_S.}
\tag{4.6}
]

---

# 5. Forks, paths, and shortcut triangles

Define

[
\alpha_Q(P)
===========

#{X\in\mathsf N_P:P\to X},
]

and

[
u_Q
===

\sum_{P\in\mathsf P}
\binom{\alpha_Q(P)}2.
\tag{5.1}
]

Thus (u_Q) counts projective-boundary forks

[
X\longleftarrow P\longrightarrow Y.
]

Dually,

[
\alpha_S(I)
===========

#{X\in\mathsf N_I:X\to I},
]

and

[
u_S
===

\sum_{I\in\mathsf I}
\binom{\alpha_S(I)}2.
\tag{5.2}
]

Let (L_Q) denote the number of sectional paths

[
P\longrightarrow X\longrightarrow Y
\tag{5.3}
]

with

[
P\in\mathsf P,\qquad X,Y\in\mathsf N_P.
]

At this point we do not require (P\nrightarrow Y).

Similarly, let (L_S) count sectional paths

[
X\longrightarrow Y\longrightarrow I
\tag{5.4}
]

with

[
X,Y\in\mathsf N_I,\qquad I\in\mathsf I.
]

A path counted by (L_Q) is overcounted when there is also a shortcut

[
P\longrightarrow Y.
]

Rotating the two arrows ending at (Y) gives

[
\tau Y\longrightarrow P,
\qquad
\tau Y\longrightarrow X.
]

Together with (P\to X), these form a transitive triangle

[
\tau Y\longrightarrow P\longrightarrow X,
\qquad
\tau Y\longrightarrow X.
\tag{5.5}
]

Let (T_Q) be the number of transitive triangles

[
Z\longrightarrow P\longrightarrow X,
\qquad
Z\longrightarrow X,
\tag{5.6}
]

where

[
Z\in\mathsf N_I,\qquad
P\in\mathsf P,\qquad
X\in\mathsf N_P.
]

Then Proposition 3.1 gives

[
\boxed{\gamma_Q=u_Q+L_Q-T_Q.}
\tag{5.7}
]

Dually, let (T_S) count transitive triangles

[
Y\longrightarrow I\longrightarrow W,
\qquad
Y\longrightarrow W,
\tag{5.8}
]

where

[
Y\in\mathsf N_I,\qquad
I\in\mathsf I,\qquad
W\in\mathsf N_P.
]

Then

[
\boxed{\gamma_S=u_S+L_S-T_S.}
\tag{5.9}
]

The terms (T_Q,T_S) are essential: they ensure that a triple containing both a boundary fork and a sectional path is counted only once.

---

# 6. The path–fork degree identity

For (U\subseteq\mathsf X), define

[
d_U^+(V)
========

#{X\in U:V\to X},
]

and

[
d_U^-(V)
========

#{X\in U:X\to V}.
]

Mesh rotation gives, for (X\in\mathsf N_P),

[
\operatorname{Pred}(X)
======================

\operatorname{Succ}(\tau X).
\tag{6.1}
]

It also gives an isomorphism between the induced directed graphs

[
\Gamma_A[\mathsf N_P]
\longrightarrow
\Gamma_A[\mathsf N_I],
\qquad
X\longmapsto\tau X.
\tag{6.2}
]

Indeed, for (X,Y\in\mathsf N_P),

[
X\to Y
\iff
\tau Y\to X
\iff
\tau X\to\tau Y.
]

## 6.1 Rewriting (L_Q) and (\kappa_Q)

A sectional path

[
P\to X\to Y
]

corresponds, after rotating (X\to Y), to a pair of distinct incoming arrows

[
P\to X\leftarrow\tau Y,
]

with

[
P\in\mathsf P,\qquad \tau Y\in\mathsf N_I.
]

Therefore

[
L_Q
===

\sum_{V\in\mathsf N_I}
\left(
d_{\mathsf P}^+(V)d_{\mathsf N_I}^+(V)
--------------------------------------

d_{\mathsf P\cap\mathsf N_I}^+(V)
\right).
\tag{6.3}
]

Also,

[
\kappa_Q
========

\sum_{V\in\mathsf N_I}
\binom{d_{\mathsf P}^+(V)}2.
\tag{6.4}
]

## 6.2 Rewriting (L_S) and (\kappa_S)

For a sectional path

[
X\to Y\to I,
]

put

[
W=\tau^{-1}X\in\mathsf N_P.
]

The arrow (X\to Y) rotates to (Y\to W). Sectionality is precisely (W\neq I). Hence

[
L_S
===

\sum_{V\in\mathsf N_I}
\left(
d_{\mathsf I}^+(V)d_{\mathsf N_P}^+(V)
--------------------------------------

d_{\mathsf I\cap\mathsf N_P}^+(V)
\right),
\tag{6.5}
]

while

[
\kappa_S
========

\sum_{V\in\mathsf N_I}
\binom{d_{\mathsf I}^+(V)}2.
\tag{6.6}
]

## 6.3 The local binomial calculation

Fix (V\in\mathsf N_I), and partition its successor set into four classes:

[
\begin{aligned}
a&=d_{\mathsf P\cap\mathsf I}^+(V),\
b&=d_{\mathsf P\cap\mathsf N_I}^+(V),\
c&=d_{\mathsf N_P\cap\mathsf I}^+(V),\
d&=d_{\mathsf N_P\cap\mathsf N_I}^+(V).
\end{aligned}
]

The local contribution to (L_Q-\kappa_Q) is

[
(a+b)(b+d)-b-\binom{a+b}{2}.
\tag{6.7}
]

The local contribution to (L_S-\kappa_S) is

[
(a+c)(c+d)-c-\binom{a+c}{2}.
\tag{6.8}
]

Their difference is

[
\binom{b+d}{2}-\binom{c+d}{2}.
]

Therefore

[
(L_Q-\kappa_Q)-(L_S-\kappa_S)
=============================

\sum_{V\in\mathsf N_I}
\left[
\binom{d_{\mathsf N_I}^+(V)}2
-----------------------------

\binom{d_{\mathsf N_P}^+(V)}2
\right].
\tag{6.9}
]

## 6.4 The fork terms cancel this difference

We have

[
u_Q
===

\sum_{P\in\mathsf P}
\binom{d_{\mathsf N_P}^+(P)}2.
\tag{6.10}
]

For (I\in\mathsf I), mesh rotation gives a bijection

[
{X\in\mathsf N_I:X\to I}
\longleftrightarrow
{W\in\mathsf N_P:I\to W}.
]

Hence

[
u_S
===

\sum_{I\in\mathsf I}
\binom{d_{\mathsf N_P}^+(I)}2.
\tag{6.11}
]

For every function (f:\mathsf X\to\mathbb Z),

[
\sum_{P\in\mathsf P}f(P)
------------------------

# \sum_{I\in\mathsf I}f(I)

## \sum_{V\in\mathsf N_I}f(V)

\sum_{X\in\mathsf N_P}f(X).
\tag{6.12}
]

Take

[
f(V)=\binom{d_{\mathsf N_P}^+(V)}2.
]

Because (\tau) identifies the induced quivers on (\mathsf N_P) and (\mathsf N_I),

[
d_{\mathsf N_P}^+(X)
====================

d_{\mathsf N_I}^+(\tau X).
]

It follows that

[
u_Q-u_S
 =======

\sum_{V\in\mathsf N_I}
\left[
\binom{d_{\mathsf N_P}^+(V)}2
-----------------------------

\binom{d_{\mathsf N_I}^+(V)}2
\right].
\tag{6.13}
]

Comparing (6.9) and (6.13) gives:

## Proposition 6.1

[
\boxed{
L_Q+u_Q-\kappa_Q
================

L_S+u_S-\kappa_S.
}
\tag{6.14}
]

This is the required path–fork identity before correcting shortcut triangles.

---

# 7. Shortcut triangles cancel by mesh rotation

Let (\mathcal T) be the set of ordered transitive triangles

[
(U,V,W)
]

such that

[
U\to V,\qquad V\to W,\qquad U\to W,
]

with

[
U\in\mathsf N_I,\qquad W\in\mathsf N_P.
]

Then

[
T_Q
===

#{(U,V,W)\in\mathcal T:V\in\mathsf P},
\tag{7.1}
]

and

[
T_S
===

#{(U,V,W)\in\mathcal T:V\in\mathsf I}.
\tag{7.2}
]

Define a partial rotation

[
\rho(U,V,W)
===========

(\tau W,U,V)
\tag{7.3}
]

whenever (V\in\mathsf N_P).

Indeed, from

[
U\to W,\qquad V\to W
]

mesh rotation gives

[
\tau W\to U,\qquad \tau W\to V,
]

and (U\to V) is already present. Thus (\rho(U,V,W)) is again a transitive triangle. Its first vertex lies in (\mathsf N_I), and its final vertex (V) lies in (\mathsf N_P).

The inverse operation is

[
\rho^{-1}(U,V,W)
================

(V,W,\tau^{-1}U)
\tag{7.4}
]

whenever (V\in\mathsf N_I).

Because (\mathcal T) is finite, its components under (\rho) are finite chains or cycles.

* A forward step fails exactly when the middle vertex is projective.
* A backward step fails exactly when the middle vertex is injective.
* Every chain therefore has one projective terminal end and one injective terminal end.
* A cycle has neither.
* An isolated triangle whose middle vertex is projective-injective contributes once to both sides.

Therefore:

## Proposition 7.1

[
\boxed{T_Q=T_S.}
\tag{7.5}
]

Combining Propositions 6.1 and 7.1,

[
\begin{aligned}
\gamma_Q-\kappa_Q
&=
u_Q+L_Q-T_Q-\kappa_Q\
&=
u_S+L_S-T_S-\kappa_S\
&=
\gamma_S-\kappa_S.
\end{aligned}
\tag{7.6}
]

This proves (4.6).

---

# 8. Proof of the coefficient theorem

Substituting (7.6) into (4.4) and (4.5) gives

[
\boxed{
a_{n-3}^Q=a_{n-3}^S.
}
]

More explicitly, both coefficients equal

[
\boxed{
\binom{s}{3}
+
(s-1)\beta
+
\bigl(\gamma_Q-\kappa_Q\bigr)
}
]

or, equivalently,

[
\boxed{
\binom{s}{3}
+
(s-1)\beta
+
\bigl(\gamma_S-\kappa_S\bigr).
}
]

The equality is not induced by a permutation of indecomposable modules. The proof moves:

* paths to forks by mesh rotation;
* projective forks to injective forks by a global degree identity;
* shortcut triangles through finite rotation chains.

It therefore has exactly the nonlinear character expected from the negative observations in the question.

---

# 9. Why the earlier (b_3(A)) guess is false

The tempting formula

[
\gamma_Q-\kappa_Q
=================

#{M\in\operatorname{ind}(\operatorname{mod}A):\ell(M)=3}
]

holds for hereditary type (A,D), Nakayama examples, and many small directed examples, but it is false in general.

Consider the commutative diamond algebra

[
\xymatrix{
&1\ar[dr]^\beta&\
0\ar[ur]^\alpha\ar[dr]*\gamma&&3\
&2\ar[ur]*\delta&
}
\qquad
\text{with }\beta\alpha=\delta\gamma.
]

This is representation-finite with eleven indecomposable modules. Here

[
s=4,
\qquad
b_2(A)=4,
\qquad
\beta=3.
]

Moreover,

[
\gamma_Q=\gamma_S=4,
\qquad
\kappa_Q=\kappa_S=1.
]

Thus

[
\gamma_Q-\kappa_Q
=================

# \gamma_S-\kappa_S

3,
]

whereas there are only two indecomposable modules of composition length three.

The codimension-three coefficient is

[
a_{8}^Q=a_8^S
=============

# \binom43+3\cdot3-1+4

16.

]

A direct enumeration gives

[
\begin{aligned}
R_Q(A,q)=R_S(A,q)
={}&1+4q+10q^2+18q^3+25q^4+29q^5\
&+28q^6+23q^7+16q^8+9q^9+4q^{10}+q^{11}.
\end{aligned}
]

This example is nonpalindromic:

[
[q^2]R=10\neq9=[q^9]R.
]

So the new proof genuinely establishes left-right equality without passing through palindromicity or composition-length symmetry.

---

# 10. A higher rotation lemma already available

The triangle cancellation generalizes.

For (r\geq3), let (\mathcal T_r) be the set of ordered (r)-tuples

[
(X_0,X_1,\ldots,X_{r-1})
]

of distinct vertices satisfying

[
X_i\to X_j
\qquad
\text{for every }i<j,
]

together with

[
X_0\in\mathsf N_I,
\qquad
X_{r-1}\in\mathsf N_P.
]

Define

[
\rho(X_0,\ldots,X_{r-1})
========================

(\tau X_{r-1},X_0,\ldots,X_{r-2})
\tag{10.1}
]

whenever (X_{r-2}) is nonprojective.

The inverse exists whenever (X_1) is noninjective:

[
\rho^{-1}(X_0,\ldots,X_{r-1})
=============================

(X_1,\ldots,X_{r-1},\tau^{-1}X_0).
\tag{10.2}
]

Exactly the same chain-or-cycle argument gives

[
\boxed{
#{T\in\mathcal T_r:X_{r-2}\in\mathsf P}
=======================================

#{T\in\mathcal T_r:X_1\in\mathsf I}.
}
\tag{10.3}
]

For (r=3), this is precisely (T_Q=T_S).

Thus all complete transitive-shortcut corrections already possess the required projective-injective symmetry in every degree. At codimension four, the remaining obstruction is narrower: it consists of non-complete diamonds and genuine linear dependencies between parallel factorization routes. Those cannot be detected by the AR graph alone and must be treated by the Nakayama-paired factorization spaces

[
\frac{\operatorname{Hom}_A(P,X)}
{[\mathcal C](P,X)}
\quad\text{and}\quad
\operatorname{Hom}*A(X/t*{\mathcal C}X,\nu P).
]

The next precise target is therefore a rank-two basis-exchange identity for those paired spaces. The graph-theoretic path, fork, and all complete-shortcut contributions are now fully canceled.

## Proposed ledger changes

- None directly. This source installment requires coordinator audit; consolidate only through the later audit and synchronization package.
