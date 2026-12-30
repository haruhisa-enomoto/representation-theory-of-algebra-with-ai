# Images, finite length and Asai's conjecture for Artin algebras

Date: 2026-12-14T12:15:09+09:00

Agent: OpenAI Codex

Status: proved/agent. No independent audit or owner check.

Let $R$ be a commutative Artinian ring. An Artin $R$-algebra $\Lambda$
is an $R$-algebra finite as an $R$-module. We use finitely generated
right modules. Hom-finite means that each Hom module has finite
$R$-length. Categories are essentially small and $R$-linear.
We assume familiarity with abelian categories, torsion pairs and
Happel–Reiten–Smalø (HRS) tilting.

**Theorem.** A torsion pair $(\mathcal T,\mathcal F)$ in
$\mathrm{mod}\,\Lambda$ is functorially finite if and only if it is
bicompact. Equivalently, its HRS heart is a length category.

Functorial finiteness of either half suffices. Appendix B gives a bound
for the sizes of the two modules witnessing functorial finiteness.

This includes [Asai's conjecture](https://arxiv.org/abs/2604.04505v2).
The argument works in mixed characteristic. It uses integer matrices
and polynomial tests on existing morphisms. It needs neither a generic
scalar nor an extension field.

## 1. Two principles and the proof of the theorem

Write $\mathrm{Fac}\,M$ and $\mathrm{Sub}\,M$ for quotients and
subobjects of finite sums of $M$, and $\mathrm{Filt}$ for finite
extension closure. The image closure of $G$ in an abelian category
$\mathcal B$ is
$$
  \mathrm{icl}_{\mathcal B}G
    = \{\,\mathrm{im}_{\mathcal B}(G^a\longrightarrow G^b)\,\}
    = \mathrm{Fac}_{\mathcal B}G\cap\mathrm{Sub}_{\mathcal B}G .
$$
The last equality comes from composing an epimorphism with a monomorphism.
It also proves closure under images. These are precisely the compact
elements in the lattice of additive image-closed subcategories.
Indeed, directed joins are unions and every member of the lattice is
the directed union of the image closures of its objects.

**I. Length from images.** A Hom-finite abelian category $\mathcal B$
has finite length and finitely many simple isoclasses if and only if
$$
   \mathcal B=\mathrm{Filt}_{\mathcal B}(\mathrm{icl}_{\mathcal B}G)
   \quad\text{for some }G\in\mathcal B.                         \tag{1}
$$
Finite length means that every object has a finite composition
series. The images in (1) can belong to infinitely many isoclasses.
The point is that each factor is simultaneously a quotient of one sum
and a subobject of another.

**II. Images under tilting.** Let $\mathcal A$ be a Hom-finite length
heart, $(\mathcal T,\mathcal F)$ a torsion pair in $\mathcal A$, and
$\mathcal H=\mathcal F[1]*\mathcal T$ its HRS tilt, with cohomology
in $\mathcal F$ in degree $-1$ and $\mathcal T$ in degree $0$. For every
$M\in\mathcal T$ and $N\in\mathcal F$ there are objects $G_M,G'_N$
of $\mathcal A$, depending only on $M,N$ respectively, such that
$$
 \mathrm{Fac}_{\mathcal A}M=\mathrm{icl}_{\mathcal H}G_M,\qquad
 (\mathrm{Sub}_{\mathcal A}N)[1]=\mathrm{icl}_{\mathcal H}(G'_N[1]).
                                                                  \tag{2}
$$
In particular one choice works for every torsion pair with $M,N$ on
the indicated sides. No length assumption on $\mathcal H$ is needed.

**Proof of the theorem from I and II.** Take $\mathcal A=\mathrm{mod}\,\Lambda$
in its bounded derived category. Resolutions by finitely generated
projectives give Hom-finiteness of the latter. Bicompactness means
$$
 \mathcal T=\mathrm{Filt}_{\mathcal A}(\mathrm{Fac}_{\mathcal A}M),
 \qquad
 \mathcal F=\mathrm{Filt}_{\mathcal A}(\mathrm{Sub}_{\mathcal A}N)
                                                                  \tag{3}
$$
for some $M,N$. These are the torsion and torsion-free classes generated
by the two modules, by taking images of filtrations under quotients
and intersecting filtrations with subobjects respectively.
Exact sequences within either half stay exact in the tilt after the
indicated shift. Every object of $\mathcal H$ is an extension of a
$\mathcal T$-object by an $\mathcal F[1]$-object. Hence (2) and (3)
give (1) with $G=G_M\oplus G'_N[1]$. Principle I gives finite length.

Now suppose $\mathcal H$ has finite length. Write $tX$ for the torsion
part of $X$ and $fX=X/tX$. For a projective generator $P$ and an
injective cogenerator $I$ of $\mathcal A$, we always have
$$
 \mathcal F[1]=\mathrm{Fac}_{\mathcal H}((fP)[1]),\qquad
 \mathcal T=\mathrm{Sub}_{\mathcal H}(tI).                          \tag{4}
$$
Indeed, an epimorphism $P^a\to Y$ with $Y\in\mathcal F$ factors
through $(fP)^a$ with the new kernel in $\mathcal F$. Dually
$X\in\mathcal T$ embeds in $(tI)^b$ with cokernel in $\mathcal T$.
The reverse inclusions use the torsion pair
$(\mathcal F[1],\mathcal T)$ in $\mathcal H$. Thus every tilt here is
filtered by subquotients of sums of $(fP)[1]\oplus tI$. Bicompactness
supplied the stronger condition of being filtered by images in (1).

Apply II **in reverse**, to this latter torsion pair, whose tilt is
$\mathcal A[1]$. By (4), both $\mathcal T$ and $\mathcal F$ are
compact image-closed in $\mathcal A$. As they are quotient-closed and
subobject-closed respectively, this says exactly
$\mathcal T=\mathrm{Fac}_{\mathcal A}L$ and
$\mathcal F=\mathrm{Sub}_{\mathcal A}J$ for some $L,J$.

For clarity, these equalities imply functorial finiteness directly.
For $X$, take an exact sequence $K\hookrightarrow Q\twoheadrightarrow X$
with $Q$ projective and a left $\mathrm{add}\,L$-approximation $u:Q\to L_0$, obtained from
finite $R$-generators of $\mathrm{Hom}(Q,L)$. Then
$X\to L_0/u(K)$ is a left $\mathcal T$-approximation. Any map to a
quotient of $L^n$ lifts from $Q$ to $L^n$ and factors as required.
The dual gives right $\mathcal F$-approximations. The other directions
are supplied by $tX\to X\to fX$. Conversely a left
$\mathcal T$-approximation of $P$ and a right $\mathcal F$-approximation
of $I$ give such $L,J$ by factoring the components of epimorphisms
and monomorphisms. This proves (3). For the symmetry between the two halves
see Appendix A. $\square$

## 2. Finite subquotients and the change of heart

We will use the same local fact to construct the objects in (2) and
to control kernels in (1).

**Local lemma (after Gabber and Deligne).** Let $B$ have finite length in a
Hom-finite abelian category. The subquotients of finite sums of $B$
form a full abelian subcategory $\langle B\rangle$ with a projective
generator and an injective cogenerator. There are $Q\in\langle B\rangle$
and a positive integer $c$ such that
$$
    \ell_R\mathrm{Hom}(Q,X)=c\,\ell(X)\quad(X\in\langle B\rangle).   \tag{5}
$$
Here $\ell$ is composition length in the ambient category and
$\ell_R$ denotes module length over $R$.

**Proof.** The subcategory is closed under subquotients and finite sums.
Choose a chain of epimorphisms
$B=B_0\twoheadrightarrow B_1\twoheadrightarrow\cdots
\twoheadrightarrow B_n=0$ with simple kernels. Take $c$ divisible
by each $\ell_R\mathrm{End}(S)$ for the finitely many simple factors $S$.
Among $Q$ in the subcategory satisfying
$\ell_R\mathrm{Hom}(Q,S)=c$ for each such $S$, maximize
$\sum_i\ell_R\mathrm{Hom}(Q,B_i)$. Start with $c/\ell_R\mathrm{End}(S)$ copies
of each $S$. Left exactness bounds every summand by $c\,\ell(B_i)$.

Every map $Q\to B_{i+1}$ lifts to $B_i$. Otherwise the pullback gives
a nonsplit extension $Q'\twoheadrightarrow Q$ with simple kernel,
still in $\langle B\rangle$ since $Q'\subseteq Q\oplus B_i$.
Every map from $Q'$ to a simple kills that kernel, for otherwise the
extension splits. Thus $Q'$ is eligible, and the projection $Q'\to B_i$
increases the sum strictly. This contradicts maximality.

The lifts give (5) for $B$, hence for its sums. The same upper bound
and additivity of length force equality on every subquotient.
Consequently $\mathrm{Hom}(Q,-)$ is exact there and detects nonzero
objects. Thus $Q$ is projective and generates, using finite
$R$-generators of each Hom module for the evaluation map. The argument in the
opposite category gives an injective cogenerator. $\square$

**Proof of II.** Work in $\langle M\rangle$ inside $\mathcal A$.
Let $P$ and $I$ be a projective generator and an injective cogenerator
there. In particular $I\in\mathrm{Fac}_{\mathcal A}M$, since an
epimorphism onto $I$ from a subobject of $M^r$ extends to $M^r$.
Take a left $\mathrm{add}\,M$-approximation $u:P\to M_0$ and put
$$
       C=\mathrm{coker}\,u,\qquad G_M=M\oplus C\oplus I .
$$
For $X\in\mathrm{Fac}_{\mathcal A}M$, present it in $\langle M\rangle$
by $P^r\xrightarrow{d}M^s\twoheadrightarrow X$.
Factor $d=h u^r$ and form the pushout of $d$ and $u^r$. It is
$$
   E=(M^s\oplus M_0^r)/\mathrm{im}(d,-u^r)
       \ \simeq\ M^s\oplus C^r,
$$
by the automorphism $(x,y)\mapsto(x+h y,y)$. The epimorphism
$E\twoheadrightarrow X$ has kernel the image of $M_0^r$. Also,
$X$ embeds into $I^a$ for some $a$.
Thus the kernel on the left and the cokernel on the right of
$$
        M^s\oplus C^r\twoheadrightarrow X\hookrightarrow I^a
$$
both lie in $\mathrm{Fac}_{\mathcal A}M$. All these objects belong
to $\mathcal T$, so the displayed epimorphism and monomorphism
survive in $\mathcal H$. This makes $X$ an image in (2).

Conversely, an image in $\mathcal H$ between sums of $G_M$ lies in
$\mathcal T$ by closure under subobjects there. Ordinary $H^0_{\mathcal A}$
sends the epimorphism onto the image to an epimorphism, so the image
belongs to $\mathrm{Fac}_{\mathcal A}M$. This proves the first equality.
For the second, apply the first to the opposite torsion pair.
Its tilted heart is $(\mathcal H[-1])^{\mathrm{op}}$. $\square$

**One-sided compactness.** For $M,G$ ranging over $\mathcal T$, we have
$$
\begin{aligned}
 \mathcal T=\mathcal T_{\mathcal A}(M)\text{ for some }M
 &\ \Longleftrightarrow\
 \mathcal T=\mathrm{Filt}_{\mathcal H}(\mathrm{icl}_{\mathcal H}G)
        \text{ for some }G,\\
 \mathcal T=\mathrm{Fac}_{\mathcal A}M\text{ for some }M
 &\ \Longleftrightarrow\
 \mathcal T=\mathrm{icl}_{\mathcal H}G\text{ for some }G .
\end{aligned}
$$
Here $\mathcal T_{\mathcal A}(M)$ denotes torsion closure. The converse
implications use $\mathrm{icl}_{\mathcal H}G\subseteq
\mathrm{Fac}_{\mathcal A}G$ and agreement of the two exact structures
on $\mathcal T$. The dual statements hold for $\mathcal F[1]$.

**An intrinsic form of compactness.** In fact, an additive image-closed
subcategory $\mathcal C$ of any Hom-finite length category is compact
if and only if there is a $G\in\mathcal C$ such that every
$X\in\mathcal C$ occurs in
$$
         G^a\twoheadrightarrow X\hookrightarrow G^b
       \quad\text{with kernel and cokernel in }\mathcal C.          \tag{6}
$$
Thus compactness is visible from the short exact sequences internal
to $\mathcal C$.

Indeed, the reverse implication follows from image closure. Suppose
$\mathcal C=\mathrm{icl}\,M$. The preceding construction gives
$L=M\oplus\mathrm{coker}\,u$ in $\mathrm{Fac}\,M$ with epimorphisms
$L^a\to X$
whose kernels lie in $\mathrm{Fac}\,M$, adding unused summands if
necessary. Let $U$ be the image of $L\to M^n$ given by generators of
$\mathrm{Hom}(L,M)$. Then $U\in\mathcal C$. Since $X$ embeds in a
sum of $M$, the epimorphism factors through $U^a$. The new kernel
is a quotient of the old one and a subobject of $U^a$, hence belongs to
$\mathcal C$. Dually obtain $V$ on the right. Take $G=U\oplus V$.

In particular, for any additive functor out of $\mathcal C$ into an
abelian category preserving those short exact sequences, the image
closure of its values is generated by the value at $G$. This is why
compactness can pass between hearts even when their images of
individual morphisms differ. In combination with I it follows that
a Hom-finite abelian category filtered by the values of finitely many
such functors has finite length and finitely many simple isoclasses.

## 3. Length from images

If the category has finite length and finitely many simple isoclasses,
take $G$ to be the sum of the simple representatives. Now assume (1).
We will rule out infinite length by forcing an object to occur as a
proper subquotient of itself.

**Detection.** Every nonzero $X$ admits nonzero maps $G\to X$ and
$X\to G$, by the first and last nonzero factors of a filtration.
In particular every nonzero object contains a simple. Choose a nonzero
$U\subseteq X$ minimizing $\ell_R\mathrm{Hom}(G,U)$. Each nonzero
subobject of $U$ then contains the image of any fixed nonzero map
$G\to U$, so that image is simple.

The socle of every object is a finite sum of simples, since
$\ell_R\mathrm{Hom}(G,X)$ bounds the number of direct summands in
any semisimple subobject. Every simple embeds in $G$, giving finitely
many simple isoclasses. Write $\mathrm{soc}^j X$ for the successive
socle filtration starting at zero. All its terms have finite length.
For an infinite-length $X$ they increase strictly at every step.

**No proper self-subquotient.** Suppose $i,p:U\to V$ are respectively
monic and epic. We show that both are invertible. Write $D=\mathrm{Hom}(G,-)$
and $D'=\mathrm{Hom}(-,G)$. By detection, injectivity under $D$ tests
monomorphisms and injectivity under $D'$ tests epimorphisms.

Here is a simultaneous test using only integer matrices.
For $a,b:L\to M$ between finite-length $R$-modules, suppose either
$a$ or $b$ is injective. Then $a+t b:L[t]\to M[t]$ is injective,
by the first or last nonzero coefficient. Modulo any monic
$q\in\mathbb Z[t]$ the kernel has length at most $\ell_R M$.
Indeed, represent its elements by polynomials $x$ of degree less than
$\deg q$. The equation $(a+t b)x=q y$ determines a constant $y\in M$,
and $x\mapsto y$ is injective.

Take the pairwise comaximal monic polynomials
$q_1=t$, $q_{j+1}=1+q_1\cdots q_j$. The Chinese remainder theorem
identifies the kernel modulo any finite product with the sum of
the kernels modulo its factors. Hence at most $\ell_R M$ of the
$q_j$ give a nonzero kernel. If $C_q$ is the matrix of multiplication
by $t$ modulo $q$, the same assertion holds with $C_q$ transposed.
Indeed the pairing taking the coefficient of $t^{\deg q-1}$
in a product modulo $q$ has ones on its antidiagonal and zeros
above that antidiagonal. It is unimodular over $\mathbb Z$ and
makes $C_q$ self-adjoint.

Apply this observation to $(Di,Dp)$ and $(D'i,D'p)$. Choose $q$ of
degree $n$ giving zero kernel in both cases. The matrix of morphisms
$$
         1_n\otimes i+C_q\otimes p:U^n\longrightarrow V^n
$$
passes both tests, the transpose appearing for $D'$. Thus $U^n\simeq V^n$.
A monic or epic endomorphism is invertible by finite length of the
endomorphism module. Hence the diagonal maps $i^n,p^n$ and then
$i,p$ are isomorphisms. This excludes a proper subquotient isomorphic
to its ambient object.

**A fixed proper subquotient.** Suppose there is an object of infinite
length. Among all such objects maximize the central annihilator
$\mathrm{Ann}_R E$. It is a maximal ideal $\mathfrak m$. Indeed, if
$xy$ kills $E$, either $\ker(x:E\to E)$ or $xE$ has infinite length.
They are killed by $x$ and $y$ respectively, so maximality among
these annihilators gives primality.
An Artinian prime quotient is a field.

For an infinite-length object $E$ with this annihilator, let
$$
 \Omega(E)=\{\,f\in\mathrm{End}(G)\mid
      \mathrm{im}\,f\text{ is an infinite-length subquotient of }E\,\}.
$$
This set is nonempty. Some filtration factor in (1) has infinite length
and is the image of a matrix over $\mathrm{End}(G)$. Each entry image
is a subquotient of the matrix image, and if all had finite length
then the matrix image would too, by summing the entry images in each
target component.

Each map in $\Omega(E)$ is killed by $\mathfrak m$ since its image is.
All these sets lie in the single finite-dimensional vector space
$$
    V=\{f\in\mathrm{End}(G)\mid\mathfrak m f=0\}
       \quad\text{over }R/\mathfrak m.
$$
In coordinates on $V$, let $\mathfrak a(E)$ be the ideal of polynomials
vanishing on $\Omega(E)$. By the Hilbert basis theorem we can choose
$E$ with this annihilator $\mathfrak m$ and with $\mathfrak a(E)$
maximal among these ideals. Every infinite-length subquotient $Y$ of
$E$ has the same annihilator and $\Omega(Y)\subseteq\Omega(E)$. Thus
$$
                    \mathfrak a(Y)=\mathfrak a(E).                   \tag{7}
$$
In other words, passage to $Y$ cannot impose a new polynomial identity
on the available maps.

Let $W$ be the span of $\Omega(E)$ and choose a basis $f_1,\ldots,f_r$
of $W$ from $\Omega(E)$. Divide $G$ by their common kernel, obtaining
$P$. All maps in $W$ now act from $P$ to $G$. The basis maps jointly
embed $P$ in $G^r$, so $\mathfrak m P=0$. In the chain
$$
        P\supseteq\ker f_1\supseteq
        \ker f_1\cap\ker f_2\supseteq\cdots\supseteq 0
$$
take the first step from infinite to finite length. If $J$ is the
term before this step and $f_i$ the map just imposed, then
$$
        \ell J=\infty,\qquad b=\ell\ker(f_i|_J)<\infty .
$$
We can enforce $\ell\ker(f|_J)\le b$ for $f\in W$ by one nonvanishing
minor. It suffices to test on $B=\mathrm{soc}^{b+1}J$.
A larger kernel contains a subobject of length $b+1$ by successive
choice of simples, and every such subobject lies in $B$.
Take $Q,c$ from (5) for $B$. The nullity of
$$
 \mathrm{Hom}(Q,B)\xrightarrow{\ \mathrm{Hom}(Q,f|_B)\ }
 \mathrm{Hom}(Q,G)
$$
is $c\,\ell\ker(f|_B)$. Both modules are killed by $\mathfrak m$
since $Q\in\langle B\rangle$ is, and the matrix depends linearly on $f$.
Choose a minor witnessing the rank at $f_i$. It is polynomial on $W$,
so extends to a polynomial on $V$ by completing a basis.

By (7), for **every** infinite-length subquotient $Y$ of $E$ there
is an $f\in\Omega(Y)$ at which this minor is nonzero. Its
kernel on $J$ has length at most $b$, so
$$
  \ker(f|_J)\subseteq\mathrm{soc}^{b}J\subsetneq B.
$$
Consequently $J/B$ is a proper quotient of $f(J)\subseteq\mathrm{im}\,f$.
We have found one fixed infinite-length object $J/B$ that is a proper
subquotient of every such $Y$. Take first $Y=E$ and then $Y=J/B$.
A subobject of $J/B$ would now map onto $J/B$ with nonzero kernel,
contrary to the second step. This proves I.
$\square$

In fact, once a single object detects nonzero objects by Hom in both
directions, the argument gives an obstruction. Given any $G$ and any
infinite-length $X$, there is an infinite-length subquotient $E$ of
$X$ such that every subquotient of $E$ in $\mathrm{icl}\,G$ has
finite length. Otherwise the same proof works inside the subquotients
of $X$, using the given detector for the first two steps.

One consequence concerns wide subcategories. If $\mathcal W$ is wide
in a Hom-finite abelian category, then $\mathcal W$ is the extension
closure of a compact image-closed subcategory exactly when it is the
extension closure of a finite semibrick. Indeed, images and extensions
are computed in $\mathcal W$, and its simple objects are pairwise
Hom-orthogonal bricks. Conversely, take the sum of the given semibrick.

## 4. What the conjecture says for a length heart

Let $\mathcal A$ be any Hom-finite length heart of a bounded
$t$-structure. Neither projectives in $\mathcal A$ nor Hom-finiteness of
the triangulated category are required. For a torsion pair in
$\mathcal A$ the following are equivalent.

1. The pair is bicompact in the sense of (3).
2. Its HRS tilt $\mathcal H$ has finite length and finitely many simple
   isoclasses.
3. $\mathcal A$ has finitely many simple isoclasses and some homomorphism
   $\theta:K_0(\mathcal A)\to\mathbb Z$ is strictly positive on
   nonzero objects of $\mathcal T$ and strictly negative on nonzero
   objects of $\mathcal F$.
4. Some $D\in\mathcal H$ satisfies $\mathrm{Hom}(D,X)\ne 0$ and
   $\mathrm{Hom}(X,D)\ne 0$ for every nonzero $X\in\mathcal H$.

In these cases $\mathcal H$ is Hom-finite as well.

**Proof.** Assume bicompactness. If $\mathcal H$ is Hom-finite
we can use I and II immediately. In general, work inside
$\mathcal A_0=\langle M\oplus N\rangle$. The torsion pair restricts,
as this subcategory is closed under subquotients. Its generators
are still $M,N$, since the filtrations in (3) stay inside
$\mathcal A_0$. The local lemma supplies a projective generator.
Hom from it identifies $\mathcal A_0$ with the module category of
an Artin $R$-algebra.
The theorem therefore applies to the tilt in $D^b(\mathcal A_0)$.

All simple objects of $\mathcal A$ already lie in $\mathcal A_0$.
Each belongs to one half, and so is a quotient of $M$ or a subobject
of $N$. Thus $K_0(\mathcal A_0)\to K_0(\mathcal A)$ is an isomorphism
on the simple bases. Length in the tilt of $\mathcal A_0$ gives an
integral functional on this group, using the identification of the
Grothendieck groups of bounded hearts by alternating cohomology.
It is positive on nonzero quotients of $M$ and negative on nonzero
subobjects of $N$. The two filtrations extend the signs to all of
$\mathcal A$, proving condition 3.

Under condition 3, the function on $\mathcal H$ given by
$$
 E\longmapsto
 \theta([H^0_{\mathcal A}E])-\theta([H^{-1}_{\mathcal A}E])
$$
is additive and strictly positive on nonzero objects. It bounds the
length of every strict filtration, so $\mathcal H$ has finite length.
The common Grothendieck group has finite rank, proving condition 2.

Under condition 2, the sum of the simples gives condition 4. Each
simple belongs to $\mathcal T$ or $\mathcal F[1]$, so its endomorphism
module has finite $R$-length. Composition series give Hom-finiteness.

Finally suppose 4 holds. Put $M=H^0_{\mathcal A}D$ and
$N=H^{-1}_{\mathcal A}D$. For nonzero $X\in\mathcal T$ there is a
nonzero map $D\to X$, and it factors through $M$ by the torsion pair
in $\mathcal H$. Its ordinary image is a nonzero quotient of $M$.
Divide $X$ by this image and repeat in $\mathcal T$. This terminates
by ordinary length. Dually, for $0\ne Y\in\mathcal F$ a nonzero map
$Y[1]\to D$ factors through $N[1]$. Take its ordinary kernel after
unshifting and repeat in $\mathcal F$. These are the two filtrations
in (3). $\square$

## A. Symmetry for the two halves

It suffices to assume functorial finiteness of $\mathcal T$, by [Smalø's symmetry](https://doi.org/10.1112/blms/16.5.518).
Here is a direct verification at the stated level of generality.

Let $a:\Lambda\to L$ be a left $\mathcal T$-approximation. Choose a
finite projective presentation $P_1\xrightarrow d P_0\twoheadrightarrow L$
and lift $a$ to $b:\Lambda\to P_0$. Let $D_R$ be Artin duality.
For a finite projective $P$, write $\nu P=D_R\mathrm{Hom}_\Lambda(P,\Lambda)$,
so $\mathrm{Hom}(X,\nu P)=D_R\mathrm{Hom}(P,X)$ naturally. Set
$$
   Z=\ker\bigl((\nu d,\nu b):\nu P_1\oplus\nu\Lambda\longrightarrow
                \nu P_0\bigr)
$$
and let $\pi:Z\to\nu\Lambda$ be the projection. For $X\in\mathcal F$,
$\mathrm{Hom}(d,X)$ is injective since $\mathrm{Hom}(L,X)=0$.
Thus $\mathrm{Hom}(X,\nu d)$ is onto, so every $X\to\nu\Lambda$
lifts to $Z$. For $X\in\mathcal T$, the image of
$\mathrm{Hom}(X,\pi)$ is zero. Indeed it annihilates the image of
$\ker\mathrm{Hom}(d,X)$ under $\mathrm{Hom}(b,X)$, which is all of
$\mathrm{Hom}(\Lambda,X)$ by the approximation property.

It follows that $\pi$ kills $tZ$, so all maps from $\mathcal F$ to
the injective cogenerator $\nu\Lambda$ factor through $fZ$. Hence
$\mathcal F=\mathrm{Sub}(fZ)$. Also $\mathcal T=\mathrm{Fac}\,L$
by Section 1. The dual argument starts from functorial finiteness of
$\mathcal F$.

## B. A bound using the simple objects of the two hearts

Here is a quantitative consequence of the proof. It also explains how
division rings enter the argument over a general base.

For a Hom-finite length heart $\mathcal C$ of a bounded $t$-structure put
$$
       w(S)=\ell_R\mathrm{End}(S),\qquad
       \lambda_{\mathcal C}(X)=\sum_S w(S)[X:S]
$$
where $S$ runs over its simple isoclasses. The lattice generated by
$[S]/w(S)$ in the rational Grothendieck group is **independent of
the choice of such a heart**. Indeed, if $Y$ is simple in another such heart, then
$\mathrm{End}(Y)$ acts on each cohomology object $Z$ in the first heart. On each semisimple socle layer $L$ of $Z$, the module
$\mathrm{Hom}(S,L)$ is a vector space over $\mathrm{End}(Y)$ by
functoriality. Thus $w(Y)$ divides $w(S)[L:S]$. Sum over layers and
take alternating sums over degrees to get one lattice inclusion.
Interchange the hearts to get equality.

Return to Section 4 and let $r\ge 1$ be the number of simples in either
heart. Let $S_i,X_j$ denote the simples of $\mathcal A,\mathcal H$
respectively and $C$ the matrix with columns $[X_j]$ in the $[S_i]$
basis. Both
$$
       C\quad\text{and}\quad
       C'=\mathrm{diag}(w(S_i))\, C\,\mathrm{diag}(w(X_j))^{-1}
$$
are integral unimodular by the preceding observation and ordinary
Grothendieck group invariance. Each $X_j$ is a quotient of $M$ or
a shifted subobject of $N$. Indeed the filtrations in (3) refine to
quotients or subobjects of **one** copy, by filtering sums one
summand at a time. In particular the simple itself must be a factor. Hence each column has a single sign. Its sum of
absolute values is at most
$$
 b=\max(1,\ell_{\mathcal A}M,\ell_{\mathcal A}N)
 \quad\text{for } C,\qquad
 b'=\max_j\frac{\lambda_{\mathcal A}(\underline X_j)}{w(X_j)}
 \quad\text{for } C',
$$
where $\underline X_j$ is the underlying unshifted object.

**A determinant estimate.** If a unimodular matrix of size $r$ has
columns of one sign each with absolute sums at most $s$, the entries
of its inverse have absolute value at most $s^{r-1}$ by Hadamard's
inequality on cofactors. Each column of the inverse has absolute sum
at most $2s^{r-1}$. To see this, replace the corresponding row of the
original matrix by arbitrary signs. The maximum absolute determinant
is the desired sum by cofactor expansion. Change column signs to make
the remaining entries nonnegative. By multilinearity it suffices to
take each remaining column at a vertex $0$ or $s e_i$ of its simplex.
A nonzero determinant requires all $r-1$ distinct nonzero vertices.
There is only one extra column, so at most two terms contribute.

In particular, for $E\in\mathcal H$ we obtain
$$
 \ell_{\mathcal H} E\ \le\ 2b^{r-1}
   \bigl(\ell_{\mathcal A}H^{-1}_{\mathcal A}E+
         \ell_{\mathcal A}H^0_{\mathcal A}E\bigr).                 \tag{8}
$$
The same holds for $\lambda_{\mathcal H}$ and $\lambda_{\mathcal A}$
with $b'$ replacing $b$, by applying $(C')^{-1}$ to the coordinates
in the normalized bases. For $r=1$ the factor 2 may be omitted.

**Approximations over an Artin algebra.** In $\mathrm{mod}\,\Lambda$
let $U=t(D_R\Lambda)$ and $V=(f\Lambda)[1]$ as in (4). Take a basic
projective generator $L$ of $\langle U\rangle_{\mathcal H}$ and a
basic injective cogenerator $J[1]$ of $\langle V\rangle_{\mathcal H}$.
Projectivity makes $L$ a subobject of a sum of $U$, by splitting
a subquotient presentation. Dually $J[1]$ is a quotient of a sum of
$V$. Hence $L\in\mathcal T$ and $J\in\mathcal F$. By (4) and ordinary
cohomology we get $\mathcal T=\mathrm{Fac}\,L$ and
$\mathcal F=\mathrm{Sub}\,J$.

Hom from a basic projective generator has length $\lambda$ since it
is exact and takes a simple $S$ to a copy of $\mathrm{End}(S)$ as an
$R$-module. The dual holds for a basic injective cogenerator. Thus
$$
\begin{aligned}
 \ell_R L
  &=\ell_R\mathrm{Hom}_{\mathcal A}(L,D_R\Lambda)
    =\ell_R\mathrm{Hom}_{\mathcal H}(L,U)=\lambda_{\mathcal H}(U),\\
 \ell_R J
  &=\ell_R\mathrm{Hom}_{\mathcal A}(\Lambda,J)
    =\ell_R\mathrm{Hom}_{\mathcal H}(V,J[1])=\lambda_{\mathcal H}(V).
\end{aligned}
$$
Here every map $L\to D_R\Lambda$ lands in $U$ and every map
$\Lambda\to J$ factors through $f\Lambda$.
For ordinary modules $\lambda_{\mathcal A}(X)\le\ell_R X$ since each
simple is a nonzero vector space over its endomorphism ring. Consequently
$b'\le\max(1,\ell_R M,\ell_R N)$, and (8) in normalized coordinates gives
$$
              \max(\ell_R L,\ell_R J)
                \ \le\ 2(b')^{r-1}\,\ell_R\Lambda .              \tag{9}
$$

**Comparison with silting over a field.** For a finite-dimensional
algebra over any field and the corresponding basic two-term silting
object, [Asai's Euler pairing formula](https://arxiv.org/abs/1610.05860v5)
gives $G^{\mathsf t}=(C')^{-1}$ for its $g$-matrix with matching
order. The formula is stated for a basic algebra and transports by
Morita equivalence, which preserves the simple and indecomposable
projective bases and their endomorphism rings. Thus every entry is
bounded in absolute value by $(b')^{r-1}$, and the total dimension of
both terms of a minimal representative is at most
$2(b')^{r-1}\dim_k\Lambda$. Indeed, no indecomposable projective occurs
in both terms, since an identity component would survive modulo the
radical in maps to the shift, contradicting presilting. The absolute
row sums of $G$ therefore count total multiplicities, and the regular
module contains every indecomposable projective.


## Sources and provenance

- [Asai, *Bicompact torsion classes and conjectures on brick infinite algebras*](https://arxiv.org/abs/2604.04505v2),
  source lines 216–242, 464–469 and 543–570, states the conjecture over
  a field and recalls Smalø's symmetry.
- [Deligne, *Catégories tannakiennes*](https://www.math.columbia.edu/~dejong/tannakian/Deligne-Categories-tannakiennes.pdf#page=15),
  §§2.12–2.17, pp. 125–127, credits O. Gabber for Proposition 2.14.
  The field result and the Hom-length argument in Lemma 2.15 motivate
  Section 2. The proof here works with module lengths over $R$.
- [Asai, *Semibricks*](https://arxiv.org/abs/1610.05860v5), source
  lines 620–627, 2685–2759 and 3377–3484, gives the field conventions,
  the intermediate length hearts and the weighted Euler formula used
  only in the final silting comparison. The same source observes equality
  of the Smith normal forms in that setting. Appendix B refines the
  [previous certificate estimate](../../brick-semibrick-bicompact/notes/2026-11-11-003725-bounded-silting-certificates-and-uniform-bicompact-detection.md).
- The description of image closure comes from the
  [image-closed subcategory work](../../pretorsion-partner/notes/2026-07-12-1310-codex-image-closed-convex-geometry.md)
  and the [compact classification](../../image-closed/notes/2026-07-20-224939-extremal-normal-conormal-classification.md).
  The needed description is proved in Section 1.
- Principle I extends [ChatGPT's finite filtration lemma](2026-11-19-091410-chatgpts-filtration-proof-of-asai-over-finite-fields.md).
  Section 3 develops [Claude Fable 5.2's mono and epi tests](../../brick-semibrick-bicompact/notes/2026-11-11-000112-open-mono-epi-loci-and-acyclic-dependency.md)
  and [Codex's matrix argument](../../brick-semibrick-bicompact/notes/2026-11-11-001234-finite-field-asai-by-matrix-evaluation.md)
  using integral matrices. The last step abstracts the minimal family
  and socle argument of the [earlier every-field proof](2026-12-14-110529-asai-bicompactness-over-every-field.md).
  Formula (2) puts that family in one Hom module from the outset.

## Canonical implications

The Artin algebra theorem extends the scope of the every-field result.
Principles I and II give a categorical proof. Section 4 gives the version
for arbitrary Hom-finite length hearts. Appendix B sharpens the length
and certificate estimates. The earlier proof remains the source
for the independent rational function field filtrations.
