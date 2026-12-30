# Web-assisted advance: one tilting–cotilting object and one hereditary mutation problem

I did not find or seek a paper about OP itself. The useful literature instead supplies two ambient structures that fit our reductions unexpectedly well:

1. the **projective quotient algebra**, where the entire module category (\operatorname{mod}A) becomes the summands of one tilting–cotilting module;
2. the **morphism category of projectives**, where the projective-dimension-two obstruction becomes an ordinary kernel inside a hereditary exact category.

These lead to a sharper rank-independent target. They do not yet give the final coordinate-stability lemma, so this is not a complete proof of OP.

---

## 1. The projective-quotient realization

Put

[
G=\bigoplus_{X\in\operatorname{ind}(\operatorname{mod}A)}X.
]

Let (\mathsf B=\mathsf B_A) be the projective quotient algebra of (A), and let

[
c:\operatorname{mod}A\longrightarrow\operatorname{mod}\mathsf B
]

be its intermediate-extension functor. Define

[
C=c(G)=\bigoplus_{X\in\operatorname{ind}(\operatorname{mod}A)}C_X,
\qquad
C_X=c(X).
]

Crawley-Boevey and Sauter prove that:

* (c) is fully faithful;
* (c) preserves monomorphisms and epimorphisms;
* (\mathsf B) has global dimension at most two;
* (C) is both tilting and cotilting;
* (\operatorname{End}_{\mathsf B}(C)^{\operatorname{op}}) is the Auslander algebra of (A);
* and
  [
  \operatorname{Gen}C\cap\operatorname{Cogen}C
  ============================================

  \operatorname{Add}C.
  ]

In fact, (\operatorname{Gen}C), a common middle perpendicular category, and (\operatorname{Cogen}C) form a strong TTF triple. 

For (E\subseteq\operatorname{ind}(\operatorname{mod}A)), set

[
G_E=\bigoplus_{X\in E}X,
\qquad
C_E=c(G_E)=\bigoplus_{X\in E}C_X.
]

### Theorem 1.1: Saturation inside (C)

For every (E),

[
\boxed{
c\bigl(\operatorname{Fac}_A G_E\bigr)
=====================================

\operatorname{Gen}_{\mathsf B}(C_E)\cap\operatorname{add}C
}
\tag{1.1}
]

and

[
\boxed{
c\bigl(\operatorname{Sub}_A G_E\bigr)
=====================================

\operatorname{Cogen}_{\mathsf B}(C_E)\cap\operatorname{add}C.
}
\tag{1.2}
]

Here, on the left, (c) is applied objectwise.

### Proof

Suppose (X\in\operatorname{Fac}_A G_E). There is an epimorphism

[
G_E^m\twoheadrightarrow X.
]

Since (c) preserves epimorphisms and finite direct sums,

[
C_E^m\twoheadrightarrow c(X),
]

so (c(X)\in\operatorname{Gen}C_E\cap\operatorname{add}C).

Conversely, let (c(X)\in\operatorname{Gen}C_E\cap\operatorname{add}C). Then there is an epimorphism

[
C_E^m\twoheadrightarrow c(X).
]

By full faithfulness, this morphism is (c(f)) for a unique map

[
f:G_E^m\longrightarrow X.
]

The idempotent-restriction functor (e:\operatorname{mod}\mathsf B\to\operatorname{mod}A) is exact and satisfies (ec\simeq\operatorname{id}). Applying (e) shows that (f) is epic. Hence (X\in\operatorname{Fac}G_E).

The submodule statement is dual, using preservation and reflection of monomorphisms. ∎

It follows immediately that

[
\boxed{
E\text{ is quotient-closed}
\iff
\operatorname{Gen}(C_E)\cap\operatorname{add}C
==============================================

\operatorname{add}C_E,
}
\tag{1.3}
]

while

[
\boxed{
E\text{ is submodule-closed}
\iff
\operatorname{Cogen}(C_E)\cap\operatorname{add}C
================================================

\operatorname{add}C_E.
}
\tag{1.4}
]

Therefore:

[
\boxed{
R_Q(A,q)=
\sum_{\substack{E\subseteq\operatorname{ind}A\
\operatorname{Gen}(C_E)\cap\operatorname{add}C=\operatorname{add}C_E}}
q^{|E|}
}
\tag{1.5}
]

and

[
\boxed{
R_S(A,q)=
\sum_{\substack{E\subseteq\operatorname{ind}A\
\operatorname{Cogen}(C_E)\cap\operatorname{add}C=\operatorname{add}C_E}}
q^{|E|}.
}
\tag{1.6}
]

This is a useful change in viewpoint:

> OP is the equality between the Gen-self-saturated and Cogen-self-saturated summands of one distinguished tilting–cotilting module (C).

The two families now live inside the same Boolean set of summands of (C), and inside the same strong TTF triple.

---

## 2. The category (\operatorname{add}C) is image-closed

There is a small but important consequence of

[
\operatorname{Gen}C\cap\operatorname{Cogen}C=\operatorname{add}C.
]

Let

[
f:C_0\longrightarrow C_1,
\qquad C_0,C_1\in\operatorname{add}C.
]

Then (\operatorname{Im}f) is:

* a quotient of (C_0), hence belongs to (\operatorname{Gen}C);
* a submodule of (C_1), hence belongs to (\operatorname{Cogen}C).

Therefore

[
\boxed{\operatorname{Im}f\in\operatorname{add}C.}
\tag{2.1}
]

So (\operatorname{add}C) is closed under all matrix images in (\operatorname{mod}\mathsf B).

Define two closure operators on the set of indecomposable summands of (C):

[
\operatorname{cl}_{+}(E)
========================

{X\mid C_X\in\operatorname{Gen}C_E},
\tag{2.2}
]

and

[
\operatorname{cl}_{-}(E)
========================

{X\mid C_X\in\operatorname{Cogen}C_E}.
\tag{2.3}
]

Then

[
R_Q(A,q)=\sum_{\operatorname{cl}*{+}(E)=E}q^{|E|},
\qquad
R_S(A,q)=\sum*{\operatorname{cl}_{-}(E)=E}q^{|E|}.
\tag{2.4}
]

The projective-quotient construction has therefore placed both closure systems inside one image-closed tilting–cotilting category. This is stronger structure than the original additive category (\operatorname{mod}A), although it does not yet force the two fixed-point enumerators to agree.

---

# 3. A genuine dimension-one reduction

Return to the Auslander algebra

[
\Gamma=\operatorname{End}_A(G)^{\operatorname{op}}.
]

For (E\subseteq\operatorname{ind}(\operatorname{mod}A)), put

[
B_E=\Gamma/\Gamma e_E\Gamma.
]

We proved earlier that every pair

[
(B_E,e_E\Gamma)
]

is a support-(\tau)-tilting pair.

Let

[
P_1^R(E)
\xrightarrow{d_E^R}
P_0^R(E)
\twoheadrightarrow B_E
\longrightarrow0
\tag{3.1}
]

be a minimal projective presentation of the right (\Gamma)-module (B_E).

Consider the exact category

[
\mathscr P(\Gamma)
]

of morphisms between finitely generated projective right (\Gamma)-modules. This is a hereditary exact category. Recent work of Hafezi, Nasr-Isfahani and Wei gives a bijection between support-(\tau)-tilting pairs over (\Gamma) and tilting objects in (\mathscr P(\Gamma)); moreover, tilting and cotilting objects coincide there. ([arXiv][1])

The tilting object corresponding to ((B_E,e_E\Gamma)) is

[
\mathbf T_E^R
=============

\left(
P_1^R(E)\xrightarrow{d_E^R}P_0^R(E)
\right)
\oplus
(e_E\Gamma\longrightarrow0)
\oplus
(\Gamma\xrightarrow{1}\Gamma).
\tag{3.2}
]

Its ordinary kernel, viewed as a (\Gamma)-module, is

[
\begin{aligned}
\ker\mathbf T_E^R
&\cong
\ker d_E^R
\oplus e_E\Gamma\
&\cong
\Omega_\Gamma^2(B_E)\oplus e_E\Gamma.
\end{aligned}
\tag{3.3}
]

Consequently:

### Theorem 3.1: Surplus-free kernel criterion

[
\boxed{
E\text{ is quotient-closed}
\iff
\ker\mathbf T_E^R\cong e_E\Gamma.
}
\tag{3.4}
]

In other words, (E) is quotient-closed exactly when the kernel of the coordinate tilting object has no surplus summand beyond its prescribed boundary projective (e_E\Gamma).

Dually, in (\mathscr P(\Gamma^{\operatorname{op}})), let

[
\mathbf T_E^L
=============

\left(
P_1^L(E)\xrightarrow{d_E^L}P_0^L(E)
\right)
\oplus
(\Gamma e_E\longrightarrow0)
\oplus
(\Gamma\xrightarrow{1}\Gamma).
\tag{3.5}
]

Then

[
\boxed{
E\text{ is submodule-closed}
\iff
\ker\mathbf T_E^L\cong\Gamma e_E.
}
\tag{3.6}
]

Thus OP has become:

> In the right and left coordinate Boolean families of tilting–cotilting objects in hereditary exact morphism categories, the surplus-free kernels have the same Hamming-weight distribution.

This is more than another (\operatorname{Ext}^2)-reformulation. The obstruction now lives in homological dimension one: it is an ordinary kernel inside a hereditary exact category.

---

# 4. What componentwise duality does

There is a contravariant exact duality

[
(-)^*=\operatorname{Hom}_\Gamma(-,\Gamma):
\mathscr P(\Gamma)
\longrightarrow
\mathscr P(\Gamma^{\operatorname{op}}).
\tag{4.1}
]

Because tilting and cotilting coincide in these morphism categories, ((\mathbf T_E^R)^*) is again tilting. But it is generally not a left coordinate object.

Explicitly,

[
(\mathbf T_E^R)^*
\cong
\left(
(P_0^R(E))^*
\xrightarrow{(d_E^R)^*}
(P_1^R(E))^*
\right)
\oplus
(0\longrightarrow\Gamma e_E)
\oplus
(\Gamma\xrightarrow1\Gamma).
\tag{4.2}
]

If (E) is quotient-closed, then (d_E^R) is monic, and hence ((d_E^R)^*) is epic. The duality therefore turns the monomorphism presentation into an epimorphism presentation and changes

[
(e_E\Gamma\to0)
\quad\text{into}\quad
(0\to\Gamma e_E).
]

There is, however, a canonical conflation in the morphism category:

[
0\longrightarrow
(P\longrightarrow0)
\longrightarrow
(P\xrightarrow1P)
\longrightarrow
(0\longrightarrow P)
\longrightarrow0.
\tag{4.3}
]

Thus each boundary summand (0\to\Gamma e_X) can be rotated, through the projective-injective object (\Gamma e_X\xrightarrow1\Gamma e_X), into the desired form (\Gamma e_X\to0).

This is precisely the correction missing from ordinary transpose. The boundary rotation is one-for-one, so it naturally preserves the number of selected boundary vertices. The difficulty is what happens simultaneously to the nontrivial presentation block

[
(P_0^R(E))^*\longrightarrow(P_1^R(E))^*.
]

After reduction and removal of contractible summands, that block must become the minimal projective presentation of another **coordinate quotient**.

---

# 5. The exact remaining lemma

Let

[
\mathfrak A_R
=============

{\mathbf T_E^R\mid E\subseteq\operatorname{ind}A}
]

and

[
\mathfrak A_L
=============

{\mathbf T_E^L\mid E\subseteq\operatorname{ind}A}.
]

These are two coordinate Boolean families of tilting objects.

The mutation and completion machinery now available for hereditary (0)-Auslander exact categories includes Bongartz completions, mutation of rigid/tilting subcategories, and a bijection between tilting subcategories and complete cotorsion pairs. 

Separately, twin-rigid theory identifies suitable admissible-image-and-extension-closed subcategories with pairs consisting of an Ext-progenerator and an Ext-injective cogenerator. This gives a natural framework in which the dual presentation can be normalized by replacing its Ext-progenerator with the corresponding Ext-injective cogenerator. ([arXiv][1])

What those general results do **not** establish is that the normalized object returns to the coordinate Boolean family.

The sufficient statement is now:

## Coordinate twin lemma

For every (E) satisfying

[
\ker\mathbf T_E^R\cong e_E\Gamma,
]

perform the following operations:

1. componentwise projective duality;
2. the canonical boundary rotations (4.3);
3. Bongartz/cotorsion normalization in
   (\mathscr P(\Gamma^{\operatorname{op}}));
4. minimalization by deleting contractible projective-injective summands.

Then the result is

[
\mathbf T_F^L
]

for a unique subset (F), and:

[
\ker\mathbf T_F^L\cong\Gamma e_F,
\tag{5.1}
]

[
|F|=|E|,
\tag{5.2}
]

and repeating the construction over (\Gamma^{\operatorname{op}}) recovers (E).

This lemma would give a rank-preserving bijection

[
E\longmapsto F
]

between quotient-closed and submodule-closed subsets and hence prove OP.

---

# 6. The remaining obstruction is idempotent-support stability

The support-(\tau)-tilting/tilting-object bijection says that every normalized tilting object corresponds to some support-(\tau)-tilting pair

[
(M,P).
]

To be a left coordinate object, it must satisfy much more:

[
P\cong\Gamma e_F,
\tag{6.1}
]

and

[
M\cong
\Gamma/\Gamma e_F\Gamma
\tag{6.2}
]

with the same idempotent (e_F).

Thus the substantive missing assertion can be stated very narrowly:

> After duality and canonical cotorsion normalization, the annihilator of the module part is generated by exactly the primitive idempotents occurring in the projective part.

Equivalently,

[
\operatorname{ann}_\Gamma(M)=\Gamma e_F\Gamma
]

and (M) is the full regular module of the corresponding quotient algebra, not merely an arbitrary module supported away from (e_F).

I will call this the **idempotent-support stability lemma**.

The low-corank calculations already proved are its first cases:

* one omitted boundary object: the canonical conflation (4.3);
* two objects: one AR-mesh rotation;
* three objects: path–fork compensation and shortcut-triangle cancellation.

At higher corank, the same statement concerns simultaneous cotorsion normalization of larger presentation blocks.

---

# 7. Why the projective-quotient form may prove the missing lemma

The projective-quotient realization gives a second description of exactly the same coordinate issue.

A subset (E) is quotient-closed precisely when

[
\operatorname{Gen}C_E\cap\operatorname{add}C
============================================

\operatorname{add}C_E.
]

The canonical cotorsion normalization of the dual presentation should replace the Gen-self-saturated summand (C_E) by the Ext-injective cogenerator of the corresponding image-closed category. The desired endpoint is coordinate precisely when that cogenerator is another summand (C_F) of the **same** basic module (C), rather than a new indecomposable module outside (\operatorname{add}C).

Here the strong TTF identity

[
\operatorname{Gen}C\cap\operatorname{Cogen}C
============================================

\operatorname{add}C
]

is potentially decisive: any normalized object that can be shown simultaneously to lie in (\operatorname{Gen}C) and (\operatorname{Cogen}C) is automatically coordinate, namely a summand of (C).

This suggests a concrete proof target stronger than merely tracking annihilators:

## Bistability lemma

Show that every indecomposable summand produced by the cotorsion normalization of a Gen-self-saturated (C_E) lies both in

[
\operatorname{Gen}C
\quad\text{and}\quad
\operatorname{Cogen}C.
]

Then it lies in (\operatorname{add}C), by Theorem 5.4 of Crawley-Boevey–Sauter. Coordinate realization would follow automatically. 

This may be more approachable than proving directly that an annihilator is an idempotent-generated ideal. Generation and cogeneration can be checked through the two halves of the cotorsion pair.

---

# 8. Current position

The web search did not supply a hidden theorem proving OP. It did reveal that the remaining coordinate problem belongs to a developed hereditary mutation framework.

The strongest exact reduction now is:

[
\boxed{
\begin{aligned}
E\text{ quotient-closed}
&\iff
\mathbf T_E^R
\text{ has surplus-free kernel},\
E\text{ submodule-closed}
&\iff
\mathbf T_E^L
\text{ has surplus-free kernel}.
\end{aligned}
}
]

The duality and boundary rotation are canonical. Bongartz completion and cotorsion normalization are available and reversible in the surrounding (0)-Auslander exact category. The sole unproved step is that the normalized tilting object remains in the coordinate Boolean family.

The most focused next statement is therefore:

[
\boxed{
\text{cotorsion normalization of a surplus-free coordinate object is bistable,}
}
]

because bistability forces it back into (\operatorname{add}C), hence makes it coordinate. Once this is proved, the one-for-one boundary rotations preserve (|E|), opposite normalization gives the inverse, and strong OP follows directly.

[1]: https://arxiv.org/html/2410.17965v2 "ICE-closed subcategories induced by the morphism category of projective modules"
