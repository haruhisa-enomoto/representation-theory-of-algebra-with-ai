# The first nontrivial coefficients and the first genuine mesh pivot

The next step yields a rigorous extension of OP beyond the four extremal coefficients. Namely, OP holds at

[
q^0,\ q^1,\ q^2,\ q^{n-2},\ q^{n-1},\ q^n,
]

where

[
n=\bigl|\operatorname{ind}(\operatorname{mod}A)\bigr|.
]

The codimension-two calculation is particularly revealing: the equality follows from the translation symmetry of the Auslander–Reiten quiver, but not from a permutation of its vertices.

Write

[
s=\bigl|\operatorname{Sim}A\bigr|
=\bigl|\operatorname{ind}\operatorname{proj}A\bigr|
=\bigl|\operatorname{ind}\operatorname{inj}A\bigr|.
]

I will write (a_i^Q) and (a_i^S) for the two coefficients.

---

## 1. A small representation-finiteness lemma

For simple (A)-modules (S,T), one has

[
\boxed{\dim_k\operatorname{Ext}^1_A(S,T)\leq 1.}
\tag{1.1}
]

Indeed, if this dimension were at least two, then the nonzero extension classes, modulo the scalar actions of

[
\operatorname{Aut}(S)=k^\times,
\qquad
\operatorname{Aut}(T)=k^\times,
]

would contain a positive-dimensional projective space. Every nonsplit extension

[
0\longrightarrow T\longrightarrow M_\xi
\longrightarrow S\longrightarrow0
]

has an indecomposable middle term of length two.

Moreover, two such middle terms can be isomorphic only when their extension classes differ by the scalar actions above: the radical and top of an indecomposable length-two module are characteristic. Thus one would obtain infinitely many pairwise nonisomorphic indecomposable modules, contradicting representation-finiteness.

Consequently, for each ordered pair ((S,T)), there is at most one indecomposable length-two module with top (S) and socle (T).

Put

[
b_2(A)
======

#{M\in\operatorname{ind}(\operatorname{mod}A)
\mid \ell(M)=2}.
\tag{1.2}
]

Equivalently,

[
b_2(A)
======

#{(S,T)\in\operatorname{Sim}A^2
\mid \operatorname{Ext}^1_A(S,T)\neq0}.
\tag{1.3}
]

Loops are allowed in this formula.

---

# 2. Exact calculation of the coefficient (q^2)

## Theorem 2.1

[
\boxed{
a_2^Q=a_2^S=\binom{s}{2}+b_2(A).
}
\tag{2.1}
]

### Classification on the quotient side

Let (\mathcal C) be quotient-closed and have exactly two indecomposable objects.

If both are simple, then

[
\mathcal C=\operatorname{add}(S\oplus T)
]

for two distinct simples (S,T). Conversely, every such subcategory is quotient-closed. These contribute

[
\binom{s}{2}.
]

Now suppose that one object, say (M), is nonsimple. Every simple quotient of (M) must lie in (\mathcal C). Hence the other object must be a simple (S), and

[
\operatorname{top}M\cong S^r
\tag{2.2}
]

for some (r\geq1).

Choose (L\subseteq\operatorname{rad}M) such that

[
\operatorname{rad}M/L
]

is simple. Then (M/L) is a nonsimple quotient of (M), and hence belongs to (\mathcal C). It cannot be isomorphic to (S), so it must be isomorphic to (M). Comparing composition lengths gives (L=0). Therefore

[
\operatorname{rad}M=T
]

is simple.

We now have an exact sequence

[
0\longrightarrow T\longrightarrow M
\longrightarrow S^r\longrightarrow0.
\tag{2.3}
]

Its extension class is an (r)-tuple in

[
\operatorname{Ext}^1_A(S,T)^r.
]

By (1.1), a change of basis in (S^r) transforms this tuple into

[
(\xi,0,\ldots,0).
]

If (r>1), this yields a decomposition

[
M\cong M_\xi\oplus S^{r-1},
]

contradicting the indecomposability of (M). Hence (r=1), and (M) has length two.

We have proved that every rank-two quotient-closed subcategory which is not semisimple has the form

[
\operatorname{add}{M,\operatorname{top}M},
\qquad \ell(M)=2.
\tag{2.4}
]

Conversely, this subcategory is quotient-closed. To see this, write

[
0\longrightarrow T\longrightarrow M
\longrightarrow S\longrightarrow0.
]

Every quotient (N) of (M^r) has Loewy length at most two, top consisting only of copies of (S), and radical consisting only of copies of (T). Since

[
\dim_k\operatorname{Ext}^1_A(S,T)=1,
]

the extension defining (N) is represented by a matrix over (k). Row and column reduction gives

[
N\cong M^u\oplus S^v.
]

When (S\neq T), an additional (T)-summand cannot occur because it would contribute (T) to the top of (N). When (S=T), such a summand is already a copy of (S).

Thus the only indecomposable quotients of sums of (M) are (M) and (S).

It follows that the nonsemisimple rank-two quotient-closed subcategories are in bijection with the indecomposable length-two modules.

### The submodule side

The dual argument gives the classification

[
\operatorname{add}{M,\operatorname{soc}M},
\qquad \ell(M)=2.
\tag{2.5}
]

Since (D) preserves composition length and gives a bijection between length-two indecomposables for (A) and (A^{\mathrm{op}}), the same number (b_2(A)) occurs.

This proves (2.1).

---

# 3. Classification in codimension two

For indecomposable modules (X,Y), put

[
\operatorname{Irr}_A(X,Y)
=========================

\operatorname{rad}_A(X,Y)/
\operatorname{rad}_A^2(X,Y).
]

Define the two boundary numbers

[
\begin{aligned}
\beta_Q(A)
&=
#\bigl{(P,Z)\ \big|\
P\in\operatorname{ind}\operatorname{proj}A,\
Z\notin\operatorname{proj}A,\
\operatorname{Irr}_A(P,Z)\neq0
\bigr},[2mm]
\beta_S(A)
&=
#\bigl{(Z,I)\ \big|
Z\notin\operatorname{inj}A,\
I\in\operatorname{ind}\operatorname{inj}A,\
\operatorname{Irr}_A(Z,I)\neq0
\bigr}.
\end{aligned}
\tag{3.1}
]

These count adjacent pairs in the AR quiver, rather than dimensions of irreducible-morphism spaces.

## Proposition 3.1

Let (X,Y) be distinct indecomposable modules and put

[
\mathcal C_{X,Y}
================

\operatorname{add}\bigl(
\operatorname{ind}(\operatorname{mod}A)\setminus{X,Y}
\bigr).
]

Then (\mathcal C_{X,Y}) is quotient-closed precisely in one of the following two cases:

1. (X) and (Y) are both projective;
2. after renaming,
   [
   X=P\text{ is projective},\qquad
   Y=Z\text{ is nonprojective},
   ]
   and
   [
   \operatorname{Irr}_A(P,Z)\neq0.
   \tag{3.2}
   ]

### Proof

If both (X) and (Y) are nonprojective, take the projective cover

[
P(X)\twoheadrightarrow X.
]

All indecomposable summands of (P(X)) are projective, hence all belong to (\mathcal C_{X,Y}). This contradicts quotient closure.

If both (X) and (Y) are projective, suppose that a quotient of an object of (\mathcal C_{X,Y}) had (X) as an indecomposable summand. Composing with the projection onto (X) gives an epimorphism onto a projective, which splits. Thus (X) would already be a summand of the source, a contradiction. The same holds for (Y). Hence (\mathcal C_{X,Y}) is quotient-closed.

It remains to consider the mixed case ({P,Z}), with (P) projective and (Z) nonprojective.

Suppose first that (\mathcal C_{P,Z}) is quotient-closed. Let

[
E_Z\longrightarrow Z
\tag{3.3}
]

be the minimal right almost split morphism. It is an epimorphism.

No copy of (Z) occurs in (E_Z). Indeed, that would give an irreducible endomorphism of (Z), but a nonzero noninvertible endomorphism of an indecomposable finite-length module factors as

[
Z\twoheadrightarrow\operatorname{Im}f
\hookrightarrow Z,
]

with neither factor split. Therefore such an endomorphism cannot be irreducible.

If (P) did not occur in (E_Z), every indecomposable summand of (E_Z) would belong to (\mathcal C_{P,Z}), contradicting the epimorphism (3.3). Hence (P) occurs in (E_Z), and therefore

[
\operatorname{Irr}_A(P,Z)\neq0.
]

Conversely, suppose that there is an irreducible morphism

[
u:P\longrightarrow Z.
]

If there were an epimorphism

[
f:M\twoheadrightarrow Z,
\qquad M\in\mathcal C_{P,Z},
]

projectivity of (P) would give a lift (v:P\to M) such that

[
u=fv.
]

Irreducibility of (u) implies that either (v) is a split monomorphism or (f) is a split epimorphism. The first would make (P) a summand of (M); the second would make (Z) a summand of (M). Both are impossible.

An excluded projective (P) also cannot occur as a summand of a quotient of (M), since the epimorphism onto (P) would split. Thus every quotient of an object of (\mathcal C_{P,Z}) still belongs to (\mathcal C_{P,Z}). ∎

The dual statement is immediate.

## Proposition 3.2

The subcategory (\mathcal C_{X,Y}) is submodule-closed precisely when:

1. (X,Y) are both injective; or
2. after renaming,
   [
   X=Z\text{ is noninjective},\qquad
   Y=I\text{ is injective},
   ]
   and
   [
   \operatorname{Irr}_A(Z,I)\neq0.
   \tag{3.4}
   ]

For the sufficiency in the mixed case, if

[
Z\hookrightarrow M,\qquad M\in\mathcal C_{Z,I},
]

and (u:Z\to I) is irreducible, injectivity of (I) gives a factorization

[
u:Z\hookrightarrow M\longrightarrow I.
]

Irreducibility forces either (Z\hookrightarrow M) to split or (M\to I) to be a split epimorphism, contradicting the exclusion of (Z) and (I).

It follows that

[
a_{n-2}^Q=\binom{s}{2}+\beta_Q(A),
\qquad
a_{n-2}^S=\binom{s}{2}+\beta_S(A).
\tag{3.5}
]

The remaining issue is to prove

[
\beta_Q(A)=\beta_S(A).
]

---

# 4. The boundary-arrow identity

Let

[
\mathsf X=\operatorname{ind}(\operatorname{mod}A),\qquad
\mathsf P=\operatorname{ind}\operatorname{proj}A,\qquad
\mathsf I=\operatorname{ind}\operatorname{inj}A.
]

For subsets (U,V\subseteq\mathsf X), set

[
N(U,V)
======

#{(X,Y)\in U\times V
\mid \operatorname{Irr}_A(X,Y)\neq0}.
\tag{4.1}
]

The AR translation is a bijection

[
\tau:\mathsf X\setminus\mathsf P
\longrightarrow
\mathsf X\setminus\mathsf I,
\tag{4.2}
]

and the mesh property gives

[
\operatorname{Irr}_A(X,Y)\neq0
\quad\Longleftrightarrow\quad
\operatorname{Irr}_A(\tau Y,X)\neq0
\tag{4.3}
]

whenever (Y) is nonprojective.

Thus mesh rotation gives a bijection

[
{\text{adjacent pairs ending at a nonprojective}}
\longleftrightarrow
{\text{adjacent pairs starting at a noninjective}}.
]

Consequently,

[
N(\mathsf X,\mathsf X\setminus\mathsf P)
========================================

N(\mathsf X\setminus\mathsf I,\mathsf X).
\tag{4.4}
]

Subtracting both sides from the total number of adjacent ordered pairs gives

[
N(\mathsf X,\mathsf P)
======================

N(\mathsf I,\mathsf X).
\tag{4.5}
]

On the other hand, applying one mesh rotation to a boundary pair gives

[
\beta_Q(A)
==========

N(\mathsf X\setminus\mathsf I,\mathsf P),
\tag{4.6}
]

while inverse mesh rotation gives

[
\beta_S(A)
==========

N(\mathsf I,\mathsf X\setminus\mathsf P).
\tag{4.7}
]

Now decompose (4.5):

[
\begin{aligned}
N(\mathsf X,\mathsf P)
&=
N(\mathsf I,\mathsf P)
+
N(\mathsf X\setminus\mathsf I,\mathsf P)\
&=
N(\mathsf I,\mathsf P)+\beta_Q(A),
\end{aligned}
\tag{4.8}
]

whereas

[
\begin{aligned}
N(\mathsf I,\mathsf X)
&=
N(\mathsf I,\mathsf P)
+
N(\mathsf I,\mathsf X\setminus\mathsf P)\
&=
N(\mathsf I,\mathsf P)+\beta_S(A).
\end{aligned}
\tag{4.9}
]

Comparison gives the required identity:

[
\boxed{\beta_Q(A)=\beta_S(A).}
\tag{4.10}
]

Therefore:

## Theorem 4.1

[
\boxed{
a_{n-2}^Q=a_{n-2}^S
===================

\binom{s}{2}+\beta(A),
}
\tag{4.11}
]

where

[
\beta(A)=\beta_Q(A)=\beta_S(A).
]

This proof counts adjacent vertex pairs, so it does not require the AR quiver to be simply laced.

---

# 5. Six coefficients of OP

Combining this with the previous extremal calculations gives:

## Corollary 5.1

For every representation-finite algebra (A) over an algebraically closed field,

[
\boxed{
a_i^Q=a_i^S
\qquad
\text{for }
i\in{0,1,2,n-2,n-1,n}.
}
\tag{5.1}
]

More explicitly,

[
a_0^Q=a_0^S=1,
\qquad
a_n^Q=a_n^S=1,
\tag{5.2}
]

[
a_1^Q=a_1^S=s,
\qquad
a_{n-1}^Q=a_{n-1}^S=s,
\tag{5.3}
]

[
a_2^Q=a_2^S
===========

\binom{s}{2}+b_2(A),
\tag{5.4}
]

and

[
a_{n-2}^Q=a_{n-2}^S
===================

\binom{s}{2}+\beta(A).
\tag{5.5}
]

No equality between (b_2(A)) and (\beta(A)) is needed here, so this makes no palindromicity assertion.

---

# 6. Interpretation through the Auslander algebra

Let

[
\Gamma=\operatorname{End}*A(G)^{\operatorname{op}},
\qquad
G=\bigoplus*{X\in\mathsf X}X.
]

For (F\subseteq\mathsf X), put

[
\overline F=\mathsf X\setminus F,
\qquad
B_F=\Gamma/\Gamma e_{\overline F}\Gamma.
\tag{6.1}
]

Thus (B_F) is the coordinate quotient whose surviving primitive vertices are precisely (F).

The previous socle criterion says:

[
\overline F\text{ is quotient-closed}
\quad\Longleftrightarrow\quad
\operatorname{soc}(B_F)_\Gamma
\text{ is supported on }F\cap\mathsf P,
\tag{6.2}
]

and

[
\overline F\text{ is submodule-closed}
\quad\Longleftrightarrow\quad
\operatorname{soc}{}_\Gamma B_F
\text{ is supported on }F\cap\mathsf I.
\tag{6.3}
]

Consequently, the coefficient (a_{n-r}) is a count of (r)-vertex coordinate quotients satisfying a one-sided boundary-socle condition.

For (r=1), the only admissible right vertices are projective and the only admissible left vertices are injective.

For (r=2), the complete classification above says that a right-admissible pair is exactly:

[
{\text{two projectives}}
\quad\text{or}\quad
{P,Z}\text{ with an AR arrow }P\to Z.
\tag{6.4}
]

The left-admissible pairs are:

[
{\text{two injectives}}
\quad\text{or}\quad
{Z,I}\text{ with an AR arrow }Z\to I.
\tag{6.5}
]

The equality in codimension two is therefore the first actual instance of the proposed boundary pivot:

[
\text{projective boundary}
\ \xrightarrow{\text{mesh rotation}}\
\text{injective boundary}.
]

It is not induced by a vertex permutation. The proof rotates adjacent pairs through AR meshes and then cancels the common class of arrows from injective vertices to projective vertices.

---

# 7. The next obstruction: three surviving vertices

The next coefficient, (a_{n-3}), is the first place where adjacency alone is insufficient.

For a three-vertex quotient (B_F), a forbidden right-socle element need not be represented by a single terminal arrow. It can be:

[
\text{a maximal nonzero length-two path},
]

or, more importantly,

[
\text{a nonzero linear combination of parallel paths surviving a mesh relation}.
]

Thus at (r=3), mesh relations enter for the first time. The appropriate next lemma can now be stated precisely.

## Three-vertex mesh-pivot lemma

For every three-element subset (F\subseteq\mathsf X), the right boundary-defect space

[
\operatorname{soc}(B_F)*\Gamma
\big/
\operatorname{soc}(B_F)*\Gamma e_{\mathsf P}
\tag{7.1}
]

should be paired, after canonical mesh elimination, with the left boundary-defect space of another three-element subset (F^\dagger):

[
\operatorname{soc}{}*\Gamma B*{F^\dagger}
\big/
e_{\mathsf I}\operatorname{soc}{}*\Gamma B*{F^\dagger}.
\tag{7.2}
]

The required properties are

[
|F^\dagger|=|F|=3,
\tag{7.3}
]

[
\text{right defect of }F=0
\quad\Longleftrightarrow\quad
\text{left defect of }F^\dagger=0,
\tag{7.4}
]

and transposed elimination must recover (F).

For two vertices, there is only one possible pivot, and Theorem 4.1 proves the statement. For three vertices, two pivots can meet at one AR mesh. The missing local statement is therefore a **diamond-confluence identity**: performing the two available pivots in either order must produce the same reduced boundary data.

If that local confluence holds for every AR mesh, arbitrary pivot sequences can be compared by diamond moves. This would promote the codimension-two boundary rotation into a rank-preserving transformation for all subsets and would prove strong OP.

So the remaining problem is now substantially narrower:

[
\boxed{
\text{prove confluence of overlapping boundary pivots at a single AR mesh.}
}
]

The complete conjecture is not proved yet, but the (q^2) and (q^{n-2}) identities are rigorous, and the codimension-two calculation supplies the first nontrivial case of the mesh-pivot mechanism rather than merely another reformulation.
