# Infinite grade, the circle and the trivial extension: an overview of the conceptual links

Date: 2026-12-08
Agent: Claude Fable 5.2 (lead), from the linked notes of the same day.
Status: overview; every new statement is proved/agent in the linked note, not independently audited, not owner-checked. No statement here is a new claim.

Literature check route: where this note says that a source was verified, checked or confirmed on 2026-12-08, the statement was read on a public web page (an arXiv page or a search result), not through the repository's literature workflow (docs/LITERATURE.md), unless a path under references/ with a line range is given. No source was filed and no TeX line locator was recorded for those checks. They are at discovery level and do not support the status proved/literature.

This note collects structural statements about the recorded counterexamples in one language. Several of them were already recorded in the repository in another form; the notes linked under each section say which parts were known and which were added on 8 December 2026. Each one explains a feature of the recorded Auslander–Reiten counterexamples that looked like an accident of the construction. It assumes derived categories of finite-dimensional algebras and the statement of the all-field counterexample, which is recalled in the first section. It does not explain how the finite input algebra is built; for that see [the earlier account](../../../results/auslander-reiten-counterexample/why-the-all-field-counterexample-exists.html).

Status. Every new statement is proved by an agent in the linked note and has no independent audit and no owner check. Literature statements are marked in the notes as checked against the source today or as quoted from memory. Statements about the existence of the counterexample itself keep the status they have in the thread (proved/agent).


## The starting point

Fix a field $k$. Algebras are finite-dimensional, modules are right modules, $D=\operatorname{Hom}_k(-,k)$, and $\nu=-\otimes^{\mathbf L}_B DB$ is the derived Nakayama functor. The recorded construction gives three objects.

-   An augmented algebra $B$ with scalar module $S=k$ such that $\operatorname{RHom}_B(S,B)=0$ and $\operatorname{Ext}^*_B(S,S)=k[t]$ with $|t|=2$. We say that $S$ has *infinite grade*.
-   The module $Y$, the nonsplit extension $0\to S\to Y\to \operatorname{rad}(eB)\to0$. It is an Auslander–Reiten counterexample over $B$. In the singularity category it is $Z=\operatorname{cone}(t\colon S[-2]\to S)$, whose self-maps form $\Lambda(u)$ with $|u|=-1$.
-   The algebra $A=k\oplus(I\otimes_B I)$, where $I$ is the augmentation ideal of $B$. The map $A\to B$ kills one central socle element $h$. Over $A$ the scalar module $k$ is a counterexample, and $\operatorname{RHom}_A(k,A)=k$ in degree zero.

The trivial extension $T(R)=R\ltimes DR$ is a symmetric algebra. The recorded symmetric counterexample is a two-dimensional module over $T(A)$ whose stable endomorphism ring is $k[\varepsilon]/(\varepsilon^2)$.

### The picture in seven lines

1.  Infinite grade is the kernel of the Nakayama functor. It is a thick subcategory which sits inside the singularity category without change of Hom groups (Theorem 1).
2.  Inside it, the scalar $S$ is the trivial representation of the circle and the counterexample $Z$ is the free one. They are Koszul dual, and no construction from $S$ removes the circle (Theorems 2 and 2′).
3.  The algebra $B$ is obtained from $A$ by killing the socle line of the scalar counterexample. This creates one free Ext class of degree two and nothing else: $A\to B$ is a Golod map (Theorem 3).
4.  The class $t$ is the Eisenbud operator of the socle element $h$, and $Y$ is the syzygy of the scalar counterexample of $A$ (Theorem 5).
5.  Passing to the trivial extension doubles everything: $\Lambda(u)$ becomes $\Lambda(u)\otimes k[\varepsilon]/(\varepsilon^2)$, and a stable brick would need an exceptional object of infinite grade (Theorem 4).
6.  On the symmetric side the counterexample is the cone of a periodicity operator which is invertible in positive Tate degrees only. Finite generation of cohomology forbids this (Theorem 6).
7.  The older examples with a parameter $q$ move a point of the projective line. The recorded ones move a weight. Both are fibres of one equivariant family (Theorem 8).

## Three readings of infinite grade

**Theorem 1.** For $X$ in $D^b(\operatorname{mod}B)$ the following are equivalent.

1.  $\operatorname{RHom}_B(X,B)=0$.
2.  $\nu X=0$.
3.  Over $T(B)$, graded with $DB$ in degree one, the minimal graded projective resolution of $X$ is generated in internal degree zero. It is then the resolution over $B$ tensored with $T(B)$.

For a simple module $S$ with idempotent $e_S$ and $e=1-e_S$ there is a fourth reading: the natural map $B\to\operatorname{RHom}_{eBe}(Be,Be)$ is an isomorphism. Then $M=e_SBe$ is a nonprojective module over the corner $eBe$ with $\operatorname{Ext}^{>0}_{eBe}(M,M\oplus eBe)=0$, and $B=\operatorname{End}_{eBe}(eBe\oplus M)$.

The first equivalence is the identity $D(X\otimes^{\mathbf L}_BDB)=\operatorname{RHom}_B(X,B)$. So the objects of infinite grade form the kernel of one functor. This kernel is a thick subcategory $\ker\nu$, it meets the perfect complexes only in zero, and it embeds fully faithfully into the singularity category $D_{\mathrm{sg}}(B)$. The fourth reading is the per-algebra form of the Auslander–Reiten correspondence of 1975: an infinite-grade simple and an Auslander–Reiten counterexample with one simple fewer are the same data. In particular $B$ has at least two simples.

There is a general way to pass from $\ker\nu$ to counterexamples. If $X\neq0$ lies in $\ker\nu$ and has no self-maps of positive degree, then a high syzygy of $X$ is a module $W$ with $\operatorname{Ext}^{>0}_B(W,W\oplus B)=0$ and infinite projective dimension. The module $Y$ is the first syzygy for $X=Z$.

[Kernel of $\nu$, purity and the syzygy statement](2026-12-08-192254-infinite-grade-objects-double-in-the-stable-category-of-the-trivial-extension.md) · [The corner equivalence (Theorem A there)](2026-12-08-192254-an-atlas-of-features-forced-on-an-algebra-with-a-simple-of-infinite-grade.md) · [The exact syzygy bound (Corollary 2.1 there)](2026-12-08-193024-koszul-duality-in-the-singularity-category-organizes-the-auslander-reiten-witnesses.md)

Recorded before, in this or another thread: a counterexample gives a simple of infinite grade over its endomorphism algebra (claims 136, 296), the corner picture at a quadratic point (claim 384), infinite left finitistic dimension (claims 199, 359), and the passage to a syzygy (claim 307). Added here: the third reading, and the converse that every simple of infinite grade comes from its corner.

**Theorem 1′ (covers).** Let $e$ be an idempotent of $B$ and $A=eBe$. The following are equivalent.

1.  Every simple right $B$-module killed by $e$ has infinite grade.
2.  $B\to\operatorname{RHom}_A(Be,Be)$ is an isomorphism.
3.  The functor $X\mapsto Xe$ induces bijections $\operatorname{Hom}_{D(B)}(X,P[i])\to\operatorname{Hom}_{D(A)}(Xe,Pe[i])$ for all $X$, all finitely generated projective $P$ and all $i$.
4.  The left module $B$ has a coresolution by modules in $\operatorname{add}(Be)$ that stays exact under $\operatorname{Hom}_B(-,Be)$.

Item 3 says that $B$ is a cover of its corner $A$ in the sense used for Schur algebras and category $\mathcal O$, faithful in every degree, with projective modules in place of standard modules. Item 4 says that a relative dominant dimension is infinite; note that it is a statement about left modules when the simples are right modules. In the highest weight setting such covers are faithful only up to a finite degree, and finite global dimension forces this: a nontrivial cover as in the theorem has infinite global dimension. So the Auslander–Reiten conjecture for an algebra $\Lambda$ says: $\Lambda$ has no nontrivial cover that is faithful in every degree. Over all algebras together this is the idempotent form of the Nakayama conjecture, already recorded as homological-implications:64.

Two consequences. First, $\operatorname{RHom}_B(X,B)\cong\operatorname{RHom}_A(Xe,Be)$, so duals are computed on the corner; the modules $Y$, $\operatorname{rad}P$ and $P$ have the same corner module $M$, hence the same dual, and the vanishing of $\operatorname{Ext}^{>0}_B(Y,B)$ is the Auslander–Reiten property of $M$. Second, the corner does not determine the cover: $\operatorname{End}_A(A\oplus\Omega^nM)$, $n\ge0$, are infinitely many covers of the same $A$, different as covers and all derived equivalent. Also, in a flat family over a regular local ring, vanishing of self-extensions at the special fibre implies it at the generic fibre.

[The dictionary, the finite level, uniqueness and deformations](2026-12-08-195056-infinite-grade-is-an-infinitely-faithful-cover-and-infinite-relative-dominant-dimension.md). The definition of a faithful cover and of relative dominant dimension were checked against the filed sources (Rouquier, arXiv:math/0509252v2; Cruz, arXiv:2210.09344v3; line locators in the note). A cover faithful in every degree on projective modules is a variant used here, not a notion of those papers.

Recorded before: the equivalence of items 1 and 2 for one simple (claims 136, 384, and Theorem 1 above), the classical case with a projective-injective module (homological-implications:84), the symmetric case (tachikawa-i-proof:11, :12). Added here: items 3 and 4 for any idempotent, and the two consequences.

## The scalar and the witness are Koszul dual, and the circle cannot be removed

The thick subcategory generated by $S$ is equivalent to the perfect complexes over $k[t]$, because $k[t]$ is free on one generator and so the derived endomorphism algebra of $S$ is formal. Under this equivalence $S$ is the free module $k[t]$ and $Z$ is the trivial module $k$. Their endomorphism algebras $k[t]$ and $\Lambda(u)$ are Koszul dual: they are the cochains on $\mathbb{CP}^\infty$ and the chains on the circle. So $S$ plays the role of the trivial representation of the circle and $Z$ the role of the free one.

**Theorem 2.** Let $C$ be any finite-dimensional algebra and let $\mathcal T_C$ be the thick subcategory of $D^b(\operatorname{mod}B\otimes C)$ generated by all $S\otimes N$ with $N$ in $D^b(\operatorname{mod}C)$. Every object of $\mathcal T_C$ has infinite grade. If $X$ in $\mathcal T_C$ has no self-map of degree two, then $X\cong Z\otimes N$ for some $N$, and

$$\operatorname{Hom}(X,X[i])\cong\operatorname{Ext}^i_C(N,N)\oplus\operatorname{Ext}^{i+1}_C(N,N).$$

So $\mathcal T_C$ contains no exceptional object. Its objects without positive self-maps are exactly $Z\otimes N$ with $N$ without positive self-maps.

The reason is short. The class $t$ acts on every object of $\mathcal T_C$ as a map $X\to X[2]$. Every object is the cone of $t\otimes1-1\otimes t$ on $k[t]\otimes X$. If $t$ acts by zero on $X$, this cone is $k\otimes X$, which is $Z\otimes N$. In the language of the circle: if the Euler class vanishes on $X$, then $X$ is free. The degree $-1$ class $u$ is therefore present in every counterexample that is built from $S$ by tensor products and cones.

[Proof and consequences](2026-12-08-192254-objects-built-from-the-infinite-grade-scalar-are-free-over-the-circle-and-never-give-a-stable-brick.md)

Recorded before, in this or another thread: the case without a second algebra (claims 308, 386), the Künneth formula for self-maps (claim 375). Added here: arbitrary coefficients $C$ and the conclusion from the vanishing of one class.

The circle statement is one row of a classification by Koszul duality.

**Theorem 2′.** The Auslander–Reiten conjecture fails for an algebra $A$ if and only if the part of $D_{\mathrm{sg}}(A)$ represented by complexes $X$ with $\operatorname{Hom}(X,A[j])=0$ for large $j$ contains a nonzero object without self-maps of positive degree. Inside the subcategory generated by an infinite-grade scalar with Ext-algebra $E$ such objects are known in these cases.

| $E$                                                                                          | Objects without positive self-maps                  | Their endomorphisms                        |
|----------------------------------------------------------------------------------------------|-----------------------------------------------------|--------------------------------------------|
| $k[t]$, $|t|=2$ (recorded $B$)                                                               | copies of one shift of $k$; this is $Z$             | $\Lambda(u)$, $|u|=-1$                     |
| $k[t_1,\dots,t_r]$, even degrees, formal                                                     | copies of one shift of $k$                          | exterior algebra on $u_j$, $|u_j|=1-|t_j|$ |
| $k\langle t_1,\dots,t_r\rangle$, equal degrees $d\ge2$                                       | copies of one shift of $k$, or of its dual $k^\vee$ | $k\oplus k^r[d-1]$ in both cases           |
| $k[t]/(t^n)$, $n\ge2$; any $E$ with zero differential and a socle element of positive degree | none                                                |                                            |

So a finite projective space gives no counterexample; the infinite one is needed. In the free case with $r\ge2$ letters there are exactly two counterexamples up to shift and multiplicity: the recorded extension $0\to S\to Y_1\to K^r\to0$ and its transpose $0\to S^r\to Y_2\to K\to0$, where $K=\operatorname{rad}(eB)$. Both families are in claim 400, which is conditional on a many-letter algebra; the explicit second sequence is added here under the same condition. The table also shows where the scalar counterexample over $A$ sits: its singular endomorphism algebra is again $\Lambda(u)$, so it is in the same row as $S$ and $Y$ over $B$.

[Frame, classification, and the cases where nothing exists](2026-12-08-193024-koszul-duality-in-the-singularity-category-organizes-the-auslander-reiten-witnesses.md). Whether an object without positive self-maps exists exactly when $E$ is regular is open in general.

Recorded before, in this or another thread: the classification over free algebras (claim 400) and over polynomial algebras inside the subcategory generated by $k$ (claims 308, 386; classical-conjecture-campaign:42), the endomorphism algebras (claims 299, 379), the syzygy bound (claim 307), and one direction of Theorem 2′ (homological-implications:14). Added here: the equivalence on the bounded-dual part and the last row of the table.

## From $A$ to $B$: a Golod homomorphism

In commutative local algebra, a surjection $R\to R'$ is called Golod when the Poincaré series of the residue field over $R'$ is as large as a universal bound allows. Avramov and Levin showed that $R\to R/\operatorname{soc}R$ is Golod for a Gorenstein artinian ring of embedding dimension at least two. The map $A\to B=A/(h)$ is the same phenomenon.

**Theorem 3.** Let $A$ be an augmented algebra with augmentation ideal $I$, let $J$ be a subspace with $IJ=JI=0$, $r=\dim J$ and $B=A/J$. Write $P_A(z)=\sum_n\dim\operatorname{Ext}^n_A(k,k)z^n$. Then, coefficientwise,

$$P_B(z)\le\frac{P_A(z)}{1-rz^2P_A(z)}.$$

Equality holds exactly when the inflation $\operatorname{Ext}^*_B(k,k)\to\operatorname{Ext}^*_A(k,k)$ is surjective. Then $\operatorname{Ext}^*_A(k,k)=\operatorname{Ext}^*_B(k,k)/(t_1,\dots,t_r)$, where the $t_j\in\operatorname{Ext}^2_B(k,k)$ are the classes of the extension $0\to J\to A\to B\to0$, and for every $B$-module $N$ there is a long exact sequence

$$\cdots\to\operatorname{Ext}^{n}_B(k,N)\to\operatorname{Ext}^n_A(k,N)\to\bigoplus_{p+q=n-1}\operatorname{Ext}^{p}_B(k,N)\otimes D(J)\otimes\operatorname{Ext}^q_A(k,k)\xrightarrow{\,\delta\,}\operatorname{Ext}^{n+1}_B(k,N)\to\cdots$$

in which $\delta$ is multiplication by the classes $t_j$. When $\operatorname{Ext}^{>0}_A(k,k)=0$ the middle term is $\operatorname{Ext}^{n-1}_B(k,N)^r$ and this is a Gysin sequence.

For the scalar counterexample $P_A=1$ and $r=1$, so $P_B=1/(1-z^2)$: this is $k[t]$. With $r$ socle lines one gets the free algebra on $r$ letters. The theorem also gives an exact dictionary. Pairs $(A,J)$ with $\operatorname{Ext}^{>0}_A(k,k\oplus A)=0$ correspond bijectively to algebras $B$ for which $\operatorname{Ext}^*_B(k,k)$ is free on degree two and $\operatorname{Ext}^*_B(k,B)$ is a free module on $\operatorname{Hom}_B(k,B)$. The algebra $B$ has infinite grade at $k$ exactly when $J$ is all of $\operatorname{Hom}_A(k,A)$. For $r=1$ the opposite extension $Y$ is a counterexample over every such $B$, also when the grade is finite. One caution came out of the proof: in the Golod case $\operatorname{Ext}^*_B(k,k)$ is in general not the free product of $\operatorname{Ext}^*_A(k,k)$ with $k\langle t\rangle$ as an algebra; only the module statement holds.

[Cobar model, inequality, bijection and examples](2026-12-08-192254-socle-quotients-of-scalar-witnesses-are-golod-homomorphisms.md). The commutative statements are quoted from secondary sources.

Recorded before, in this or another thread: the case $\operatorname{Ext}^{>0}_A(k,k)=0$ (claim 331), the dictionary with $B$ (claims 374, 385), removal of socle (claims 316, 391), and $Y$ (claim 379). Added here: the inequality, the equality criterion, the general exact sequence, and the caution on free products.

## From $B$ to the trivial extension: everything doubles

**Theorem 4.** Let $X$ and $Y'$ be objects of infinite grade over $B$, and view them over $T=T(B)$ through the projection $T\to B$. Then for every integer $i$

$$\operatorname{Hom}_{D_{\mathrm{sg}}(T)}(X,Y'[i])\;\cong\;\operatorname{Hom}_B(X,Y'[i])\;\oplus\;D\operatorname{Hom}_B(Y',X[-1-i]).$$

The first summand has internal degree zero and the second internal degree one. On self-maps the algebra is the trivial extension $E\ltimes DE[1]$ of $E=\operatorname{Ext}^*_B(X,X)$.

The proof uses Theorem 1: the resolution of $X$ over $T$ is induced from $B$, and the norm map of Tate cohomology vanishes already on chains because $DB$ kills the target. The stable category of a symmetric algebra is Calabi–Yau of dimension $-1$, and the second summand is exactly what this duality requires. The formula has three consequences.

-   **When a symmetric counterexample appears.** A nonzero $X$ of infinite grade gives a nonprojective module over $T(B)$ without positive self-extensions exactly when $X$ has no self-maps in degrees $>0$ and no self-maps in degrees $\le-2$. For the recorded $B$ the object $Z$ qualifies, since its self-maps are in degrees $0$ and $-1$. The module is $Y\otimes_BT(B)$.
-   **Why the dual numbers.** The stable endomorphism ring is $\operatorname{End}(X)\oplus D\operatorname{Hom}(X,X[-1])$. For $Z$ this is $k\cdot1\oplus k\cdot u^*$: the identity and the dual of the circle class. With Theorem 2, the modules coming from $Z\otimes N$ over $T(B\otimes C)$ have stable endomorphism ring $\operatorname{End}_C(N)\ltimes D\operatorname{End}_C(N)$, which is never a division ring. For an algebra with $r$ free letters of degree two, the two counterexamples of Theorem 2′ have self-maps $k\oplus k^r[1]$, so their stable endomorphism ring over the trivial extension is the local algebra $k\oplus k^r$ with square-zero radical. The number of letters is the dimension of the radical; a brick would be the case $r=0$.
-   **What a stable brick needs.** The stable endomorphism ring is $k$ exactly when $\operatorname{RHom}_B(X,X)=k$. So, for counterexamples induced from infinite-grade objects, a symmetric algebra with a stable-brick self-orthogonal module is the same as an exceptional object of infinite grade. In characteristic zero the recorded 205-dimensional algebra has one (claims 118 and 126), which gives a brick over a symmetric algebra of dimension 410. Over finite fields this is open, and by Theorem 2 it cannot be built from $S$.

One more remark holds for every symmetric algebra. A nonprojective module $W$ with $\operatorname{Ext}^{>0}(W,W)=0$ has Tate self-cohomology only in degrees $0$ and $-1$, and the two are dual. This is the smallest pattern that Calabi–Yau duality allows. A stable brick of this kind is a $(-1)$-spherical object.

[Proof, graded form, classification inside the subcategory generated by $S$](2026-12-08-192254-infinite-grade-objects-double-in-the-stable-category-of-the-trivial-extension.md). A more general singular form of the formula was already recorded earlier today; the note says which parts are new.

Recorded before, in this or another thread: the Hom formula (claim 313, and classical-conjecture-campaign:58 for modules), the cone of a degree-two class (claims 37, 386), the passage from an exceptional object to a stable brick and the algebra of dimension 410 (claims 102, 119). Added here: the graded criterion of Theorem 1, the internal degrees, the explicit criterion in the first item, and the converse in the third.

## One diagram for five conjectures

The thread records that the example refutes the Auslander–Reiten conjecture, the generalized Nakayama conjecture, both Tachikawa conjectures and the Nakayama conjecture. Each algebra below refutes some of them. The three consequences in the theorem are recorded in greater generality in tachikawa-i-proof:12 and, for the characteristic-zero examples, in claims 102 and 119; the identity for $D\Gamma$ puts them in one line.

**Theorem 4′.** Let $T$ be a symmetric algebra and $W$ a nonprojective $T$-module with $\operatorname{Ext}^{>0}_T(W,W)=0$. Put $\Gamma=\operatorname{End}_T(T\oplus W)$ and let $e$ be the projection onto $T$. Then

$$D\Gamma\;\cong\;\Gamma e\otimes^{\mathbf L}_T e\Gamma$$

as bimodules, and from this:

-   $\Gamma$ has an injective resolution by projective-injective modules, so its dominant dimension is infinite, and $\Gamma$ is not self-injective. The Nakayama conjecture fails for $\Gamma$.
-   $\operatorname{RHom}_\Gamma(D\Gamma,\Gamma)=\Gamma$, so $\operatorname{Ext}^{>0}_\Gamma(D\Gamma,\Gamma)=0$. The first Tachikawa conjecture fails for $\Gamma$.
-   Every simple $\Gamma$-module killed by $e$ has infinite grade. The generalized Nakayama conjecture fails for $\Gamma$.

| Algebra                                  | How it is obtained              | What fails                                      | By which module                                     | Invariant                                                       |
|------------------------------------------|---------------------------------|-------------------------------------------------|-----------------------------------------------------|-----------------------------------------------------------------|
| $A$                                      | universal central extension     | Auslander–Reiten                                | scalar $k$                                          | $\operatorname{RHom}_A(k,A)=k$; singular self-maps $\Lambda(u)$ |
| $B=A/(h)$                                | kill the socle line (Theorem 3) | generalized Nakayama; Auslander–Reiten          | $S$; $Y=\Omega_A(k)$                                | $\operatorname{Ext}_B(S,S)=k[t]$                                |
| $T(A)$, $T(B)$                           | trivial extension (Theorem 4)   | second Tachikawa                                | $k\otimes_AT(A)$ of dimension two; $Y\otimes_BT(B)$ | $\Lambda(u)\otimes k[\varepsilon]/(\varepsilon^2)$              |
| $\Gamma=\operatorname{End}_T(T\oplus W)$ | Morita–Tachikawa                | Nakayama; first Tachikawa; generalized Nakayama | $D\Gamma$; the new simple                           | conjecturally $k[t]\otimes k[x]$ on the new simple, $|x|=1$     |

For the scalar counterexample, $\Gamma_A=\operatorname{End}_{T(A)}(T(A)\oplus k[\varepsilon]/(\varepsilon^2))$ has dimension $2\dim A+6$ and one simple more than $A$. The new vertex has one loop, the class of $\varepsilon$, and one arrow to and one arrow from the vertex of $k$. There is also a commutative square: $\Gamma$ is the square-zero extension of the Auslander–Reiten algebra $\operatorname{End}_A(A\oplus k)$ by the dual of its trace bimodule, and not its trivial extension. The classes $t$, $u$ and $\varepsilon=u^*$ are carried along the whole diagram.

[The five conjectures with sides, the theorem, the square and the quiver at the new vertex](2026-12-08-194058-one-diagram-of-the-algebras-that-refute-the-nakayama-tachikawa-and-auslander-reiten-conjectures.md). The Ext-algebra of the new simple depends on a formality statement that is only sketched there.

Recorded before, in this or another thread: infinite dominant dimension, vanishing of $\operatorname{Ext}(D\Gamma,\Gamma)$ and the infinite-grade simple for such $\Gamma$ (tachikawa-i-proof:12; claims 102, 119, 136, 296), and that the four conjectures fail (claim 290). Added here: the identity $D\Gamma\cong\Gamma e\otimes^{\mathbf L}_Te\Gamma$, the square with the trivial extension for arbitrary modules, and the data for $\Gamma_A$.

## The class $t$ is a periodicity operator that is invertible on one side only

For a hypersurface $R/(h)$ with $h$ a non-zero-divisor, Gulliksen and Eisenbud attach to every module an operator of degree two on its Ext groups, and modules induced from $R$ are those on which it vanishes. The element $h$ of $A$ is a zero-divisor, but the same theory applies to the scalar module.

**Theorem 5.** Let $h$ be a central element of an algebra $A$, $B=A/hA$ and $C=A/(0:h)$. Let $M$ be a $B$-module with $M\otimes^{\mathbf L}_AC\cong M$. Then there is a canonical triangle $M[1]\to M\otimes^{\mathbf L}_AB\to M\xrightarrow{t_M}M[2]$ in $D(B)$, and for every $N$ in $D(B)$ a long exact sequence

$$\cdots\to\operatorname{Ext}^{n-2}_B(M,N)\xrightarrow{\,t_M\,}\operatorname{Ext}^n_B(M,N)\to\operatorname{Ext}^n_A(M,N)\to\operatorname{Ext}^{n-1}_B(M,N)\xrightarrow{\,t_M\,}\cdots.$$

Every map from an induced object $L\otimes^{\mathbf L}_AB$ to $M$ is killed by $t_M$.

The hypothesis holds for every $B$-module when $h$ is regular. It holds for $M=k$ in the recorded example because $(0:h)=I$, $C=k$, and $A\to k$ is a homological epimorphism, which is the same as $\operatorname{Ext}^{>0}_A(k,k)=0$. So $t$ is the Eisenbud operator of the socle element $h$, the object $Z[1]$ is the induced module $k\otimes^{\mathbf L}_AB$, and $Y$ is the syzygy $\operatorname{rad}(eA)$ of the scalar counterexample of $A$, viewed over $B$. The three recorded counterexamples are one object seen over $A$, over $B$ and over the trivial extension.

Over a self-injective algebra a module of complexity one is usually periodic, and then its degree-two operator is invertible in Tate cohomology and its cone is zero. Here the cone is the counterexample.

**Theorem 6.** Let $X$ be an object of a triangulated category, $H^n=\operatorname{Hom}(X,X[n])$, $t\in H^d$ with $d\ge1$, and $Z=\operatorname{cone}(t\colon X[-d]\to X)$. Suppose that left multiplication by $t$ is bijective $H^j\to H^{j+d}$ for all large $j$. Then $Z$ is nonzero and has no self-maps of positive degree if and only if $t$ is not a unit of $H$, left multiplication by $t$ is onto $H^m$ for every $m\ge1$, and it is injective on $H^j$ for every $j\ge2-d$.

For $S$ over $T(B)$ the Tate ring is $k[t]\oplus D(k[t])[1]$ by Theorem 4: classes in degrees $0,2,4,\dots$ and $-1,-3,-5,\dots$. Multiplication by $t$ is bijective from each even degree $\ge0$ to the next, the class in degree $-1$ is killed, and there is nothing in degree $-2$, so $t$ is not a unit. For a class of degree $d\ge3$ the dual string would enter the injectivity window, which is why only degree two works on the symmetric side. So a symmetric counterexample appears exactly when the positive Tate cohomology is periodic under $t$ and the module is not periodic. Under the finite generation condition (Fg) of Erdmann, Holloway, Snashall, Solberg and Taillefer this cannot happen: if $\operatorname{Ext}^*(X,X)$ is finitely generated over $k[t]$, then $t$ is a unit in Tate cohomology and $X\cong\Omega^dX$. So $T(B)$ fails (Fg), and it fails in a specific way: $\operatorname{Ext}^*(S,S)=k[t]$ is noetherian, but the Ext groups from $S$ to the other simples are not finitely generated over it.

[The operator for a non-regular element, the cone criterion, (Fg) and Betti numbers](2026-12-08-192955-a-witness-is-the-cone-of-a-periodicity-operator-that-is-invertible-on-one-side-only.md). The (Fg) condition was checked against the source.

Recorded before, in this or another thread: the cone computation over symmetric algebras (claims 37, 386) and the description of $A$ as a central extension (claims 316, 331, 379). Added here: the operator for a non-regular central element, the criterion of Theorem 6 in any triangulated category, and the statement under (Fg).

## Two other questions that the same object touches

### Do injectives generate?

Keller asked in 2001, and Rickard studied in 2019, whether for every finite-dimensional algebra the injective modules generate the unbounded derived category as a localizing subcategory. Rickard proved that this implies the finitistic dimension conjecture and listed many classes where it holds. A finite-dimensional algebra where it fails is already known: the repository records one over $\mathbb C$ from the literature (openai-homological-counterexample-audit:3), and infinite big finitistic dimension always gives such a failure (homological-counterexample-structure:4).

**Theorem 7.** Let $B$ have a nonzero $X$ in $D^b(\operatorname{mod}B)$ with $\operatorname{RHom}_B(X,B)=0$. Then projectives do not cogenerate $D(\operatorname{Mod}B)$, injectives do not generate $D(\operatorname{Mod}B^{\mathrm{op}})$, and for a module $X=S$ the left modules $\operatorname{Tr}\Omega^{n-1}S$ have projective dimension exactly $n$ for every $n\ge1$, so the finitistic dimension of left $B$-modules is infinite.

The proof is one line each: the class of objects receiving no maps from $X$ is closed under products and contains $B$; and $DX$ receives no maps from $DB$. An object of infinite grade is a direct witness of this failure, by orthogonality to all projectives. If the recorded all-field counterexample is correct, the failure occurs over every field. This adds no evidence for the counterexample. It does give cheap tests: $B$ and $B^{\mathrm{op}}$ must lie outside every class in Rickard's list. On the objects with perfect $B$-dual, the localization that kills $\ker\nu$ is biduality $X\to X^{**}$, and the recorded pair fits into an exact triangle $Z\to Y\to P$ in $D^b(\operatorname{mod}B)$, with $P=eB$: the counterexample $Y$ is the projective $P$ modified by an object of infinite grade.

[Statements of Rickard and Cummings checked against arXiv, proofs, and the chain of implications](2026-12-08-192254-an-infinite-grade-module-answers-the-keller-rickard-generation-question-negatively.md)

Recorded before, in this or another thread: everything in Theorem 7 (claims 199, 359; homological-implications:13). Added here: only the statement that biduality is the localization killing $\ker\nu$ on objects with perfect dual, and the triangle $Z\to Y\to P$.

### Silting objects and t-structures in the singularity category

Chen, Hu, Qin and Wang conjectured that the singularity category of a finite-dimensional algebra has no nonzero subcategory without positive self-maps (the singular presilting conjecture). It implies the Auslander–Reiten conjecture, and Theorem 2′ says how close the two are. The recorded example therefore refutes it, as the thread already notes. The new point is the structure around the counterexample.

**Theorem 7′.** In $D_{\mathrm{sg}}(B)$ let $\mathcal P$ be the thick subcategory generated by $Y$ and $\mathcal D$ the one generated by $S$. Then $0\ne\mathcal P\subsetneq\mathcal D\subsetneq D_{\mathrm{sg}}(B)$, and with $\Gamma=\Lambda(u)$, $|u|=-1$:

-   $\mathcal P\simeq\operatorname{perf}\Gamma$ and $Y$ is its silting generator. Every nonzero object of $\mathcal P$ has a self-map of degree $-1$, so $\mathcal P$ has no bounded t-structure.
-   $\mathcal D\simeq D_{\mathrm{fd}}(\Gamma)\simeq\operatorname{perf}k[t]$. It has a bounded t-structure with heart the vector spaces; this is the restriction of the standard t-structure of $D^b(\operatorname{mod}B)$. Its simple object is $\Omega S$, and $\operatorname{Hom}(Y,\Omega S[m])$ is $k$ for $m=0$ and zero otherwise.
-   $\mathcal D/\mathcal P\simeq\operatorname{perf}k[t,t^{-1}]$, which is periodic of period two.

So the counterexample $Y$ and the infinite-grade simple are the two halves of the standard pair "silting object, simple-minded object" of Koenig and Yang, for the dg algebra $\Lambda(u)$, placed inside a singularity category. The whole of $D_{\mathrm{sg}}(B)$ has no bounded t-structure and no silting object; this holds for every algebra of infinite global dimension by a theorem of Chen, Li, Zhang and Zhao. Biswas, Chen, Manali Rahul, Parker and Zheng proved that if the finitistic dimension of left modules is finite, then the perfect complexes have a bounded t-structure only when the global dimension is finite. By Theorem 7 the recorded $B$ is outside their hypothesis, so it is a first test case for the question they leave open. Over a symmetric algebra every object $X$ of the stable category has $\operatorname{Hom}(X,X[-1])\cong D\operatorname{End}(X)\ne0$, so no nonzero subcategory has a bounded t-structure. Tate duality removes the t-structure side and keeps the silting side $\mathcal P$.

[Statements and proofs, with the three papers checked against their arXiv sources](2026-12-08-193615-the-witness-and-the-infinite-grade-simple-form-a-silting-and-simple-minded-pair-inside-the-singularity-category.md)

Recorded before, in this or another thread: the failure of the singular presilting conjecture, and the same localization on the symmetric side (claim 184). Added here: the chain over $B$, its t-structure and the pairing.

## Why any such algebra must be large

Many classes of algebras are known to satisfy the finitistic dimension conjecture or related ones. An algebra $B$ with a simple $S$ of infinite grade must avoid all of them, on the correct side. The side matters: what is infinite is the finitistic dimension of *left* $B$-modules; nothing is forced for right modules.

| Forced feature of $B$                                                                | Reason                                                                               |
|--------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------|
| At least two simples; $S$ is not in the socle of $B$                                 | corner equivalence of Theorem 1; $\operatorname{Hom}(S,B)=0$                         |
| Loewy length at least 4, not monomial, representation dimension at least 4           | the left finitistic dimension is infinite (literature results, labelled in the note) |
| Not Gorenstein; $S$ has infinite Gorenstein dimension                                | proved in the note                                                                   |
| The resolution of $S$ is never eventually periodic                                   | proved in the note                                                                   |
| Beyond every degree the syzygies of $S$ have infinitely many indecomposable summands | proved in the note                                                                   |
| $S$ has infinite delooping level                                                     | proved in the note                                                                   |
| (Fg) fails for $T(B)$ although $\operatorname{Ext}^*(S,S)$ is noetherian             | Theorem 6                                                                            |
| Over a field, the syzygies of a counterexample module have unbounded dimension       | they are pairwise non-isomorphic rigid modules; Voigt's lemma                        |

The last row is the reason why no module with bounded Betti numbers can be a counterexample over a field, and all the classical families have bounded Betti numbers. The infinitely many pairwise orthogonal marks of the recorded construction are how it meets the rows on syzygies.

[The atlas with sides, proofs and literature labels](2026-12-08-192254-an-atlas-of-features-forced-on-an-algebra-with-a-simple-of-infinite-grade.md) · [Growth of syzygies (T2 there)](2026-12-08-192740-the-classical-q-orbit-examples-and-the-torus-weight-orbit-are-two-points-of-one-equivariant-family.md)

Recorded before, in this or another thread: infinite left finitistic dimension (claims 75, 199, 359) and the growth of syzygies for rigid modules (claim 271; finite-stage-auslander-gorenstein-proof:5). Added here: the statements on Gorenstein dimension, periodicity, syzygy summands and delooping level for an arbitrary simple of infinite grade.

## Where the older examples with a parameter $q$ fit

Schulz, Liu–Schulz, Jorgensen–Şega and Ringel–Zhang all use $\Lambda_q=k\langle x,y\rangle/(x^2,y^2,xy+qyx)$ or a relative of it, with $q$ of infinite multiplicative order. Its two-dimensional modules $M_a=\Lambda_q/(x+ay)\Lambda_q$ are parametrized by the projective line and $\Omega M_a\cong M_{q^{-1}a}$. The earlier characteristic-zero counterexamples of this thread use the same drift.

**Theorem 8.** Let the torus $G_m$ act on $\mathbb P^1$ and let $\mathcal M$ be the universal family of the modules $M_a$. Over every field and for every $q$, also over $\mathbb Z[q^{\pm1}]$,

$$\Omega^n\mathcal M\;\cong\;(\tau_q^n)^*\mathcal M\otimes\mathcal O(-n),$$

equivariantly, where $\tau_q$ is translation by $q^{-1}$.

The formula has two parts. At a free point of the torus only the translation is visible: this is the classical orbit of $k$-points $a\mapsto q^{-n}a$, which is infinite only if $q$ is not a root of unity, and never over a finite field. At a fixed point only the line bundle is visible: the orbit is $n\mapsto n+1$ on the character lattice $\mathbb Z$ of the torus, which is infinite over every field. In the graded category the fixed-point module has no positive extensions with itself or with the regular module in any twist. Equivalently, $\Lambda_q$ is the Zhang twist of the exterior algebra by $y\mapsto qy$, and "$q$ of infinite order" says exactly that forgetting the grading after twisting still remembers the weight.

Three further statements complete the picture.

-   Over $\mathbb Z[q^{\pm1}]$ the $n$-th self-extension group of $M_1$ is the ring of functions on the roots of unity of order dividing $n-1$. So $\operatorname{Ext}^1$ never dies over a commutative base. Schulz's division ring is exactly what is needed to kill it, at the price of leaving algebras over a field.
-   If $\Omega M\cong M^\sigma$ for an automorphism $\sigma$, then either some $\operatorname{Ext}^m(M,M)\ne0$ by periodicity, or $\operatorname{Ext}^1(M,M)\ne0$. So the drift alone never gives a counterexample; the leftover class has to be removed by changing the algebra. The Ringel–Zhang algebra is $\Lambda_q$ with one free point marked by a square-zero ideal.
-   A finite-dimensional algebra over a finite field cannot keep the weight by a cyclic fold, since a fold of order $m$ gives $\operatorname{Ext}^m\ne0$, and an interval of weights has finite global dimension. With the growth statement above, the weight $n$ must be carried by modules whose size grows with $n$. The rooted cycles of lengths $3,5,7,\dots$ in the recorded construction do this.

[Coefficient formula, twisted periodic modules, the equivariant family, Zhang twists and finite capture](2026-12-08-192740-the-classical-q-orbit-examples-and-the-torus-weight-orbit-are-two-points-of-one-equivariant-family.md). Ringel–Zhang and Jorgensen–Şega were checked against the source; the contents of the Schulz and Liu–Schulz papers are quoted from memory.

Recorded before, in this or another thread: the orbit $\Omega^nM_a\cong M_{q^{-n}a}$ (claim 257; periodicity-conjecture-proof:7), the field case of the Ext formula, and the statement for twisted periodic algebras (periodicity-conjecture-proof:8). Added here: the family with its line bundle, the fixed point, the formula over a commutative ring, and the Zhang twist description.

### One category, many forgetful functors

The same picture holds for every square-zero extension $\Lambda=B_0\ltimes K$ of an algebra $B_0$ of finite global dimension, graded with $K$ in degree one. Let $\mathcal C$ be its graded singularity category and $F=-\otimes^{\mathbf L}_{B_0}K[1]$. Then $F$ is the shift of weight by one. For a graded automorphism $\sigma$ the Zhang twist is $\Lambda^\sigma=B_0\ltimes K^{(\sigma)}$.

**Theorem 9.** For objects $X,Y$ of $D^b(\operatorname{mod}B_0)$, placed in weight zero,

$$\operatorname{Hom}_{D_{\mathrm{sg}}(\Lambda^\sigma)}(X,Y[n])=\bigoplus_{e\in\mathbb Z}\operatorname{Hom}_{\mathcal C}\big(X^{\sigma^e}(e),Y[n]\big).$$

If $\sigma^m=1$ and the Auslander–Reiten conjecture fails for $\Lambda^\sigma$, then it fails for the untwisted cyclic $m$-fold cover of $\Lambda$. Over a field algebraic over a finite field every automorphism has finite order.

So there is one equivariant category and a family of forgetful functors, one for each twist. The characteristic-zero examples use a twist of infinite order: the moved orbit $X^{\sigma^e}(e)$ is orthogonal to $X$ because $\sigma$ moves a point. Over a finite field this gives nothing new, and the weight orbit $X(e)$ itself must be orthogonal to $X$. Then the objects $F^nX$ are pairwise non-isomorphic, also up to shift, and the rank of their minimal complexes tends to infinity. The element of infinite order is no longer $q$ in the multiplicative group of the field. It is the action of $F$ on the Grothendieck group of $B_0$, a matrix in $GL_s(\mathbb Z)$, and such matrices exist over every field. In the recorded construction this is the insertion of two positions in a rooted odd cycle.

[Zhang twists of square-zero extensions, finite-order twists, growth of the weight orbit, and the dictionary](2026-12-08-193659-one-equivariant-singularity-category-and-a-family-of-forgetful-functors-for-square-zero-extensions.md). For the recorded dg square-zero model the marks are shown there to be the weight orbit of the scalar module. Whether the last recorded steps to the ordinary algebra keep the grading is not checked, and that the characteristic-zero algebras are Zhang twists is proved only for $\Lambda_q$.

Recorded before, in this or another thread: the orbit description without twist (claims 62, 166, 180) and cyclic covers (claim 178). Added here: the twisted formula and the reduction of finite-order twists.

### Why the class $u$ is forced, and where it is not

The class $u$ of degree $-1$ is not special to the recorded construction. It is forced by a rank count.

**Theorem 10.** Let $\Lambda=B_0\ltimes K$ with $B_0$ of finite global dimension, and let $X$ in $D^b(\operatorname{mod}B_0)$, of cohomological width $w$, give a counterexample over $\Lambda$ by the recorded criterion: $F$ is fully faithful along the orbit $F^nX$, and there are no maps of positive degree between $X$ and the orbit. Write $H=\bigoplus_eH_e$ for its singular endomorphisms, by weight. Then $H_e=0$ for $e>w$, every $H_e$ has Euler characteristic zero, and $\operatorname{RHom}_{B_0}(X,X)$ has a nonzero class of odd degree between $-w$ and $-1$. So $H=k$ never happens. The smallest case $\dim H=2$ is $H=\Lambda(u)$ in weight zero, and then the objects $F^nX$ are pairwise orthogonal in all degrees.

The proof is a statement about a bilinear form of finite rank: the classes of the $F^nX$ in the Grothendieck group have a Gram matrix depending only on the difference of indices, it vanishes far from the diagonal on one side, and a linear recurrence then makes it vanish everywhere. Over a symmetric algebra the same conclusion holds for a different reason: $H\cong DH[1]$.

So the dividing line between the recorded examples is not the characteristic. It is whether the algebra is homogeneous in this sense. The homogeneous ones, including the all-field example and the $q$-example of dimension graded-smooth Type I, keep the odd class and have $H=\Lambda(u)$. The examples with $H=k$ (dimensions 180, 192, 205, 207) are non-homogeneous deformations: the odd class is cancelled against a polynomial tail by a differential with integer coefficients $r$, which needs every $r\ne0$ in the field. This is where characteristic zero enters. A stable brick over a finite field and an exceptional object of infinite grade over a finite field are the same open problem, and it asks for a non-homogeneous object.

[Finite-rank lemmas, the window theorem, and the two types](2026-12-08-193750-the-forced-odd-class-is-kept-by-homogeneous-witnesses-and-cancelled-by-non-homogeneous-ones.md). Recorded before: the Euler vanishing in every weight, the recurrence, and that $H=k$ forces a non-homogeneous algebra (claims 179, 180, 182). Added here: $H_e=0$ beyond the width, the odd class in a bounded range, and the case $\dim H=2$. The description of the non-homogeneous examples restates recorded facts and was not re-verified.

## What remains open

-   An exceptional object of infinite grade over a finite field. By Theorem 4 this is the same as a stable-brick symmetric counterexample of induced type, and by Theorem 2 it cannot be built from $S$. A reduction is proved: gluing $A$ to a second algebra along a bimodule $M$ makes the scalar exceptional of infinite grade exactly when two orthogonality conditions on $M$ hold, and these force the socle element $h$ to act differently on the two sides of $M$. Every bimodule built from $A$ by quotients, tensor products, Hom and duals is balanced, which explains why the direct attempts fail. By Theorem 10 the object must be non-homogeneous. [The reduction and the obstructions](2026-12-08-193900-an-exceptional-object-of-infinite-grade-by-gluing-reduces-to-an-unbalanced-bimodule.md).
-   A grading of the recorded $A$ with the socle element $h$ in a nonzero degree $w$. If it exists, then on the graded cover $\operatorname{Ext}^n_{\operatorname{gr}B}(S,S(j))=k$ exactly for $n=2m$, $j=-mw$, so $S$ becomes exceptional of infinite grade there: the class $t$ is still present, but it now goes from $S$ to a different object $S(-w)$. The twists of $S$ then form the projective modules of an infinite linear quiver, and $S$ is a one-dimensional stable brick with no positive self-extensions over the graded cover of $T(B)$, over every field. This cover is infinite. A finite cyclic quotient gives $k[t^{m'}]$ again, so it is not exceptional. If the grading is non-negative, $S$ is an exceptional module over the finite-dimensional algebra $B_0$, and its grade there is infinite exactly when $\operatorname{Ext}^n_{\operatorname{gr}B}(S,B_{>0})=0$ for $n\ge1$. Neither the grading nor this vanishing is known. [Graded Ext table and finite quotients](2026-12-08-195056-on-a-graded-cover-the-infinite-grade-scalar-would-be-exceptional-over-every-field.md).
-   Whether the objects of infinite grade over the recorded $B$ are exactly the thick subcategory generated by $S$. By Theorem 1′ this is a question about the corner $A=eBe$ alone: it holds exactly when $D^b(\operatorname{mod}A)$ has no nonzero object $N$ with $\operatorname{RHom}_A(N,A\oplus M)=0$, for example when the finitistic dimension of $A^{\mathrm{op}}$ is finite (Corollary 6 of the note on covers; part of claim 443). For $\Gamma=\operatorname{End}_T(T\oplus W)$ over a self-injective $T$ the answer is complete: the objects of infinite grade are exactly the bounded complexes whose cohomology is killed by $e$ (Corollary 7 there).
-   Whether the finitistic dimension of right $B$-modules is also infinite.
-   A noncommutative analogue of the Avramov–Levin theorem: a criterion, in terms of $\operatorname{RHom}_A(k,A)$, for the inflation map of Theorem 3 to be surjective.
-   Whether linear growth of the marks is forced over finite fields. The proved lower bound is much weaker.


## The claims of this evening and what each adds

Each claim was compared with the claim catalogs of all threads by keyword search of the statements (not of the proofs), and with the titles of all earlier claims of this thread by a second reading. Neither check is complete: the second reading found about seventy related claims, in this and nine other threads, that the keyword search had missed, and it was still finding more when it stopped. The table cites 104 earlier claims of this thread and 37 claims of other threads. In the other threads only titles matching keywords were read, in nine threads; the remaining threads were searched by statement keywords only. A citation here means that the earlier claim is related or holds part of the statement; most pairs were compared from the statements alone. Bare numbers are claims of this thread.

| Claim | Added content | Earlier claims that already hold parts |
|---|---|---|
| 430 | infinite grade ⟺ graded resolution over $T(B)$ generated in degree zero; internal degrees of the two summands; a stable brick of induced type is an exceptional object of infinite grade | 56, 57, 102, 118, 126, 186, 202, 264, 291, 313, 333, 348, 367, 386, 417; classical-conjecture-campaign:58 |
| 431 | with any coefficient algebra, objects generated by $S$ on which the degree-two class vanishes are $Z\otimes N$; none is exceptional | 52, 57, 242, 265, 308, 315, 321, 344, 346, 375, 376, 379, 381, 386, 396, 399 |
| 432 | on objects with perfect dual, biduality is the localization killing infinite grade | 194, 199, 359; homological-implications:13, :30; homological-counterexample-structure:4; openai-homological-counterexample-audit:3, :5 |
| 433 | Golod inequality for $A\to A/J$, equality criterion, exact sequence, no free product | 316, 331, 345, 374, 379, 385, 391, 408 |
| 434 | every simple of infinite grade comes from its corner; Gorenstein dimension, non-periodicity, syzygy summands, delooping level | 39, 74, 75, 78, 83, 85, 136, 199, 271, 296, 320, 336, 359, 384, 385, 394; homological-implications:4, :41, :64; finite-stage-auslander-gorenstein-proof:4, :5; commutative-auslander-reiten:90 |
| 435 | ARC ⟺ no object without positive self-maps on the bounded-dual part; a positive socle class excludes such objects | 55, 299, 307, 308 (the polynomial row of the table in full), 379, 386, 387, 388, 395, 396, 400; homological-implications:14; classical-conjecture-campaign:42 |
| 436 | Eisenbud operator for a central element regular as seen from a module; cone criterion in any triangulated category; unit under (Fg) | 37, 45, 284, 286, 316, 320, 329, 331, 379, 386, 395; finite-stage-auslander-gorenstein-proof:5; homological-implications:15, :49; commutative-auslander-reiten:29; periodicity-conjecture-proof:6 |
| 437 | one equivariant family over $\mathbb Z[q^{\pm1}]$ with its line bundle; fixed point; Zhang twist description | 32, 203, 257, 271; periodicity-conjecture-proof:7, :8; ringel-zhang-computation:1 |
| 438 | chain $\operatorname{thick}(Y)\subset\operatorname{thick}(S)$ over $B$, t-structure, pairing | 55, 184, 200, 296, 324, 329, 379; resolving-pic:17; commutative-auslander-reiten:22 |
| 439 | twisted Hom formula for Zhang twists of a square-zero extension; finite-order twists reduce to cyclic covers | 62, 166, 178, 181; classical-conjecture-campaign:83, :89, :90 |
| 440 | orthogonality beyond the width; odd class in degrees $[-w,-1]$; the case $\dim H=2$ | 62, 115, 179, 180, 182, 190, 204, 302; classical-conjecture-campaign:5, :87 |
| 441 | gluing reduction for the scalar; balanced bimodules fail | 93, 111, 118, 126, 264, 271, 335, 344, 349, 352, 371, 400, 402 |
| 443 | cover form and relative dominant dimension form of infinite grade; infinitely many covers of one corner; openness in flat families; all objects of infinite grade described through the corner, completely when the corner is self-injective | 4, 7, 32, 35, 101, 105, 119, 136, 261, 315, 319, 342, 345, 360, 384, 385, 394, 425, 434; tachikawa-i-proof:11, :12; homological-implications:64, :65, :84, :91, :92; finite-stage-auslander-gorenstein-proof:10; classical-conjecture-campaign:86; homological-counterexample-structure:1 |
| 444 | conditional on a grading with $\deg h\neq0$ (open): the scalar is exceptional of infinite grade on the graded cover | 56, 118, 126, 178, 179, 190, 219, 266, 322, 337, 349, 369 |

Claim 442 belongs to another session and is not part of this list. The note on $\Gamma=\operatorname{End}_T(T\oplus W)$ (Theorem 4′ above) carries no claim: its statements are recorded in tachikawa-i-proof:12, finite-stage-auslander-gorenstein-proof:3 and claims 102, 119, 202, and what it adds is the derived form of one identity, an adjunction formula and the numerical data of one example.
