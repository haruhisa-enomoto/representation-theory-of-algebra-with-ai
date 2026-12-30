# Short proofs of the brick-finiteness equivalences

Date: 2026-11-22T07:46:31+09:00
Agent: OpenAI Codex
Status: proved/agent. The new arguments and field extensions await independent audit and owner check.

Let A be a finite-dimensional algebra over a field k, with n simple modules.
Use left modules, and write [X] for the composition class of a finite module.
A brick has division endomorphism ring. A semibrick consists of pairwise
Hom-orthogonal bricks up to isomorphism. Call A E-finite if every integral
projective weight lies in its two-term silting fan. Pair [P] with X by
dimₖ Hom(P,X). On simple and indecomposable projective bases the pairing is
diagonal with positive integer entries, so any rational functional on
composition classes becomes a projective weight after positive scaling.

**Theorem.** Over every field the finite-module conditions of Claim 158 are
equivalent to E-finiteness, to absence of a generic brick, and to absence of
a generic grain. Over every infinite field they are also equivalent to
finiteness of bricks in each ordinary dimension and to the analogous
finiteness for stable modules at each integral weight. Over algebraically
closed fields these conditions are also equivalent to absence of a generic
brick with a curve function field as its endomorphism ring. The inference from infinitely many
bricks in total to failure of these equivalent finiteness conditions is open.
[Original theorem](2026-11-22-071911-unified-proof-of-the-brick-finiteness-equivalence-collapse.md), [audit of its original field scopes](2026-11-22-072854-audit-of-the-unified-brick-finiteness-equivalence.md)

## 1. From an equal-class pair to a stable circuit

Suppose [M]=[N]≠0 and Hom(M,N)=0. Allow sums of indecomposable subquotients
of individual summands of M or N. Among such equal-class pairs with Hom zero
in either direction, minimize lexicographically

    (largest summand length d, number of distinct types of length d,
     sum of squared summand lengths counted with multiplicity).

Orient the minimizer as Hom(X,Y)=0. Any nonzero reverse component C→B
can be cancelled by replacing C in Y by its kernel and B in X by its
cokernel. The forward vanishing survives. A zero remainder would make the
component an isomorphism between the whole modules. Otherwise the cost
decreases. Hence the two sides are mutually orthogonal.

Consider a nonzero nonisomorphism f:B→B′ between summands on one side,
allowing B=B′. If f is not epic, replace B′ by im f and coker f. Both are
quotients of summands on that side, so vanishing **out of** it survives.
If f is epic, replace B by ker f and B′. Both are subobjects of summands on
that side, so vanishing **into** it survives. Each replacement splits one
length into two smaller positive lengths. No new longest type appears,
even after decomposition. This proves that the distinct types form a
semibrick; equality of the two classes gives a dependence.

Take a minimally dependent subset S. Its relation splits by signs into
another admissible pair. Thus S still contains *every* original length-d
type, by the first two entries of the minimum. Omit one such type B⋆ from
the spanning set of [S]. If S has no joint stability weight, rational
strict separation modulo span([S]) gives a nonempty positive integral sum
of proper nonzero submodule classes of members of S in the integral span
of [S∖{B⋆}], after scaling. Move negative coefficients to the submodule
side. The resulting equal-class pair has zero Hom from the side containing
only full bricks: a map from any member of S to a proper submodule of a
member is zero, and the full bricks on opposite sides are distinct. The
proper submodules are shorter than d and B⋆ is absent. This already contradicts
the first two entries of the *same* minimum. Hence S is jointly stable at
an integral weight. Its classes form a circuit of size at most n+1.

At a weight in the relative interior of a presilting cone C(U), Yurikusa
identifies the finite semistable category with the τ-perpendicular category
J(U). By Buan–Hanson it is Serre in a left finite wide category. Its simples
therefore form part of a left finite semibrick, which Asai completes to a
two-term simple-minded collection. The classes of that collection are a
basis of K₀. Consequently the weight stabilizing S lies outside the fan.
These results apply to basic algebras over any field; Morita equivalence
and passage to the opposite algebra give the indicated module convention.
[Yurikusa, Theorem 1.4](https://arxiv.org/abs/1705.07636v1), [Buan–Hanson, Theorem A](https://arxiv.org/abs/2107.01141v3), [Asai, *Semibricks*, source lines 321–333, 458–471 and 620–626](https://arxiv.org/abs/1610.05860v5)

## 2. The finite-module consequences

Write (H) for nonvanishing of Hom(X,Y) at every equal nonzero class. Section
1 gives E-finite ⇒ (H). Under (H), every finite semibrick has independent
classes by splitting a relation into positive and negative sums. It also
admits a common integral stability weight: the separation argument of §1
with all its members retained would otherwise contradict (H). Thus all
semibricks have size at most n. At size n their common weight is zero, whose
stable modules are precisely the ordinary simples. Conversely uniqueness
at size n precludes an infinite semibrick. A missing integral weight gives
an infinite semibrick stable at one weight and of one endolength, of one
ordinary class as well if k is infinite. This closes the implications,
including fixed-endolength stable discreteness. Independence is exactly
wide K₀-injectivity since the simples freely generate the K₀ of a wide
length category. Section 1 also gives the equivalent test using only
jointly stable dependent semibricks. The missing-weight implication over
algebraically closed k is Mousavand–Paquette's theorem. Over general k the implication uses the incidence argument over infinite
fields and Frobenius descent over finite fields. [Mousavand–Paquette, Theorem A](https://arxiv.org/abs/2609.31417v2), [arbitrary-field proof](2026-11-18-113801-missing-g-vectors-and-stable-bricks-over-arbitrary-fields.md)

Ordinary brick-discreteness joins on **every infinite field**. Indeed, if
infinitely many bricks occur at some ordinary dimension, choose the least
such dimension d. Partition its bricks by the set of their smaller brick
quotients. There are finitely many such sets. Any nonzero map between two
distinct bricks in the same part, chosen with smallest nonzero image for
that ordered pair, has a smaller brick as its image. This image would be
both a quotient and a submodule of the target, contrary to the brick
condition. Thus an infinite part is a semibrick. In the other direction
ordinary brick-discreteness implies fixed-class stable discreteness. Over
finite fields ordinary brick-discreteness is automatic. This uses an
existing quotient argument. Over algebraically closed fields
Mousavand–Paquette prove the stronger orthogonality assertion at each
specified dimension. [Quotient profiles over arbitrary fields](2026-10-25-111608-torsion-chains-and-two-sided-brick-limits.md#bounded-semibrick-size-gives-finiteness-in-each-length-over-any-field), [Mousavand–Paquette, Theorem A(2)](https://arxiv.org/abs/2407.20877v2)

In particular, the algebraically closed stable-brick conjecture has a short
proof on its own. Start with two Hom-orthogonal bricks of the same class
from the fixed-dimension theorem (pass to a common vector by pigeonhole).
Section 1 gives a missing weight. Theorem A of Mousavand–Paquette then gives
an infinite family of one common dimension stable at one common weight.
The output dimension can differ from the input. This proves the stable-brick
formulation in arbitrary characteristic and yields the original
multiplicity-free formulation in characteristic zero. [Stable-brick formulation](https://arxiv.org/abs/2407.20877v2), [stable families and multiplicity-freeness, Theorems A–B](https://arxiv.org/abs/2609.31417v2), [Chindriș–Kinser–Weyman, Conjecture 5.4](https://arxiv.org/abs/1201.6422v3)

For the observational condition, let Hom(X,Y)=0. Under (H) the rational
cones on quotients of X and submodules of Y meet only at zero: an intersection
gives equal nonzero classes by taking finite sums. These cones have finitely
many generators. Strict separation gives an integral θ positive on the
nonzero quotients and negative on the nonzero submodules. Under E-finiteness
the strict numerical torsion class Tθ is functorially finite. Conversely a
functorially finite torsion pair has a silting chamber weight strictly
positive on the torsion side and negative on the torsion-free side. Thus a
pair separated by it cannot have the same nonzero class. Direct sums combine
finite lists of observations. [Asai, numerical torsion pairs, source lines 696–718](https://arxiv.org/abs/2604.04505v2)

## 3. Wide subcategories and one-sided finiteness

Under the equivalent conditions of §2, **every wide subcategory is
τ-perpendicular**. Its simple semibrick is finite and stable at a covered
weight. Its filtration closure is consequently Serre in J(U), hence Serre
in a left finite wide category. Buan–Hanson's Theorem A gives the assertion
and Jasso reduction gives functorial finiteness. Conversely, a left
approximation A→G in the wide category generated by a semibrick forces
each of its simples to be a composition factor of G. Thus even covariant
finiteness of every wide category precludes an infinite semibrick.
[Buan–Hanson, Theorem A and the rank theorem, source lines 143–152 and 342–350](https://arxiv.org/abs/2107.01141v3)

Here is a short way from this stronger conclusion to right finiteness.
Let F be generated as a torsion-free class by a semibrick S and let
K=F*T[−1] be the tilted heart of its torsion pair. By Shimpi every nonzero
object of K has a simple quotient and S consists of the K-simples in F.
Let L be the Serre subcategory of finite-length objects in K. Write D′=thick(L) in the bounded derived category. By truncation and the
Serre property, D′ consists of the complexes with K-cohomology in L.
The torsion pair (F,T[−1]) inside K restricts to L, since L is Serre.
Inverse tilt therefore makes W=D′∩A-mod a bounded heart in D′. Its
inclusion into A-mod is exact by bounded t-exactness and its image is
extension-closed. Thus W is wide and D′=thick(W). [Shimpi, Proposition 5.4 and its dual](https://arxiv.org/abs/2502.05146v2), [inverse tilt in the finite-length subcategory](2026-09-08-094239-finite-length-heart-core-is-wide.md)

Write W=J(U). For any Y in W, Hom(U,Y[j])=0 for every j, by the two-term
description of J(U). The same vanishing holds throughout D′. If U were
nonzero, its highest nonzero K-cohomology would have a simple quotient E,
giving a nonzero map U→E[j] into a shift of an object of L. Thus U=0 and
W=A-mod. It follows that D′ is the whole derived category and K=L. The
simples of the length heart K[1] now form a two-term simple-minded
collection. Its shifted module part is S[1], so Asai gives right
finiteness of S. Field duality gives left finiteness. Conversely a left
or right finite semibrick is finite by the same correspondence. [Asai,
*Semibricks*, source lines 2544–2575](https://arxiv.org/abs/1610.05860v5)

## 4. Generic bricks give a missing weight over every field

Suppose an E-finite algebra A has a generic brick G and choose A with the
fewest simple classes among such examples. Put D=End_A(G)ᵒᵖ, so G has
finite right D-dimension and infinite k-dimension. There is no map from
a finite quotient Q of G to a finite submodule N of G except zero: its
composite would be a nonzero finite-rank endomorphism. The same holds for
sums of any finite lists of Q's and N's. By observational density they
have a chamber weight positive on the Q's and negative on the N's.
Compactness of the unit sphere, applied to the corresponding **weak**
inequalities, supplies one nonzero real weight θ nonnegative on *all*
finite quotients and nonpositive on *all* finite submodules of G.

We claim G is θ-semistable when ranks are measured over D. For a rational
weight α nonpositive on finite submodules, clear denominators and write a
positive multiple as g(U) by E-finiteness. Every nonzero finite quotient
of H⁰(U) has strictly positive α-weight. Hence Hom(U,L)=0 for every
(A,D)-subbimodule L of G. The two-term Euler formula gives αᴰ(L)≤0, since it evaluates g(U) as
the D-dimension of Hom(U,L) minus that of Hom(U,L[1]).
Dually for rational β nonnegative on finite quotients, write a multiple
as g(V), with differential u. Any nonzero map G→ker(νu) has finite image
of strictly negative β-weight, by the dual numerical torsion pair. Hence
Hom(G,ker(νu))=0. This is the ordinary k-dual of coker Hom(u,G) by
projective–injective duality, valid also for infinite G. Thus βᴰ(G)≥0.
Here αᴰ is evaluated on the vector (dim_D Hom(Pᵢ,L))ᵢ in projective
coordinates. The ordinary observation vectors also have nonnegative
coordinates. Rational approximation to θ from below in the first
inequality and from above in the second yields θᴰ(L)≤0 and θᴰ(G)=0.

Only finitely many D-rank vectors of subbimodules occur. Their rational
semistability cone therefore contains a nonzero integral η. Choose a
two-term presilting U of class a positive multiple of η. The trace of
H⁰(U) in G is a subbimodule and a quotient of a sum of copies of H⁰(U).
Hom(U,−[1]) vanishes on such quotients by presilting and right exactness.
A nonzero trace would consequently have positive η-weight. Its vanishing,
followed by the total weight equality, gives Hom(U,G)=Hom(U,G[1])=0.

To apply finite Jasso reduction here one only needs G to be a directed
union of objects of J(U). Complete a right add(U)-approximation U′→A[1] to the
Bongartz triangle A→V→U′→A[1]. Then V is two-term and Hom(U,V[1])=0
by the approximation property and presilting. Every map A→G lifts along A→V, so images in
G of finite sums of H⁰(V) exhaust G. Such images have Hom(U,−)=0 as
submodules of G and Hom(U,−[1])=0 as quotients of H⁰(V)-sums, since truncation gives
Hom(U,H⁰(V)[1])=0. Write
J(U)≃B-mod and let P be its finite projective generator. The equivalence
extends fully faithfully to directed colimits because all finite modules
are finitely presented. It sends G to Hom(P,G), which has finite D-rank
by evaluation on generators of P, the same endomorphisms by full
faithfulness, and infinite k-dimension because the inverse sends finite
modules to finite modules. Thus B has a generic brick. It is E-finite
by §2, since any infinite semibrick would embed in A-mod. Its rank is
strictly smaller by the rank theorem for U≠0. This is the contradiction.
[Yurikusa, numerical torsion pairs, source lines 124–146](https://arxiv.org/abs/1705.07636v1), [Jasso reduction and rank for support pairs](https://arxiv.org/abs/2107.01141v3)

## 5. A missing weight gives a generic grain over every field

A generic grain is an infinite-dimensional indecomposable endofinite
pure-injective G with Ext¹(cogen G,G)=0, where cogen uses finite modules
embedding in finite sums of G. For a missing integral γ write
γ=[P₊]−[P₋], put I₀=νP₋ and I₁=νP₊, and take a k-basis hⱼ of Hom(I₀,I₁).
Over the free division ring D on variables xⱼ define
d=Σ hⱼ⊗Lₓⱼ:I₀⊗D→I₁⊗D, where L is left multiplication. Put N=ker d.
The two facts needed from this construction are

    Ext¹(cogen N,N)=0,       cogen N=Fγ,

where Fγ tests strict negativity on nonzero submodules. We include the
argument to make the field scope explicit. [Original free-division-ring construction and source locators](2026-09-24-053738-free-division-rings-produce-generic-grains.md)

For any k-linear bⱼ:D→D there is t with bⱼ=tLₓⱼ−Lₓⱼt simultaneously.
Indeed, the upper triangular matrices with diagonal Lₓⱼ,Lₓⱼ and upper
entry bⱼ define a self-extension of D over the free algebra. All full
matrices over the free algebra act invertibly by block triangularity. Cohn's
universal localization theorem extends the action to D, and the sequence splits.
Consequently every A-map I₀⊗D→I₁⊗D is t₁d−dt₀ with tᵢ=1⊗t, by expanding
the map in the basis hⱼ. Since I₁⊗D is injective, every map N→I₁⊗D
lifts through d by extension and this identity. The same holds on finite
sums of N and on their submodules, again by injectivity. In particular
Ext¹(X,N)=0 for X∈cogen N by lifting maps to im d in the short exact
sequence with kernel N and injective middle term I₀⊗D. [Cohn, *Free Ideal Rings and Localization in General Rings*, Corollaries 2.5.2 and 7.5.14](https://doi.org/10.1017/CBO9780511542794)

It follows by pushout that cogen N is extension-closed and hence is the
torsion-free half of (⊥N,cogen N), writing ⊥N for the finite modules
with zero Hom to N. For finite X the identity
γ(X)=dim_D coker Hom(X,d)−dim_D Hom(X,N) makes γ strictly negative on
nonzero objects of cogen N and nonnegative on ⊥N. Closure under submodules
and quotients respectively identifies this torsion pair with
(T̄γ,Fγ).

Now N is endofinite because it has finite right D-rank. By the
Crawley–Boevey decomposition it is a direct sum of copies of finitely
many indecomposable endofinite types. If they were all finite modules,
their basic sum M would give Fγ=Sub M: finite modules embedding in a sum
of copies already embed in a finite subsum. Its complementary torsion class T̄γ
would be cocompact: it is ⊥M, the perpendicular of a single finite module.
**Asai's Theorem 1.4(f)⇒(a) then puts γ in the fan over the original
field.** Thus some summand is infinite; it is pure-injective by
endofiniteness and inherits the Ext vanishing, giving a generic grain.
Schlegel's endomorphism-socle lemma gives a generic brick from any such
grain. Together with §4 this closes both equivalences. Over algebraically
closed k the stronger curve-function-field witness follows separately from
the fixed-dimension family via Claim 14. [Krause, Proposition 6.15, locator
in the original construction](2026-09-24-053738-free-division-rings-produce-generic-grains.md#equivalence-checks-and-source-scope), [Asai, Theorem 1.4](https://arxiv.org/html/2604.04505v2), [Schlegel, §3 and Lemma 5.2](https://arxiv.org/abs/2606.23297v1), [curve-function-field construction](../../brick-conjectures/notes/2026-09-10-210944-commutative-generic-bricks-and-exact-endolength.md)

## Canonical implications

In Claim 158 the generic brick and grain conditions hold over arbitrary
fields. Ordinary brick-discreteness joins over infinite fields. The
algebraically closed statement includes a commutative generic witness when
E-finiteness fails. The fixed-dimension stable-brick consequence uses only
§1 and the two Mousavand–Paquette results. The one-sided finiteness
statement uses §3, and the infinite-module equivalences use §§4–5.
