# Module categories with all subobjects in a large tilted heart

Date: 2026-12-22T01:23:11+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be finite-dimensional and E-finite over a field k. Use the
large HRS heart in degrees −1,0 for (𝒯,ℱ)=(Gen t,t^⊥), induced
by (t,f) in finite left modules. A k-algebra R is locally
finite-dimensional if every finitely generated k-subalgebra
is finite-dimensional. We use unital algebras and left modules.
Countable dimension includes finite dimension.

## Statement

Suppose A is split and t is not functorially finite. The following
are equivalent for a k-algebra R.

1. R is locally finite-dimensional of at most countable dimension.
2. Mod R embeds k-linearly, fully faithfully and exactly in this
   heart, with image closed under all subobjects and quotients.
3. There is such an embedding V↦Φ(V)[1] with Φ:Mod R→Mod A
   preserving all colimits, taking exact sequences to pure exact
   sequences, and landing in the core t^⊥∩{}^⊥f.

In 3 the embedding into the heart also preserves all colimits.
For V nonzero, dimₖ Φ(V)=max(ℵ₀,dimₖ V). **Every** nonzero
Φ(V) has the same finite submodules up to isomorphism, and
these may be prescribed as those of any infinite almost torsion
H in a part of size κ=|k|^{ℵ₀} from
[Claim 164](2026-12-22-012045-varying-an-infinite-simple-with-its-finite-submodules-fixed.md).
Such a part always exists at the indicated pairs.

The necessity holds for every E-finite A at every pair. For
sufficiency at a particular part without a splitting assumption
it is enough that the part have a member H with End(H)=k.

As special cases, every countably dimensional locally finite
division k-algebra occurs as the endomorphism ring of an infinite
almost torsion module at each such pair of a split algebra.
These are all the possible endomorphism rings of those modules.
For arbitrary k-algebras R satisfying 1, the submodules of an
R-module V, with their inclusions, are **exactly** the subobjects
of Φ(V)[1] in the whole tilted heart. In particular every simple
R-module gives a simple there, regardless of its dimension.

## The necessity

In 2 the image Z of the left regular module is finitely generated
in the heart. Indeed every directed union of subobjects equal
to Z corresponds to a family of left ideals whose union is R.
Otherwise the image of that proper union is a proper subobject
containing the family. Thus one of the ideals is R. By the
[endomorphism theorem for finitely generated heart objects](2026-11-25-224654-endomorphisms-of-finitely-generated-objects-in-tilted-hearts.md)
End(Z)≅Rᵒᵖ is locally finite-dimensional.

It also has at most countable dimension. Here are details of
this bound. Write 0→M[1]→Z→T→0 for the canonical sequence.
As in the cited theorem, T is finite, M∈ℱ has a finite submodule
N with M/N∈𝒯, and Z is a quotient of a small heart object.
There is a countable sequence of compact torsion subclasses
Fac P_i exhausting t by the
[countability argument](2026-12-22-005414-infinite-simple-objects-at-every-non-functorially-finite-pair.md).
Each trace in M/N is finite since Hom(P_i,M/N) embeds in
Ext¹(P_i,N), so M is countably dimensional. Maps from a small
heart object to Z form a space of at most countable dimension,
by the canonical sequences and the finite presentations for
ordinary Hom and Ext¹ from finite modules. Precomposition with
the small epimorphism embeds End(Z) into such a space.

## The embedding

Fix a scalar H in the prescribed part. Put s=s_H, its finite
left Hom-perpendicular. Thus Hom(B,H) is infinite-dimensional
for every finite B outside s. We use the
[finite enlargement tests and interpolation of Claim 164](2026-12-22-012045-varying-an-infinite-simple-with-its-finite-submodules-fixed.md).
Write R as the union of a nested sequence of finite-dimensional
unital subalgebras R_i. At each i choose a k-basis r_{i,l} of
R_i including the identity.

Use the finite bricks W_i⊆H and enlargements X_i⊆H from
that construction with both tests on sums. We recall exactly
the data used.

* Every finite submodule of H embeds into some W_i. Each W_i
  is in s^⊥. For all Z∈s^⊥ the joint evaluation
  Hom(W_i,Z)⊗_{End(W_i)} W_i→Z is monic.
* For z∈W_i^m with independent coordinates, X_i^m/Az∈t.
  For the first i positive labels Q at t, every extension of
  Q by W_i^m on pushout to X_i^m contains a t-submodule
  surjecting onto Q. These hold for every m. A positive
  label is a nonzero module in t with every proper submodule
  in f. They are countable up to isomorphism.
* At step i there is a space of maps W_i→W_{i+1} extending
  to X_i, of arbitrarily large prescribed finite dimension.
  Choose from it maps a_{i,l}, one for each r_{i,l},
  independent on the right over End(W_i). This is possible
  since dimₖ End(W_i) is bounded by the fixed d of Claim 10.
  The row of these maps from a direct sum of copies of W_i
  is monic by joint evaluation.

For a left R-module V put

    Φ(V) = colim_i (W_i⊗ₖV,  u_i = Σ_l a_{i,l}⊗r_{i,l}).

This uses the operators on V, with morphisms induced by
1⊗g. It is the same kind of construction as in
[Claim 155](2026-12-22-003620-modules-as-unions-of-copies-of-one-sequence-of-bricks.md),
now with one whole subalgebra acting at each stage. The
identity term and the injective row give monic transitions,
so Φ is faithful and the dimension assertion follows. It
preserves all colimits by construction. Exact sequences are
termwise split as A-modules before taking the filtered colimit,
so go to pure exact sequences. All images lie in s^⊥ by
finite presentation of the tests.

We explain in detail why all heart subobjects are recovered.

### The coefficients of a vector

For z∈W_i⊗V let L_i(z)⊆V be the span of its slices by
linear forms on W_i. It is finite-dimensional. When passing
to the next step, the monic row of a_{i,l} allows linear
forms to be prescribed separately on each copy. Hence

    L_{i+1}(u_i z) = R_i L_i(z),
    L_j(z) = R_{j−1} L_i(z)     for j>i,                      (1)

writing z also for its images. The second equality uses the
nested **subalgebras**. In particular an R-submodule W⊆V
satisfies

    z∈Φ(W)   ⇔   L_i(z)⊆W.                                    (2)

Here the forward implication follows because the spans only
increase at later stages.

For 0≠z at stage i, put W=R L_i(z). Then

    Φ(W)/Az ∈ 𝒯.                                              (3)

Indeed any y∈Φ(W) has its coefficient span, at some common
stage h≥i, in R L_i(z). For all sufficiently large j>h
it therefore has L_j(y)⊆L_j(z), by (1) and finite dimension
at h. Choose a basis of L_j(z) of size m. In the corresponding
coordinates z is a tuple of m **independent** vectors of W_j.
The map to the next stage on W_j⊗L_j(z) extends to
X_j⊗L_j(z) by the extensions of the arrows, and lands in
W_{j+1}⊗W on that enlarged domain. Modulo Az it factors through
X_j^m/Az, a member of t. Thus y modulo Az lies in the image
of a module in t. This proves (3).

All nonzero Φ(V) have precisely the finite
submodules of H, since they contain copies of all the W_i,
and finite sums of copies of W_i embed in H by Claim 164.

### The degree-zero test

If Φ(V)⊆Y∈ℱ then Y/Φ(V)∈ℱ. Otherwise the quotient contains
a positive label Q. The resulting extension of Q by Φ(V)
comes from some W_i⊗L for finite-dimensional L⊆V and i
sufficiently late for the test on Q. Indeed ordinary Ext¹(Q,−)
commutes with filtered colimits by finiteness of the first
three projectives in a resolution of Q. After enlarging to
X_i⊗L the middle term has a t-submodule surjecting onto Q.
The extension of the transition maps carries this submodule
into Y still surjecting onto Q, a contradiction. Equivalently
Φ(V)[1] has no nonzero heart subobject in degree zero, by
the cohomology sequence of a monomorphism T→Φ(V)[1] for
T∈𝒯.

### All subobjects and morphisms

Let U[1] be a shifted subobject of Φ(V)[1] in the heart.
Then U is an ordinary submodule with Φ(V)/U∈ℱ, by taking
cohomology. For every nonzero z∈U, (3) forces Φ(R L_i(z))⊆U.
Taking the sum over z gives U=Φ(W) for the sum W of these
R-submodules. Conversely each such W gives a shifted subobject
by exactness. Formula (2) recovers W uniquely, including the
order of inclusions. This proves the remaining core condition
too. The kernel of any map Φ(V)→Y∈f has ordinary quotient in
ℱ, so is of the form Φ(W). Its quotient Φ(V/W) is finite,
which forces V/W=0 by the size formula.

An arbitrary heart subobject has canonical sequence with
shifted subobject and remainder in degree zero. Quotient out
the shifted subobject Φ(W)[1] just computed. That remainder
now embeds in Φ(V/W)[1], so vanishes by the degree-zero test.
This proves the entire subobject assertion. It also gives
fullness. The graph of any morphism Φ(V)[1]→Φ(V′)[1] is a
subobject of Φ(V⊕V′)[1], hence comes from an R-submodule.
Its projection to V has invertible image under the exact
faithful functor, so is invertible. Thus the submodule is
the graph of an R-map inducing the given morphism.

Exactness in the heart follows by shifting the ordinary short
exact sequences. Coproducts of these shifts are shifted
coproducts and exactness then gives preservation of all
colimits. This completes the construction. To realize a given
locally finite-dimensional division algebra D, take R=Dᵒᵖ and
the simple left regular module. Necessity follows by applying
the finitely generated object argument to a simple.

## A characterization over arbitrary fields

For any finite-dimensional A, E-finiteness is equivalent to
the condition that every k-linear full exact copy of a module
category Mod R closed under subobjects and quotients in any
of these hearts has R locally finite-dimensional of at most
countable dimension. Necessity was proved above. In the
E-infinite case the [exceptional heart](2026-12-22-005414-infinite-simple-objects-at-every-non-functorially-finite-pair.md)
has a simple G[1] from a generic brick. Sums of this simple
give such a subcategory equivalent to Mod End(G)ᵒᵖ, by the
ordinary semisimple argument. Its division endomorphism ring
is not locally finite-dimensional by the finite action matrix
argument of the endomorphism theorem cited above.
