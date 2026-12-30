Date: 2026-07-14T19:49:30+09:00
Agent: chatgpt-absorbed
Type: theory
Campaign: independent OP global-mechanism audit source
Source installment: 9 of 9 (owner-provided ChatGPT web transcript)
Import-format notice: Mathematical display delimiters and escapes are preserved as supplied; this wrapper records provenance, not certification.

# Stable-defect reduction and the exact rank-one pivot

I pushed the coordinate-stability direction further. There is not yet a complete proof, but the remaining problem is now more precise than “show a Schur complement stays coordinate.”

The main new points are:

[
\boxed{\text{Boundary OP reduces to a projective-versus-injective support problem on }n-s\text{ vertices}.}
]

and

[
\boxed{\text{Every failure of the target submodule condition forces a specific one-for-one defect exchange}.}
]

Here (n=|\operatorname{ind}\mathcal B|) and (s=|\operatorname{Sim}\mathcal B|).

---

## 1. Passing to the stable and costable categories

Let (\mathcal B) be a representation-finite abelian category. Choose a basic projective generator (P) and put

[
I=\nu P,
]

a basic injective cogenerator.

Write

[
\underline{\mathcal B}
======================

\mathcal B/[\operatorname{Proj}\mathcal B],
\qquad
\overline{\mathcal B}
=====================

\mathcal B/[\operatorname{Inj}\mathcal B].
]

The Auslander–Reiten translation induces an equivalence

[
\tau:
\underline{\mathcal B}
\xrightarrow{\sim}
\overline{\mathcal B}.
\tag{1.1}
]

Let

[
\Omega
======

\operatorname{ind}\mathcal B
\setminus
\operatorname{ind}\operatorname{Inj}\mathcal B.
]

Then

[
|\Omega|=n-s.
]

Thus (\Omega) is the vertex set of the costable category.

### The quotient-boundary functor

Define

[
V_{\mathcal B}
==============

\overline{\operatorname{Hom}}_{\mathcal B}(P,-),
\tag{1.2}
]

so that

[
V_{\mathcal B}(X)
=================

\frac{\operatorname{Hom}_{\mathcal B}(P,X)}
{[\operatorname{Inj}\mathcal B](P,X)}.
\tag{1.3}
]

This is a projective object in the finite functor category on (\overline{\mathcal B}), because it is representable there.

### The submodule-boundary functor

Define

[
W_{\mathcal B}(X)
=================

\left{
f:P\to X\ \middle|
af=0
\text{ for every }a:X\to P',
\quad P'\in\operatorname{Proj}\mathcal B
\right}.
\tag{1.4}
]

Equivalently,

[
W_{\mathcal B}(X)
=================

\operatorname{Hom}*{\mathcal B}
\bigl(P,r*{\operatorname{Proj}}X\bigr),
]

where

[
r_{\operatorname{Proj}}X
========================

\bigcap_{\substack{P'\in\operatorname{Proj}\mathcal B\
a:X\to P'}}
\ker a.
]

If (h:X\to Y) factors through a projective, then

[
W_{\mathcal B}(h)=0.
]

Hence (W_{\mathcal B}) factors through (\underline{\mathcal B}).

Transport it to the costable category by setting

[
\widetilde W_{\mathcal B}(Y)
============================

W_{\mathcal B}(\tau^{-1}Y),
\qquad Y\in\Omega.
\tag{1.5}
]

---

## 2. The two boundary functors are a projective-injective pair

Nakayama duality gives natural perfect pairings

[
\operatorname{Hom}*{\mathcal B}(P,X)
\times
\operatorname{Hom}*{\mathcal B}(X,I)
\longrightarrow k.
\tag{2.1}
]

These pairings identify the annihilator of (W_{\mathcal B}(X)) exactly.

## Proposition 2.1

For every (X\in\mathcal B),

[
\boxed{
D W_{\mathcal B}(X)
\cong
\frac{\operatorname{Hom}_{\mathcal B}(X,I)}
{[\operatorname{Proj}\mathcal B](X,I)}.
}
\tag{2.2}
]

### Proof

If

[
h:X\to P'\to I
]

factors through a projective and (f\in W_{\mathcal B}(X)), then the first factor (X\to P') annihilates (f). Hence

[
\langle f,h\rangle=0.
]

Thus

[
[\operatorname{Proj}\mathcal B](X,I)
\subseteq
W_{\mathcal B}(X)^\perp.
]

Conversely, suppose (f\notin W_{\mathcal B}(X)). Then there is a map

[
a:X\to P'
]

to a projective such that

[
af\neq0.
]

The Nakayama pairing

[
\operatorname{Hom}(P,P')
\times
\operatorname{Hom}(P',I)
\longrightarrow k
]

is perfect. Therefore some (b:P'\to I) satisfies

[
\langle af,b\rangle\neq0.
]

Associativity of the pairing gives

[
\langle f,ba\rangle\neq0,
]

and (ba) factors through (P'). Hence the orthogonal complement is precisely the projective-factorization subspace. ∎

Let (I_{\mathrm{np}}) be the nonprojective part of (I). Since (\tau) is an equivalence between the stable and costable categories,

[
\begin{aligned}
D\widetilde W_{\mathcal B}(Y)
&\cong
\underline{\operatorname{Hom}}*{\mathcal B}
(\tau^{-1}Y,I*{\mathrm{np}})\
&\cong
\overline{\operatorname{Hom}}*{\mathcal B}
(Y,\tau I*{\mathrm{np}}).
\end{aligned}
\tag{2.3}
]

Consequently,

[
\boxed{
\widetilde W_{\mathcal B}
\cong
D,
\overline{\operatorname{Hom}}*{\mathcal B}
(-,\tau I*{\mathrm{np}}).
}
\tag{2.4}
]

Thus (V_{\mathcal B}) is projective and (\widetilde W_{\mathcal B}) is injective over the same finite (k)-linear category (\overline{\mathcal B}).

They are generally not isomorphic, and one is not simply the vector-space dual of the other. Their marked representing objects are

[
\overline P
\qquad\text{and}\qquad
\tau I_{\mathrm{np}}.
]

The coordinate pivot must move between these two boundary objects.

---

# 3. Boundary OP becomes a smaller support-spectrum identity

For (R\subseteq\Omega), put

[
\mathcal C_R
============

\operatorname{add}
\bigl(
\operatorname{Inj}\mathcal B\cup R
\bigr).
]

Then

[
\frac{V_{\mathcal B}}
{[R](P,-)}
]

has value at (X\in\Omega)

[
\frac{\operatorname{Hom}(P,X)}
{[\mathcal C_R](P,X)}.
\tag{3.1}
]

It vanishes exactly when (X\in\operatorname{Fac}\mathcal C_R). Therefore

[
\mathcal C_R\text{ is quotient-closed}
\quad\Longleftrightarrow\quad
\operatorname{supp}
\frac{V_{\mathcal B}}{[R](P,-)}
===============================

\Omega\setminus R.
\tag{3.2}
]

Conversely, every distinct quotient support of (V_{\mathcal B}) arises this way from a quotient-closed (\mathcal C_R). This is the same naturality argument as before: the zero set of a quotient functor is closed under quotient generation.

On the other side, let

[
\mathcal D_R
============

\operatorname{add}
\bigl(
\operatorname{Proj}\mathcal B
\cup\tau^{-1}R
\bigr).
]

The largest subfunctor of (W_{\mathcal B}) annihilated by all maps to (\tau^{-1}R) has support

[
\tau^{-1}(\Omega\setminus R)
]

precisely when (\mathcal D_R) is submodule-closed.

Let

[
\mathsf{QuotSupp}(V_{\mathcal B})
]

denote the set of distinct supports of quotient functors of (V_{\mathcal B}), and define

[
\mathsf{SubSupp}(\widetilde W_{\mathcal B})
]

similarly.

Since

[
|\operatorname{ind}\mathcal C_R|
================================

# s+|R|

n-|\Omega\setminus R|,
]

we obtain:

## Theorem 3.1

[
\boxed{
Q^\partial_{\mathcal B}(q)
==========================

q^n
\sum_{T\in\mathsf{QuotSupp}(V_{\mathcal B})}
q^{-|T|},
}
\tag{3.3}
]

and

[
\boxed{
S^\partial_{\mathcal B}(q)
==========================

q^n
\sum_{T\in\mathsf{SubSupp}(\widetilde W_{\mathcal B})}
q^{-|T|}.
}
\tag{3.4}
]

Therefore Boundary OP is equivalent to

[
\boxed{
\sum_{T\in\mathsf{QuotSupp}(V_{\mathcal B})}
z^{|T|}
 =======

\sum_{T\in\mathsf{SubSupp}(\widetilde W_{\mathcal B})}
z^{|T|}.
}
\tag{3.5}
]

This is a strict reduction of the ground set:

[
n
\longrightarrow
n-s.
]

It is not yet an induction on algebras, because (\overline{\mathcal B}) need not be abelian. But all boundary interaction now lives on the noninjective AR vertices.

---

# 4. One tensor controls every rank simultaneously

There is also a global formulation which does not first pass to the boundary.

Let (\mathcal E\subseteq\mathcal B) be additive. Define

[
Q_{\mathcal E}(X)
=================

\frac{\operatorname{Hom}_{\mathcal B}(P,X)}
{[\mathcal E](P,X)}.
\tag{4.1}
]

Also put

[
r_{\mathcal E}(X)
=================

\bigcap_{\substack{E\in\mathcal E\a:X\to E}}
\ker a
]

and

[
K_{\mathcal E}(X)
=================

\operatorname{Hom}*{\mathcal B}
(P,r*{\mathcal E}X).
\tag{4.2}
]

## Proposition 4.1

[
\boxed{
\mathcal E\text{ is quotient-closed}
\iff
\operatorname{supp}Q_{\mathcal E}
=================================

\operatorname{ind}\mathcal B
\setminus
\operatorname{ind}\mathcal E.
}
\tag{4.3}
]

Similarly,

[
\boxed{
\mathcal E\text{ is submodule-closed}
\iff
\operatorname{supp}K_{\mathcal E}
=================================

\operatorname{ind}\mathcal B
\setminus
\operatorname{ind}\mathcal E.
}
\tag{4.4}
]

### Reason

The equality (Q_{\mathcal E}(X)=0) means that the projective-cover maps into (X) factor through (\mathcal E), equivalently

[
X\in\operatorname{Fac}\mathcal E.
]

Similarly, (K_{\mathcal E}(X)=0) means (r_{\mathcal E}(X)=0). Since only finitely many maps are needed, this is equivalent to a monomorphism

[
X\hookrightarrow E_1\oplus\cdots\oplus E_t,
\qquad E_i\in\mathcal E,
]

and hence to

[
X\in\operatorname{Sub}\mathcal E.
]

The two systems are exact orthogonal transposes.

## Proposition 4.2

For every (X),

[
\boxed{
K_{\mathcal E}(X)^\perp
=======================

[\mathcal E](X,I)
}
\tag{4.5}
]

inside the perfect Nakayama pairing

[
\operatorname{Hom}(P,X)
\times
\operatorname{Hom}(X,I)
\longrightarrow k.
]

Consequently,

[
\boxed{
D K_{\mathcal E}(X)
\cong
\frac{\operatorname{Hom}(X,I)}
{[\mathcal E](X,I)}.
}
\tag{4.6}
]

The proof is the same separation argument as Proposition 2.1: if (f\notin K_{\mathcal E}(X)), some map (a:X\to E) satisfies (af\neq0), and Nakayama duality supplies (b:E\to I) with

[
\langle f,ba\rangle\neq0.
]

Thus the entire conjecture concerns the two flattenings of the single composition tensor

[
\operatorname{Hom}(P,X)
\otimes
\operatorname{Hom}(X,I)
\longrightarrow k.
\tag{4.7}
]

No rank occurs in this formulation.

---

# 5. A simultaneous projective-cover certificate

For each indecomposable (X), choose its projective cover

[
\pi_X:P_X\twoheadrightarrow X.
]

Define

[
\mathbb H
=========

\bigoplus_{X\in\operatorname{ind}\mathcal B}
\operatorname{Hom}(P_X,X)
]

and the distinguished coordinate space

[
\Delta
======

\bigoplus_X k\pi_X.
]

For an indecomposable (Y), put

[
L_Y
===

\bigoplus_X
[Y](P_X,X),
]

and for a subset (E),

[
L_E=\sum_{Y\in E}L_Y.
]

Also write

[
\Delta_E=\bigoplus_{X\in E}k\pi_X.
]

Then:

## Proposition 5.1

[
\boxed{
E\text{ is quotient-closed}
\iff
L_E\cap\Delta=\Delta_E.
}
\tag{5.1}
]

Indeed,

[
\pi_X\in L_E
\iff
X\in\operatorname{Fac}E.
]

Taking annihilators, this is equivalent to surjectivity of the restriction map

[
\boxed{
L_E^\perp
\twoheadrightarrow
\Delta_{E^c}^{,*}.
}
\tag{5.2}
]

Thus quotient closure is equivalent to the existence of simultaneous certificates separating all omitted projective-cover vectors.

Under the Nakayama pairings, a certificate for an omitted (X) can be represented by a map

[
h_X:X\to\nu P_X
]

such that

[
h_X,t_E(X)=0
]

but

[
\langle\pi_X,h_X\rangle\neq0.
\tag{5.3}
]

The submodule side has the transposed construction using injective-envelope vectors.

This is the exact linear system on which a principal-pivot procedure should operate. The remaining obstruction is not linear duality—linear duality is already perfect. It is converting the resulting pivot basis back into a subset of indecomposable objects.

---

# 6. A useful failure of naïve AR parking

A natural guess is to start with the ambient projectives, insert the extra vertices (R), and whenever a vertex is already occupied, move the new particle one step by (\tau^{-1}).

Even this strengthened version of the pointwise (\tau^{-1})-map is not injective.

Take

[
\mathcal B=\operatorname{mod}k(1\longrightarrow2\longrightarrow3),
]

and write ([i,j]) for the interval module.

The projectives are

[
[1,3],\quad[2,3],\quad[3,3],
]

and the injectives are

[
[1,1],\quad[1,2],\quad[1,3].
]

The noninjective vertices are

[
[2,2],\quad[2,3],\quad[3,3].
]

Both

[
\operatorname{Inj}\mathcal B\cup{[2,2]}
]

and

[
\operatorname{Inj}\mathcal B\cup{[3,3]}
]

are quotient-closed.

Under the collision rule:

* ([2,2]) is not already projective, so it remains ([2,2]);
* ([3,3]) is already projective, so it is pushed to
  [
  \tau^{-1}[3,3]=[2,2].
  ]

Thus the two distinct quotient-boundary points collapse to the same target

[
\operatorname{Proj}\mathcal B\cup{[2,2]}.
]

Therefore the pivot must remember more than AR-orbit occupancy. It must remember which morphism or which simple defect caused a collision. This is exactly the extra information carried by the factorization matrices in Section 5.

---

# 7. The defect forced by a missing submodule

Return to the exact structures

[
\mathcal E_R,
\qquad R\subseteq\Omega,
]

with

[
\operatorname{Inj}(\mathcal E_R)
================================

# \mathcal I_R

\operatorname{add}
(\operatorname{Inj}\mathcal B\cup R)
]

and

[
\operatorname{Proj}(\mathcal E_R)
=================================

# \mathcal P_R

\operatorname{add}
\bigl(
\operatorname{Proj}\mathcal B\cup\tau^{-1}R
\bigr).
]

Suppose (\mathcal I_R) is quotient-closed. Then, as established earlier,

[
\operatorname{gldim}(\mathcal B,\mathcal E_R)\leq1.
\tag{7.1}
]

Now suppose (\mathcal P_R) is not submodule-closed. Choose an indecomposable

[
L\notin\mathcal P_R
]

and a monomorphism

[
u:L\hookrightarrow P^0,
\qquad
P^0\in\operatorname{add}\mathcal P_R.
]

Let

[
\eta_u:
0\longrightarrow L
\xrightarrow{u}
P^0
\longrightarrow N
\longrightarrow0
\tag{7.2}
]

be the ambient short exact sequence.

## Proposition 7.1

The sequence (\eta_u) is not an (\mathcal E_R)-conflation.

### Proof

Suppose it were an (\mathcal E_R)-conflation. For any (Y), the associated long exact sequence contains

[
\operatorname{Ext}^1_{\mathcal E_R}(P^0,Y)
\longrightarrow
\operatorname{Ext}^1_{\mathcal E_R}(L,Y)
\longrightarrow
\operatorname{Ext}^2_{\mathcal E_R}(N,Y).
]

The first term is zero because (P^0) is (\mathcal E_R)-projective. The last term is zero by heredity. Hence

[
\operatorname{Ext}^1_{\mathcal E_R}(L,Y)=0
]

for every (Y), so (L) is (\mathcal E_R)-projective. This contradicts (L\notin\mathcal P_R). ∎

The defect category of (\mathcal B) is finite length. With the convention indexing simple defects by the starts of the almost split sequences

[
0\longrightarrow X
\longrightarrow E_X
\longrightarrow\tau^{-1}X
\longrightarrow0,
]

the exact structure (\mathcal E_R) corresponds to the Serre subcategory generated by

[
{S_X\mid X\in\Omega\setminus R}.
]

Since (\eta_u\notin\mathcal E_R), its defect has at least one composition factor

[
S_Z
\qquad\text{with }Z\in R.
\tag{7.3}
]

Call such an (S_Z) an **active defect** of the missing submodule (u).

---

# 8. The forced coordinate exchange

Because all ambient projectives already belong to (\mathcal P_R), the missing object (L) is nonprojective. Therefore

[
\tau L\in\Omega.
]

Moreover,

[
\tau L\notin R,
]

since otherwise

[
L=\tau^{-1}(\tau L)
]

would already belong to (\mathcal P_R).

For an active defect (Z\in R), define

[
\boxed{
R'
==

\bigl(R\setminus{Z}\bigr)
\cup
{\tau L}.
}
\tag{8.1}
]

Then

[
|R'|=|R|,
\tag{8.2}
]

and the relative projective boundary changes by

[
\boxed{
\mathcal P_{R'}
===============

\operatorname{add}
\left(
\left(
\operatorname{ind}\mathcal P_R
\setminus{\tau^{-1}Z}
\right)
\cup{L}
\right).
}
\tag{8.3}
]

Thus the only coordinate exchange compatible with adding the missing submodule (L) and preserving rank is:

[
\boxed{
\tau^{-1}Z
\rightsquigarrow
L.
}
\tag{8.4}
]

On the exact-structure side, this is the exchange

[
\boxed{
\text{restore the AR defect }S_Z,
\quad
\text{remove the AR defect }S_{\tau L}.
}
\tag{8.5}
]

This is precisely a simple-heart or HRS-type pivot in the finite defect category.

The rank preservation is no longer conjectural: every local defect move is visibly one-for-one.

---

# 9. The radical-square-zero example is one defect slide

For

[
\Lambda
 =======

k(0\longrightarrow1\longrightarrow2)/(\text{length-two path}),
]

the noninjective vertices are

[
S_1,\quad S_2,
]

with

[
\tau S_0=S_1,\qquad
\tau S_1=S_2.
]

The quotient-admissible boundary point is

[
R={S_1}.
]

Its relative projectives contain

[
\tau^{-1}S_1=S_0
]

but not (S_1). The missing submodule is the monomorphism

[
S_1\hookrightarrow M_{01}.
]

Its exact sequence is the almost split sequence

[
0\longrightarrow S_1
\longrightarrow M_{01}
\longrightarrow S_0
\longrightarrow0.
]

The active defect is (S_{S_1}). Formula (8.1) gives

[
R'
==

{S_2}.
]

Correspondingly,

[
S_0=\tau^{-1}S_1
\rightsquigarrow
S_1=\tau^{-1}S_2.
]

The new projective boundary is submodule-closed. Thus the previously mysterious move

[
{S_1}\longmapsto{S_2}
]

is exactly “slide the omitted AR defect one step through the bad monomorphism.”

---

# 10. The exact remaining theorem

The remaining issue is not finding the form of a pivot. Its form is forced by (8.1). The issue is choosing an active composition factor (S_Z) so that the pivot remains inside the hereditary locus and can be iterated coherently.

A sufficient theorem is now the following.

## Active-defect straightening lemma

Let (R\subseteq\Omega) satisfy:

[
\mathcal I_R\text{ is quotient-closed}.
]

If (\mathcal P_R) is not submodule-closed, choose a canonical minimal monomorphism

[
L\hookrightarrow P^0,
\qquad P^0\in\operatorname{add}\mathcal P_R,
\quad L\notin\mathcal P_R.
]

Then there is an active defect (S_Z), (Z\in R), such that for

[
R'=(R\setminus{Z})\cup{\tau L}
]

the following hold:

1. (\mathcal E_{R'}) is hereditary.
2. A radical-filtration defect potential strictly decreases.
3. Transposed elimination identifies the reverse exchange from (R') to (R).
4. Repeating the operation terminates at (R^\dagger) for which
   [
   \mathcal P_{R^\dagger}
   \text{ is submodule-closed}.
   ]
5. Starting from the submodule side and using the dual epimorphism defects recovers (R).

If this lemma holds, then

[
R\longmapsto R^\dagger
]

is a bijection and

[
|R^\dagger|=|R|
]

because every step is an exchange. Therefore

[
Q^\partial_{\mathcal B}(q)
==========================

S^\partial_{\mathcal B}(q).
]

The subquotient-hull decomposition then gives

[
R_Q(A,q)=R_S(A,q).
]

So strong OP would follow directly; there is no separate rank argument left.

---

# 11. Why the radical filtration is the natural termination device

Choose bases of all morphism spaces compatible with

[
\operatorname{rad}\mathcal B
\supseteq
\operatorname{rad}^2\mathcal B
\supseteq\cdots\supseteq0.
]

Because (\mathcal B) is representation-finite,

[
\operatorname{rad}^N\mathcal B=0
]

for some (N).

The defect of a missing monomorphism has a finite Loewy filtration. A plausible canonical rule is:

1. choose the lexicographically first missing indecomposable (L);
2. choose a minimal left (\mathcal P_R)-approximation (L\to P^0);
3. take the active defect occurring in the highest possible radical layer;
4. perform (8.1).

Transposition reverses the radical layers because of

[
\langle ba,h\rangle
===================

\langle a,hb\rangle.
]

Thus the natural candidate potential is the lexicographically ordered vector of active-defect multiplicities by radical layer.

What remains unproved is the crucial monotonicity assertion: after the Schur complement, no new active defect may appear in a higher layer. At corank two this is the ordinary mesh rotation. At corank three, the path–fork and shortcut-triangle calculation is exactly the verification of this assertion when two layers interact.

At arbitrary rank, the issue is the same assertion for a larger defect matrix; it is not a new classification problem for every rank.

---

# 12. Current position

The global route now has the following form:

[
\boxed{
\begin{array}{c}
\text{quotient-closed boundary subcategories}\
\Updownarrow\
\text{quotient supports of a projective functor }V_{\mathcal B}
\text{ on }\overline{\mathcal B}
\end{array}}
]

and

[
\boxed{
\begin{array}{c}
\text{submodule-closed boundary subcategories}\
\Updownarrow\
\text{submodule supports of an injective functor }
\widetilde W_{\mathcal B}
\text{ on }\overline{\mathcal B}.
\end{array}}
]

These functors are linked by Nakayama orthogonality, and every target-side failure forces the coordinate exchange

[
R\longmapsto
(R\setminus{Z})\cup{\tau L}.
]

The naïve AR-vertex dynamics is insufficient, but the full defect remembers exactly which (Z) must be eligible. The only unresolved point is the active-defect selection/confluence theorem.

So the proof has been reduced to one all-rank local statement in a finite-length defect category:

[
\boxed{
\text{simple HRS pivots chosen from active defects preserve heredity
and admit a decreasing, transpose-invariant normal form.}
}
]

That is now the most concrete rank-independent target.

## Proposed ledger changes

- None directly. This source installment requires coordinator audit; consolidate only through the later audit and synchronization package.
