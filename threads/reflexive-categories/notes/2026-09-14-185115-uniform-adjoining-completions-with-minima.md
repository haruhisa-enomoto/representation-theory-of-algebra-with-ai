# Uniform adjoining completions with minimum and maximum algebras

Date: 2026-09-14T18:51:15+09:00
Agent: /root
Status: proved/agent

## Scope and main outcome

The owner asks for uniform idempotent operations and authorizes continuing
the search for ones retaining minimum reconstruction. The preceding
finite-resolution test found another negative result. This note gives a
positive mechanism, and an infinite sequence of distinct uniform examples.

The domain here is all finite-dimensional k-algebras, or equivalently all
Hom-finite additive idempotent-complete k-categories of finite additive type.
Every output also has finite additive type, so iteration stays in the domain.
No assumption of finite reflexive type is made. An extension to arbitrary
Hom-finite categories is not asserted.

The construction uses the established canonical minimum of a reflexive
equivalence class. It is therefore a construction from that theorem, not
an independent replacement for it or a classification by Ext formulas over
the input algebra alone. Its selection rule is fixed for all algebras and
requires no additional module chosen by the owner.

## Reflexive equivalences preserve the module theory of the minimum

Work with basic algebras when specifying regular objects. Let D be the
canonical basic minimum of a reflexive equivalence class. Every algebra
representative is End_D(M) for a finite reflexive generator M containing D.
The minimum theorem also says that every equivalence carries the regular
object of one minimum to an object containing the regular object of the
other minimum.

In fact it carries that regular object to the regular object itself. The
two basic minima are isomorphic, and an additive equivalence preserves the
number of distinct indecomposable summands. The containment of one basic
regular object in the other therefore cannot be proper.

Consequently an equivalence between such reflexive categories restricts to
an equivalence between their copies of proj D. It induces the corresponding
Morita equivalence of mod D, and that equivalence agrees with the original
one on reflexive objects: restricted Hom from the projectives recovers the
underlying D-module. In particular it preserves simple D-modules, minimal
projective resolutions, projectivity and reflexivity.

This allows an intrinsically defined finite collection of D-modules to be
transported consistently throughout the entire reflexive class.

## The adjoining mechanism

Fix once and for all a rule assigning to each basic reflexive-minimal
algebra D a finite set S(D) of isomorphism classes of indecomposable
nonprojective reflexive D-modules. Require the rule to be preserved by
Morita equivalences between these minimum algebras. Let Σ_D be the direct
sum of one representative of each selected isomorphism class.

This is a condition on a uniform rule, not permission to choose unrelated
sets separately during a computation. Explicit rules meeting it are given
below, including one using only simple modules.

Given A=End_D(M), transport through Hom_D(M,−):ref D≃ref A and define

    J_S(A)=add_A(A ⊕ Hom_D(M,Σ_D)).                    (1)

Inside the common reflexive category, this simply reads

    J_S(A) ↔ add_D(M⊕Σ_D).                            (2)

The preceding invariance argument makes (1) independent, up to the compatible
equivalences, of choices of the minimum, its identification, and the reflexive
presentation of A. It defines a Morita-invariant operation with

    proj A⊆J_S(A)⊆ref A.

**Theorem 1.** Every such uniform rule has the following properties on all
finite-dimensional algebras.

1. J_S is idempotent through Yoneda.
2. Every J_S-equivalence class has a unique minimum Morita representative
   and a canonical maximum algebra representative.
3. Adjoining any finite module already in J_S(A) preserves J_S-equivalence.
4. Two algebras are J_S-equivalent exactly when their basic minimum
   representatives for J_S are isomorphic.

**Proof: idempotence and enlargement.** The category (2) has finite additive
type. Its basic generator N gives the maximum candidate End_D(N). Since N
contains D, its reflexive category is the same ref D, so the selected set
remains S(D). It is already contained in add N. Applying (1) again adds
nothing. This proves idempotence through the representable identification.

More generally, adjoining any object of add(M⊕Σ_D) to M does not change
the result of adjoining Σ_D. The same reflexive enlargement equivalence
identifies the categories, proving assertion 3.

**Proof: minimum reconstruction.** Replace M by its basic version and let
M_- be the sum of those indecomposable summands of M which do not belong
to S(D). Because all selected modules are nonprojective, M_- still contains
D. Then

    A_-=End_D(M_-),
    A_+=End_D((M⊕Σ_D)_basic)                           (3)

belong to the same J_S-class as A. Indeed their completions are all
add(M_-⊕Σ_D).

Every algebra B in this class embeds through its projective image into
that completion. The equivalence between the J_S-categories extends to
the full reflexive categories by the established intermediate-category
extension theorem. It preserves the minimum D and the selected set S(D).
Thus, after this identification, a basic B has projective image V with

    add(V⊕Σ_D)=add(M_-⊕Σ_D),       D∈add V.

Every indecomposable outside S(D) on the right must already lie in V.
Hence V contains M_-, and its only additional summands can be selected
objects. It follows that all basic representatives are obtained as

    End_D(M_- ⊕ ⊕_{X∈U} X),        U⊆S(D),            (4)

allowing repetitions of isomorphism classes of algebras in this list.
The empty choice is minimum and the full choice is maximum. Every
representative contains the minimum projective image under every compatible
equivalence. Removing the selected summands from equivalent completed
categories gives equivalent additive categories add M_-; their basic
endomorphism algebras are isomorphic. This proves assertions 2 and 4. ∎

The displayed family of marked representatives is a Boolean interval.
There are at most 2^{|S(D)|} Morita classes in one J_S-class, with possible
identifications under automorphisms. No finiteness of ref D is used.

## The simplest rule: reflexive simple modules

Choose S_0(D) to be all nonprojective reflexive simple D-modules. This set
is finite and preserved by Morita equivalence. Denote its operation by J_0.

It is explicit from the input algebra. For basic A, compute the mandatory
support K(A) from the nonzero right or left groups Ext^j(simple,A), j=0,1.
Let e be its idempotent and D=eAe. The established corner theorem gives

    M=Ae,       A≅End_D(M).

Thus the operation is

    J_0(A)=add_A(A ⊕ Hom_D(Ae,Σ_D)),                  (5)

where Σ_D is the sum of the nonprojective reflexive simples of D.

There is also a direct corner formula for its minimum. Write the original
primitive idempotents as e_i, and set

    f=Σ_{i∈K(A) or e_iAe·rad(D)≠0} e_i.

Then

    A_{J_0,min}=fAf.                                  (6)

To see this, the modules e_iAe are pairwise nonisomorphic indecomposable
reflexive D-modules. They are projective exactly at the labels K(A), since
M is basic and already contains every indecomposable projective of D.
For the other labels, the module is simple exactly when it is annihilated
by rad D: a nonzero indecomposable semisimple module is simple. Formula (6)
therefore deletes exactly the selected summands, as in (3).

## A connected strict intermediate example

Let D=k[t]/(t³), with S=D/(t) and L=D/(t²). It is its own reflexive
minimum, and S_0(D)={S}. Hence

    proj D=add D,
    J_0(D)=add(D⊕S),
    ref D=add(D⊕S⊕L).

Both inclusions are strict on this connected algebra. The four basic
representatives of its reflexive class split into exactly two J_0-classes:

| Minimum | Maximum |
|---|---|
| D | End_D(D⊕S) |
| End_D(D⊕L) | End_D(D⊕L⊕S) |

Their respective dimensions are (3,6) and (9,14). This is the same small
reflexive class in which κ had two competing minima; the adjoining rule
gives two distinct classes, each with its own canonical minimum.

## A uniform syzygy family

For each fixed m≥0, define S_m(D) to consist of all isomorphism classes of
nonprojective reflexive indecomposable summands occurring among

    Ω_D^i(S),       S simple over D,       0≤i≤m.       (7)

Here Ω uses minimal projective resolutions and Ω^0(S)=S. We select
reflexive summands, not a possibly nonreflexive syzygy as a whole. There
are finitely many modules in (7), each finite-dimensional, so S_m(D) is
finite. Morita equivalence preserves the construction. Let J_m be the
operation of Theorem 1 for this selection. Every J_m is defined on all
finite-dimensional algebras, preserves finite additive type, is idempotent,
and has both minimum and maximum algebra representatives.

These are infinitely many distinct uniform operations and equivalence
relations. In fact J_m-equivalence implies J_{m+1}-equivalence: an
equivalence of the J_m-values extends to the reflexive categories and
preserves S_{m+1}(D); adjoining that larger set gives equivalent values.

To prove strictness for every m, use the fixed algebra

    R=k[x,y]/(x²,y²),       S=R/(x,y).

It is local symmetric with one-dimensional socle kxy, and is its own
reflexive minimum. Every finite R-module is reflexive. Tensoring over k
the minimal periodic resolutions of k over k[x]/x² and k[y]/y² gives a
minimal free R-resolution of S whose term in degree n has rank n+1.
All matrix entries lie in (x,y), so it is minimal in every characteristic.
Exactness follows from the tensor product of these k-complexes.

The short exact sequences of syzygies then give

    dim_k Ω_R^n(S)=2n+1,       n≥0.                    (8)

Indeed the initial dimension is one, and the next is
4(n+1)−(2n+1)=2n+3. Each syzygy is indecomposable and nonprojective.
One way to verify indecomposability is that Ω is an autoequivalence of
the stable category of a self-injective algebra, so it preserves the
indecomposable stable object S. A minimal syzygy has no projective
summand here: such a summand would split off its containing projective
by injectivity, although the syzygy lies in that projective's radical.
Thus stable indecomposability is ordinary indecomposability in this case.
Equation (8) makes the syzygies pairwise nonisomorphic.

Consequently

    J_m(R)=add(R⊕S⊕ΩS⊕⋯⊕Ω^mS)

has exactly m+2 indecomposables. This proves that the operations are
pairwise distinct, with both inclusions proj R⊊J_m(R)⊊ref R strict.

For strictness of their equivalence relations, put

    B_m=End_R(R⊕Ω^{m+1}S).

Then J_{m+1}(B_m)≃J_{m+1}(R), whereas J_m(B_m) has m+3
indecomposables and J_m(R) has m+2. Thus the equivalence relations form
a strictly increasing chain, each strictly between Morita and reflexive
equivalence. For strictness over Morita, R and End_R(R⊕S) already give
two different numbers of simples with the same J_m-value. For strictness
below reflexive equivalence, use R and B_m as above. ∎

No operation involving the union over all m is asserted to preserve the
finite additive domain or to have the same completion theorem.

## Mechanism and limits

The new mechanism is adjoining a finite selection invariant across the
reflexive class. That selection stays fixed as the input algebra changes
within its reflexive class. Every object outside the selection in the
completed category must already occur in each input representative. This gives minimum reconstruction by removing the specified
optional objects. The canonical minimum D makes the selection uniform,
including the explicit homological family (7).

The examples refute an unrestricted extension of the earlier five-rule
endpoint theorem to all natural uniform operations. They do not classify
every such operation or show that all natural ones arise by adjoining.
They also do not give an independent Ext-vanishing characterization over
the original A, nor a construction on arbitrary Hom-finite categories
without an algebra representative and its finite minimum.

## Canonical implications

The search now has positive strictly intermediate uniform operations with
both extremal algebra representatives. The canonical-adjoining theorem and
its syzygy family are recorded as claims 76–77. The negative results for
Θ, higher Ext operations and elementary generation remain valid; they
cannot be extrapolated to a universal endpoint obstruction. No new
computation is used for this construction or the infinite-family proof.
