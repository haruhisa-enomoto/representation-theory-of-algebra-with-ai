# From Hom to dual extensions inside the original category

Date: 2026-12-30T15:00:58+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. The first test

Let M be an ordinary object in an essentially small idempotent
complete extriangulated category C, Hom-finite over a commutative
Artinian ring with bilinear extensions. For modules one can read
inflation as embedding, deflation as surjection, and conflation
as short exact sequence. Use the Artin duality D.

Set B equal to the biclosed hull of M. Write Sub and Q for closure
under sources of inflations and targets of deflations, including
sums and summands. Use the initial bounds

    T = Q M,                U = Sub M.

As in [the construction with one
object](2026-12-29-213030-a-symmetric-construction-from-one-ungraded-object.md), assume that one bound is finite up to additive
closure and B has enough projectives P and injectives N. This
note gives a procedure **entirely on objects, morphisms and
conflations of C** for obtaining the two families. In particular
it does not require computing AR translations. A module category
is allowed to have infinite representation type.

First take two copies of B, with the usual Hom between them.
Every object of B inflates into T and receives a deflation from
U. Keep the following two smaller lists of objects.

* On the T side take all x occurring in x→t₀→t₁ with t₀,t₁ in T
  such that all maps from N to t₁ lift to t₀. Call this list X.
* On the U side take all y occurring in u₁→u₀→y with u₀,u₁ in U
  such that all maps from u₁ to P extend to u₀. Call this list Y.

To compare X and Y use the spaces

    Z₁(x,y) = D𝔼_B(y,x)                     for x,y in B.

The extensions here are the ones having middle term in B. A
family on either side generates a space of maps by allowing
factorizations in the corresponding variable. For example an
element of Z₁(x,y) comes through Y if it is a sum of images of
elements of Z₁(x,y′) along maps y′→y with y′ in Y.

Discard t in T if **some** element of Z₁(t,−) fails to come
through Y. Dually discard u in U if some element of Z₁(−,u)
fails to come through X. Recompute X,Y with the remaining
bounds and continue until no more objects disappear. Equivalently
the first discard test finds nonzero extensions in 𝔼_B(−,t)
killed by all pullbacks from Y. The second finds nonzero
extensions in 𝔼_B(u,−) killed by all pushforwards to X.

We explain below how to continue. The first comparison used Hom,
and the next used dual extensions. The next one again appends
dual extensions, with the retained conflations on **either** side.
The two results are naturally isomorphic. At the end the two
lists themselves are the desired families.

## 2. The elementary fact about a bimodule

Let Z(x,y) be a bimodule on full additive subcategories X,Y of C.
It is contravariant in x and covariant in y. Write tr₁(A)Z and
tr₂(B)Z for the images generated through A⊆X and B⊆Y respectively,

    tr₁(A)Z(x,y) = Σ_{x→a, a∈A} im(Z(a,y)→Z(x,y)),
    tr₂(B)Z(x,y) = Σ_{b→y, b∈B} im(Z(x,b)→Z(x,y)).

All families are replete, additive and closed under summands.
In the proof we will have full dense functors F:X→W, G:Y→W
with

    Z(x,y) ≅ W(Fx,Gy).                                             (1)

No such functor has to be supplied to the procedure. Under (1),

    Z(x,−) = tr₂(B)Z(x,−)     ⇔     Fx ∈ add G(B),                 (2)
    Z(−,y) = tr₁(A)Z(−,y)     ⇔     Gy ∈ add F(A).

Indeed take an isomorphism Fx≅Gy for the test in the first line.
Factoring this isomorphism exhibits Fx as a summand. The converse
uses fullness, and so does the other line. In particular

    tr₁(A)Z = tr₂(B)Z       ⇔       add F(A) = add G(B).           (3)

Here membership in a trace is just a statement about maps. For
example, at stage zero use Z=C(−,−). Then (2) tests ordinary
summand closure.

## 3. Updating the bimodule

We keep two full subcategories X,Y with retained conflations
and extension bifunctors 𝔽,𝔾. Initially X=Y=B and both structures
are that of B. The next space is

    Z⁺(x,y) = ∫^{a∈X} D𝔽(a,x) ⊗ Z(a,y)
            ≅ ∫^{b∈Y} Z(x,b) ⊗ D𝔾(y,b).                           (4)

The integral sign denotes the ordinary balanced tensor product.
Take a direct sum over representatives and identify moving a
morphism across the tensor sign. All modules use the base ring.
At Z=B(−,−) both formulas give D𝔼_B(y,x) by Yoneda.

For the first formula one can equivalently dualize the space
of natural transformations

    Z(−,y) → 𝔽(−,x)            on X.

Indeed the dual of the balanced product is that space by
tensor–Hom adjunction. The product has finite length as will
follow from the proof, even when X has infinitely many types.

**Why (4) holds.** The induction hypothesis in the proof will be
(1) with the following additional properties.

* F and G are projections modulo families of projective-injectives
  followed by extriangulated equivalences. Thus 𝔽(a,x) and
  𝔾(y,b) are naturally the extensions in W of the corresponding
  images. W is the current common hull, with AR–Serre duality
  and enough projectives and injectives of finite type.
* At the first step the two projections are the identity.

The first formula descends in the variable a through F. Both
factors already vanish on the killed objects. Fullness and
density identify the balanced product with the corresponding
one over W, so by Yoneda its value is

    D𝔼_W(Gy,Fx).

Alternatively choose a lift of Gy in X. The functor Z(−,y)
is represented by this lift modulo the killed objects. Thus the
Yoneda relations involving a killed object already give zero in
the first factor. The second formula gives exactly the same
answer via G. In particular the two formulas are natural, and
the proof applies to infinite X,Y.

On W use the relative projections L,R to V=W/[inj W] of
[the deletion theorem](2026-12-29-204326-deleting-a-boundary-from-a-two-sided-ideal.md#2-the-ingredients-inside-the-hull).
AR duality now identifies

    Z⁺(x,y) ≅ V(LFx,RGy).                                         (5)

This is the only change of the common category needed in the
proof. Formula (4) implements it without forming that category.

## 4. The complete procedure

Maintain X,Y with their retained conflations, the current bounds
T⊆X and U⊆Y, and Z on Xᵒᵖ × Y. Start as in §§1–3, with Z ordinary
Hom. At the start of each round every member of X inflates into
T and every member of Y receives a deflation from U, for the
current conflations.

1. If X=T and Y=U, return these two families. Otherwise take the
   current injectives N of X and projectives P of Y. They are in
   T and U respectively. Compute Z⁺ by (4) **before** the following
   restriction.
2. On X further retain just the conflations lifting all maps from
   N to the last term. On Y further retain those extending all
   maps from the first term to P. For the resulting conflations
   form

       X′ = Sub(T) in X,          Y′ = Q(U) in Y.

3. Replace T,U simultaneously by

       {t in T | Z⁺(t,−) = tr₂(Y′)Z⁺(t,−)},
       {u in U | Z⁺(−,u) = tr₁(X′)Z⁺(−,u)}.                        (6)

   Test on all of Y and X respectively. Recompute X′,Y′ and
   repeat (6) until unchanged, keeping Z⁺ and the conflations
   fixed in this loop.
4. Restrict the two structures to the resulting X′,Y′, keeping
   the conflations with all three terms there. Replace X,Y by
   these new subcategories and Z by Z⁺ restricted to them.
   Begin the next round with the remaining bounds.

**Theorem.** The procedure terminates. It gives exactly the two
largest representatives, up to additive closure, in [the class
of M](2026-12-29-213030-a-symmetric-construction-from-one-ungraded-object.md#4-two-distinguished-representatives-in-each-class).
The two resulting families have equal size. The procedure is
unchanged by taking opposites and interchanging the two copies.
No intermediate object has been removed by passing to a quotient
in the procedure.

**Proof.** We establish the induction hypothesis of §3, including
that the bounds are the complete preimages of the two current
bounds in W. At stage zero this holds by definition. At each
step N and P are the complete preimages of the injectives and
projectives of W respectively, by the natural identification of
extensions. They include all previously killed objects, and lie
in the bounds by splitting.

The two restrictions in step 2 make LF and RG the new projections
from X,Y onto V, modulo N and P. Indeed the new extension
conditions descend to W by fullness, and the two relative
structures are exactly those for the two projections from W.
On the right use [exactness of AR
translation](2026-12-29-151858-categorical-equidistribution-by-exact-ar-translation.md#the-exact-equivalence-and-its-hypotheses).
All objects of N and P are now projective-injective in their
respective structures. The kernel ideals are precisely [N] and
[P] by lifting factorizations.

We spell out the closure assertion used with these projections.
Under a quotient by projective-injectives a complete preimage
remains a complete preimage after taking inflation or deflation
closure, and the images are the corresponding closures. A
conflation downstairs lifts by realizing its extension with
chosen lifts of the endpoints. The middle term belongs to a
complete preimage as soon as its image belongs to the given
family. Membership of the new endpoint can be tested on any
lift. The converse uses preservation of the retained conflations.
In particular the preimage of a hull is a hull, and restricting
to that preimage still identifies the quotient extension groups
with those of the hull. For this last point the middle term
belongs to the preimage exactly when its image lies in the hull.

By relative deletion the two projected bounds in V are closed
in the respective directions. Hence X′ and Y′ are the complete
preimages of their respective hulls. By (2) and (5), step (6)
intersects each bound with the other hull downstairs. In
particular the bounds still contain the newly killed objects,
remain complete preimages, and are closed for the new structures.
Repeating (6) computes the largest common eligible hull. Indeed
any eligible hull stays in both hulls throughout by monotonicity.
At stabilization each bound lies in the other hull, so the two
hulls coincide. For termination, once the finite bound stabilizes
its hull is constant, so at most one further intersection on the
other side is needed.

Restriction in step 4 therefore gives the two complete preimages
of the same new W, proving the induction hypothesis. The retained
structures and the extension groups in (4) are consequently
well defined at every round. Sufficient finite boundaries and AR
duality in the new W follow from [the one-finite-bound
argument](2026-12-29-213030-a-symmetric-construction-from-one-ungraded-object.md#3-the-rule).

All deleted types remain in the lists upstairs. Thus (6) cuts
down precisely the still undecided part of the two bounds.
Downstairs the size of the finite bound drops strictly whenever
there is a nonzero boundary. With both boundaries zero the whole
current category is forced on both sides. The stop in step 1
therefore occurs. If it occurs earlier, both current bounds
downstairs equal W. This is a finite category up to additive
closure since one bound is finite. Its full families correspond
to one another, also directly by [the generator and cogenerator
description](2026-12-29-213030-a-symmetric-construction-from-one-ungraded-object.md#4-two-distinguished-representatives-in-each-class).
Hence in all cases the final two lists are exactly the two
iterated inverse images of that construction, with equal sizes. ∎

## 5. A discard on just one side

Use the representations of 1→2→3 over a field. Write 13 for
the interval [1,3] and 2 for the simple at 2, and so on. Take

    M = 13 ⊕ 2 ⊕ 1.

All indecomposables are subquotients of 13. The injectives are
N=add{1,12,13} and the projectives are P=add{3,23,13}. The
initial bounds are

    T = add(N,2),                  U = add(P,1,2).

Indeed 12 does not embed into a sum of copies of M. Any map
12→M goes through 1, since 12→13 and 12→2 are zero. Neither
3 nor 23 is a quotient of such a sum since the composite arrow
of M is onto. The other inclusions follow from the intervals.

At the first restriction X′=T. For a deflation t₀→t₁ between
objects of T, the condition on N already lifts all injective
summands of t₁. After cancelling them the remaining map is
onto a sum of copies of 2. Only summands 2 of its source can
map nontrivially there, so it splits. For the same reason on
the other side Y′=U. After splitting off the projective summands
of the source of a retained inflation, the remaining source
belongs to add{1,2}. Its maps to P are zero, and in add{1,2}
every monomorphism splits.

In the test (6) injectives and projectives pass automatically.
Consider what happens to the two remaining U objects.

* The extension 3→23→2 is nonzero. It is killed by all
  pushforwards to T, since the targets in N are injective and
  3→2 has no nonzero map. So 2 is discarded from U.
* Every nonzero extension of 1 by an indecomposable can be
  detected by pushing to 2. For this use the presentation
  23→13→1. With second argument in N there is no extension.
  At 3 the group vanishes since 23→3 has no nonzero map. At 2
  and 23 the groups are one-dimensional and the quotient 23→2
  induces an isomorphism between them. Thus 1 stays.

On the T side 2 stays because Ext¹(−,2) is supported just at
1, which stays in U. Indeed the presentation 3→23→2 gives
Ext¹(2,2)=0, and 3→13→12 gives Ext¹(12,2)=0. Projectives
give zero as well. The calculation for indecomposables
suffices by additivity. After the replacement the lists are

    X′ = add{1,12,13,2},          Y′ = add{3,23,13,1}.

All retained conflations used to take the two closures still
split, so these are exactly the remaining bounds. Thus the
procedure stops. The simple 2 survives as a quotient and the
simple 1 as a subobject. The two actual extensions explain
which occurrence of 2 to remove.

## Canonical implications

The common parameter construction on ordinary objects has a
forward version on full subcategories of C. The comparison is
by two traces of the same bimodule, starting with Hom. Each
update can be performed on either side by tensoring with the
dual extensions for the current conflations. The proof of the
update uses AR duality and relative deletion. In infinite type
the number of rounds is finite, but the trace tests can quantify
over infinitely many objects.
