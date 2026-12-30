# Annihilators detected at quasi-length four

Date: 2026-11-06T13:10:03+09:00
Agent: Codex

Status: proved/agent. This is a necessary condition for Problem 12, not a
resolution. Not independently audited or owner-checked. No computational
evidence is used.

## 1. A finite obstruction

Let k be algebraically closed, A a finite-dimensional k-algebra, and T a
homogeneous tube with quasi-length-n modules S_n. If an additive controlled
exact embedding F:L→mod A has T in its essential image, then

```text
ann_A S_4 = ann_A T = ⋂_(X∈L) ann_A F(X).
```

In particular, ann_A S_n is constant for n≥4. For a faithful tube,
S_4 must be a faithful A-module. A connected tame algebra with such a
tube and ann_A S_4≠ann_A S_5 would therefore refute Problem 12.
More generally, a strict inclusion ann_A S_m ⊊ ann_A S_4 for any m>4
would suffice; equality at just the fourth and fifth terms does not by
itself certify stabilization for an arbitrary tube.

Here ann_A T means the intersection of the annihilators of all modules
in T. No general annihilator stabilization theorem for arbitrary tubes
is being asserted.

## 2. Proof for a linear exact functor

First let G:L→mod A be any k-linear exact functor. It need not be
controlled or faithful. Restrict it to P_1,P_2, obtaining the pencil
Z=(U,V;g_0,g_1). By claim 5, after forgetting A,

```text
Z ≅ ⊕_(i=0)^3 P_i^(m_i).
```

The A-action is an algebra homomorphism A→End_K(Z). Under this
decomposition, a block of an endomorphism from P_i to P_j is a homogeneous
binary form of degree j−i when j≥i, and zero otherwise. In particular
all its degrees are at most three. The polynomial model and its behavior
on regular modules are proved in the
[graded-form note](2026-11-06-124532-problem-12-graded-obstruction.md).

For a∈A, write the corresponding block matrix as P_a(x,y). After
normalizing a chosen regular parameter to zero, its action on G(R_(0,4))
is P_a(1,J_4(0)). Each block is a polynomial of degree at most three.
The matrices 1,J_4(0),J_4(0)²,J_4(0)³ are linearly independent. Therefore

```text
a G(R_(0,4))=0
  ⇔ every coefficient of every block of P_a(1,t) is zero
  ⇔ P_a(x,y)=0
  ⇔ aU=aV=0.
```

For the middle equivalence, a homogeneous form is determined by its
restriction x=1. The argument is blockwise, so blocks with different
degrees cannot cancel one another.

The objects P_1,P_2 form a projective generator of L and every object
has the presentations used in the exactness note. Thus a kills U,V if
and only if it kills every value of G. We have proved

```text
ann_A G(R_(λ,4)) = ⋂_(X∈L) ann_A G(X) = ann_A(U⊕V)
```

for every λ∈P¹(k). A source arrow change handles λ=∞ and changes
neither the image class nor its common annihilator. The same proof works
at every quasi-length n≥4. This statement applies even when the regular
images are decomposable or belong to no tube.

## 3. Additive controlled embeddings

Now assume F is as in section 1. Claim 4 gives a source parameter whose
entire tube is sent to T, preserving quasi-length. Normalize that parameter
to zero. Section 7 of the
[exactness note](2026-11-06-113226-problem-12-exactness-test.md)
constructs a k-linear faithful exact functor G with the same U,V,g_0,g_1
and G(R_(0,n))≅S_n for all n≥1. Hence section 2 gives

```text
ann_A S_4 = ann_A(U⊕V).
```

Every value of the original additive F is a quotient of a finite direct
sum of U,V, using its exact images of the projective presentations.
Conversely U,V are themselves values of F. Therefore its common
annihilator is also ann_A(U⊕V). Finally, every S_n is a value of G,
so ann_A(U⊕V) annihilates the entire tube, while the common tube
annihilator is contained in ann_A S_4. This proves all equalities.

This proof does not transfer control from F to G. It uses only their
common projective data and their agreement on the specified tube.

## 4. Quotient reduction and its limit

For any homogeneous tube T of mod A, put I=ann_A T and B=A/I.
The almost split sequences of T remain almost split in mod B: their
terms are B-modules, and their factorization property restricts to the
full subcategory mod B. Consequently T is also a homogeneous tube of
mod B, now faithful. If A is tame, B is tame. The algebra B is connected:
an indecomposable module belongs to one factor of a product, the tube's
connected almost split sequences keep all its modules in the same factor,
and faithfulness excludes any other nonzero factor.

Thus proving Problem 12 for faithful homogeneous tubes would prove it
in general. Indeed a controlled exact embedding into mod B remains
controlled and exact after inflation to mod A, with the same B-module
control objects; Hom spaces and factorizations through those objects do
not change. The reverse universal implication is immediate because
faithful tubes form a subclass of the problem's instances.

For an embedding F already given into mod A, the equality in section 1
shows that its values are all annihilated by I, so its underlying exact
functor takes values in mod B. This does **not** on its own show that
its original control class can be replaced by B-modules. Replacing a
control object C by its I-annihilated submodule or by C/IC can introduce
new factorizations. No instancewise equivalence of controlled embeddings
under passage to B is claimed.

## Canonical implications

The necessary conditions in claim 4 now include annihilator stabilization
at the fourth tube module. This is a concrete finite rejection test when
an explicit later module has a smaller annihilator. A search must still
certify tameness, identify the actual homogeneous tube and its quasi-lengths,
and compute annihilators exactly; a parameterized family alone is not enough.
No tube violating this bound has been established in the campaign.
