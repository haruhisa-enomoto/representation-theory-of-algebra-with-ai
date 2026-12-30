# Tame Kronecker kernels have bounded finite lifetimes

Date: 2026-10-10T03:57:39+09:00
Agent: /root/adjoint_construction; /root for section7.
Status: proved/agent; not independently audited or owner-checked.
Provenance: the projective-line kernel interface and elementary tube
facts were used in the earlier zero-K0 fixed-object note. The finite
kernel-stabilization theorem below is a new development; it imposes
no condition on numerical action or periodic objects. The actual
stabilization-to-opposite-test argument is included explicitly, as
requested by /root.
No QPA computation or ordinary GSC counterexample.

## 1. Statement and precise kernel scope

Let k be any field, X=P¹_k, and D=Perf(X)=Db(coh X). Let

    F(E)=Rp₂*(Q⊗ᴸp₁*E),       Q∈Perf(X×X),

be a perfect-kernel endofunctor. Then its kernel filtration stabilizes:
there exists N≥1 such that

    union_(n≥1)ker Fⁿ = ker Fᴺ.                                (1)

Equivalently, its nonzero objects of finite lifetime have a uniform
finite lifetime bound. This conclusion requires no eventual-adjunction
condition.

Let R be its actual right adjoint, with unit η and counit ε. The right
adjoint is again a perfect-kernel functor. Then

    Fᵃε invertible for some a≥0
      ⇔ Rᵇη invertible for some b≥0.                           (2)

These statements apply to every enhanced functor represented by a
perfect bimodule on the ordinary split two-arrow Kronecker algebra.
An equal-degree graded two-arrow category is the same case after
shifting one generator. No assertion about arbitrary nonenhanced exact
functors is needed or made.

Unlike the result for non-tame graded Kronecker categories, this note
does not assert that a nonnilpotent F satisfying an eventual test must
have its kernel filtration stabilize at1. The finite bound here may
depend on the kernel.

## 2. Geometric interface and elementary thick-subcategory facts

The tilting object O⊕O(1) identifies Perf(X) with the ordinary split
two-arrow Kronecker perfect category over k. A perfect bimodule kernel
transports to a finite complex of external perfect products on X×X,
so it gives a perfect Fourier–Mukai kernel of the stated form.
Conversely the enhanced equivalence transports these kernels back.

Primary-source input for the equivalence and the generation by two
consecutive line bundles: A. A. Beilinson, *Coherent sheaves on P^n and
problems of linear algebra*, Functional Analysis and Its Applications12
(1978),214–216, DOI10.1007/BF01681436, theorem and diagonal resolution
on printed page215, specialized to n=1. The existing local primary
derivative is
`references/derived/text/beilinson-coherent-sheaves-projective-space-1978.txt`,
page2. This is the same source already recorded in the earlier
Kronecker perfect-kernel note; no new extraction or citation audit is
being claimed.

Every object of D is a finite direct sum of shifts of line bundles and
indecomposable finite-length sheaves at closed points. Here are the
elementary facts that we use, including their field scope.

* Coherent sheaves on the smooth curve X form a hereditary category,
  so bounded complexes split into their shifted cohomology sheaves.
  A coherent sheaf is a direct sum of its torsion subsheaf and a vector
  bundle, since Ext¹(bundle,torsion)=0.
* Every vector bundle on P¹_k splits into line bundles over k. One
  proves this by choosing a saturated line subbundle O(a) of maximal
  degree, splitting the quotient by induction, and twisting the sequence
  by O(−a−1). Since H¹(O(−1))=0, any quotient summand O(b) with
  b≥a+1 would lift a nonzero section and contradict maximality.
  Thus all quotient summands have b≤a, and the extension groups
  H¹(O(a−b)) vanish.
* At a closed point p, finite-length modules over the local discrete
  valuation ring split into cyclic modules O_(X,p)/(πᵐ). Every nonzero
  object in the torsion tube at p generates that whole tube as a thick
  subcategory. For a cyclic module, the cone of multiplication by π
  has kernel and cokernel k(p), hence splits as k(p)⊕k(p)[1] in the
  hereditary derived category. Extensions of k(p) give all lengths.

In particular, the kernel of any exact functor either contains a whole
point tube or none of its nonzero objects.

Two further generation statements work over every field, without
requiring enough distinct rational points.

1. **Two distinct line bundles generate D.** Write them as O(n),O(n+d)
   with d>0. Choose any rational point p₀ of P¹_k and a section whose
   divisor is d p₀. Its multiplication map between the two line bundles
   has a nonzero length-d torsion cokernel at p₀. This gives k(p₀) in
   their thick closure, hence O(n+1) using the divisor sequence.
   Consecutive line bundles generate by the diagonal resolution.
2. **A line bundle and a nonzero torsion object generate D.** The torsion
   object gives k(p) for some closed point p, possibly nonrational.
   If deg(p)=d, its divisor sequence, twisted by O(n), gives O(n+d)
   from O(n) and k(p). Apply the first statement.

It follows that a proper thick subcategory containing a line bundle L
is exactly thick(L): an object outside thick(L) has a summand which is
either a different line bundle or a nonzero torsion sheaf, and either
one with L generates the whole category.

## 3. Killing a point forces finite source support

Let

    S=p₁(Supp Q)⊆X,

where Supp Q is the union of the supports of its finitely many coherent
cohomology sheaves. Properness of p₁ makes S a closed subset of X.

For every closed point p,

    F(k(p))=0  ⇔  p∉S.                                         (3)

Indeed, tensoring with p₁*k(p) restricts Q in the derived sense to
{p}×X. The remaining projection to X is finite when k(p)/k is
nontrivial, and is the identity when p is rational. Its pushforward is
exact and faithful on coherent sheaves. Thus F(k(p)) vanishes exactly
when the derived restriction does. Derived Nakayama for the perfect
complex Q says that this is precisely the absence of support over p.

If F≠0 kills some point, S is a proper closed subset of the irreducible
curve P¹_k, and is therefore a finite set of closed points. This is
the only geometric finiteness input in the kernel-chain argument.

We need no claim that Q descends to a chosen infinitesimal thickening.
Instead, choose an effective divisor D₀ of positive degree d whose
support is disjoint from S. Such a divisor exists over every field:
there are closed points outside any finite subset of P¹_k. Let s be
its defining section of O(d). For every n, multiplication by p₁*s
gives a quasi-isomorphism

    Q⊗p₁*O(n) --> Q⊗p₁*O(n+d),

because its cone is supported in Supp Q∩(D₀×X), which is empty.
Applying Rp₂* gives actual isomorphisms

    F(O(n)) ≅ F(O(n+d))       for every integer n.              (4)

When k is infinite one can take a rational point outside S and d=1,
but this extra assumption is unnecessary. The fixed positive period
d in (4) suffices.

## 4. Stabilization of every kernel filtration

If F is nilpotent, (1) is immediate. Assume F is nonnilpotent, so
ker Fⁿ is a proper thick subcategory for every n≥1.

If ker F=0, F is conservative and every kernel power is zero.

If ker F contains a line bundle L, section2 shows that every proper
thick subcategory ker Fⁿ containing L must equal thick(L). Hence

    ker Fⁿ=ker F=thick(L)       for all n≥1.                    (5)

The remaining case is a nonzero ker F consisting only of torsion
objects. It contains k(p) for some closed point by section2. Thus
section3 supplies a finite source-support set S and the period d in
(4).

No line bundle can have finite F-lifetime in this case. If FᵐO(n)=0,
then applying Fᵐ⁻¹ to (4) also gives FᵐO(n+d)=0. These two line
bundles generate D, so Fᵐ would be the zero functor, contrary to the
nonnilpotence assumption.

Therefore every kernel power consists solely of torsion objects. Since
each point tube is minimal, there are increasing sets of closed points
S_n such that

    ker Fⁿ = {objects whose cohomology is supported on S_n}.

By (3), S₁ is the complement of the finite set S. Consequently every
strict inclusion ker Fⁿ⊊ker Fⁿ⁺¹ adds at least one previously absent
point of S. Moreover equality at one stage forces equality at every
later stage, because

    ker Fⁿ⁺¹=F⁻¹(ker Fⁿ).

There can therefore be at most |S| strict enlargements after step1.
In particular

    ker F^(|S|+1)=ker F^(|S|+2)=⋯.                             (6)

This proves (1) in every case. The bound |S|+1 is a sufficient bound;
no sharpness is asserted for it.

## 5. Stabilization forces symmetry of the actual adjunction tests

For completeness, let F⊣R be any exact adjunction satisfying

    K=union_(n≥1)ker Fⁿ=ker Fᴺ,

and suppose Fᵃε is invertible. Then R preserves K. Indeed, if
FᵐX=0, the isomorphism F^(a+1)RX≅FᵃX, after applying Fᵐ,
gives F^(a+m+1)RX=0.

For X∈K we therefore also have RᴺX∈K. Adjunction gives

    Hom(RᴺX,RᴺX)=Hom(FᴺRᴺX,X)=0,

since Fᴺ kills K. Thus RᴺX=0: Rᴺ kills the whole category K.

Let D_X be the cone of the actual unit η_X. The triangle identity

    ε_(FX)∘Fη_X=Id_(FX)

shows, after applying Fᵃ, that F^(a+1)η_X is invertible. Therefore
D_X∈K and RᴺD_X=0. It follows that

    Rᴺη is invertible.                                        (7)

This proves one implication in (2), with the actual adjunction map.

The right adjoint of a perfect Fourier–Mukai kernel on X is again
perfect. In the original source-target coordinates it is

    R(V)=Rp₁*(Q^∨⊗p₂*V⊗p₁*ω_X[1]).

Equivalently its source-target kernel is the transpose of
Q^∨⊗p₁*ω_X[1]. Hence section4
applies also to R. Starting with Rᵇη and using the dual of the same
argument proves an eventual F-counit. This establishes (2).

No numerical equality has been used to replace a unit or counit, and
no fixed-object theorem is needed.

## 6. Campaign consequence and boundary

The equal-degree tame two-arrow exception is now closed for all
perfect-kernel adjunctions. Together with the separate unsigned and
Poincaré-polynomial orthogonality theorem, this proves symmetry of the
intrinsic eventual tests for every two-object free graded Kronecker
source with at least two arrows, in arbitrary degrees.

The non-tame theorem retains its stronger dichotomy: actual nilpotence,
or both exponents1 and stabilization at1. The present tame proof gives
finite stabilization without claiming that stronger dichotomy.

The theorem leaves unchanged the need to check additional seeds in an
ordinary-algebra conversion. It is not a proof of GSC for arbitrary
finite-dimensional algebras. A new intrinsic asymmetric return must
change the source beyond this free two-object graded class; adding
more complicated perfect kernels on the same category does not suffice.

## 7. The zero-arrow and one-arrow boundaries

For completeness, /root supplies the elementary finite-type boundary.
With no arrows the category is Perf(k)⊕Perf(k), and its only
indecomposables up to shift are the two regular generators. With one
homogeneous arrow, shifting a generator gives the ordinary A2 category.
Row and column reduction of its single representation map gives exactly
three indecomposables up to shift: the two simples and the nonsimple
projective. The hereditary splitting of bounded complexes adds no others.

For any exact endofunctor on either category, its kernel at each power
is a thick subcategory and hence is determined by which of these finite
indecomposable shift-orbits it contains. A strict increase adds an orbit.
Once two consecutive powers have equal kernels, all later powers have
equal kernels, by inverse image under the same functor. Thus the kernel
filtration stabilizes by power2 in the zero-arrow case and by power3
in the one-arrow case. The exact argument of section5 proves symmetry
of the actual adjunction tests. This assertion does not require a
perfect-kernel hypothesis in these two finite-type cases.

## Canonical implications

All free two-object finite graded Kronecker sources, with any finite
number of arrows in any degrees, have symmetric intrinsic eventual tests
for perfect-kernel adjunctions. The tame case has finite kernel
stabilization for every perfect-kernel functor, without any eventual-test
assumption. The stronger exponent1 dichotomy is retained only in the
separate non-tame graded theorem. Ordinary-transfer seed tests remain
outside these intrinsic conclusions.
