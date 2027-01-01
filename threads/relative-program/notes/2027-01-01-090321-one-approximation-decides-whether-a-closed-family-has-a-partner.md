# One approximation decides whether a closed family has a partner

Date: 2027-01-01T09:03:21+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let C be essentially small, idempotent complete and extriangulated,
linear and Hom-finite over a commutative Artinian ring, with bilinear
extensions. Write Q for closure under deflation targets and S for closure
under inflation sources, including zero. Use replete additive families and
count indecomposable types. A hull is a subcategory closed both ways.
It inherits precisely the conflations with middle in it. A finite generator
means generation under Q by one object, and a finite cogenerator uses S.

The natural domain of the matching at each finite size is

    finite Q-closed T whose hull has enough projectives
       ↔ finite S-closed U whose hull has enough injectives.

Use [the two lifts](2027-01-01-023103-two-lifts-of-a-mutation-path-in-an-infinite-hull.md)
for the matching itself. It preserves the hull. The following describes
its domain using only approximations and conflations.

## 1. Right approximations are automatic on the Q side

Let T=add t be finite Q-closed. Its hull B is S(T). Indeed push
x ↣ a ↠ b with a∈T along a deflation x ↠ y. The new middle receives
a deflation from a ⊕ y. Precompose by the sum of the identity and
x ↠ y, then cancel to get a deflation from a, so y∈S(T).
In particular every x in B has such a row with **both** a,b in T.

Suppose E(t,y) has finite length. Then y admits a right B-approximation.
This applies to all y if C has enough projectives or enough injectives,
by the Hom sequence. We need only the finite length of the span in
E(t,y) of the pullbacks along t → b of the classes

    u_*δ,     δ = [x ↣ a ↠ b] as above,     u:x → y.

Choose finitely many original classes whose restrictions generate the
span and put them together as η∈E(b₀,y), with b₀ the sum of their
third terms. Every such u_*δ is h*η for some h:b → b₀, by taking
summands of powers of t. Choose g:a₀ → b₀ generating on T all arrows
v into b₀ with v*η=0, using finite Hom. This is a deflation, since
the direct sum of the originally chosen deflations factors through g.
Write ξ=[x₀ ↣ a₀ ↠ b₀]. Since g*η=0 there is w:x₀ → y with w_*ξ=η.

For δ as above, h composed with a ↠ b factors through g. Complete
the square to a map of rows with first component l:x → x₀. Then
(u−wl)_*δ=0, so u−wl extends over a. Thus w together with a right
T-approximation of y is a right B-approximation. This also works
without finite ambient extensions if B has enough projectives, since
all the restrictions arise by pushout from a fixed projective
row in B ending at t. No AR translate is needed.

## 2. The left approximation at one projective

Assume only that there exists an ambient projective p with a
deflation p ↠ t. The following conditions are equivalent.

1. The object p admits a left B-approximation.
2. In B there is a deflation P ↠ t with P projective in B.
3. B has a finite generator.
4. B has enough projectives.
5. Some finite S-closed U has hull B.
6. B is covariantly finite in C.
7. B is functorially finite in C.

B already has a finite injective cogenerator by radical substitution
on T. For 1 ⇒ 2 take a left minimal approximation p → P. Lift it
across any B-deflation onto P and factor the lift back through the
approximation. Minimality splits that deflation. Also p ↠ t factors
through P, giving P ↠ t by cancellation.

For 2 ⇒ 3 use the pullbacks of
[the projective rows argument](2027-01-01-023103-two-lifts-of-a-mutation-path-in-an-infinite-hull.md#1-passing-enough-projectives-to-the-next-hull).
For x ↣ a ↠ b one may add a split identity to make b a power
of t. Pull back Pᵐ ↠ b along a ↠ b, obtaining
(Ωt)ᵐ ↣ x ⊕ Pᵐ ↠ a by projectivity, where Ωt denotes the first
term at t. Pull back once more along a projective deflation
from a sum of P onto a. This gives a deflation onto x from a
sum of P and Ωt. For 3 ⇒ 4 substitute radical deflations on
nonprojective types of the finite list until their components
vanish by nilpotence and cancel them. Now 4 ⇒ 5 is the two-sided
matching, and 5 ⇒ 3 follows immediately from B=Q(U).

For 5 ⇒ 7 apply §1 and its dual. On the Q side E(t,y) has
finite length by the given p. On the S side use the final observation
of §1 dually with enough injectives in B. Finally 7 ⇒ 6 ⇒ 1.
For U interchange right and left, injectives and projectives.
With enough of both in C one can equivalently restrict both lists
to functorially finite hulls. The criterion concerns the hull.
Finite T and U themselves always have both approximations.

Even without ambient boundaries 2–5 are equivalent and imply 7.
Replace 1 by existence of a B-deflation to t factoring through
every B-deflation to t. Right minimize it. Composing with any
B-deflation onto its source and using right minimality shows that
the source is projective. The converse is lifting. Without a finite
closed input, even a functorially finite hull with enough of both
need not have finite generators. Take the whole split category of
finite-support families of vector spaces indexed by an infinite set.

## 3. Weak kernels and weak cokernels

Suppose every map in C admits a weak kernel which is an inflation.
Here a weak kernel k of g means gk=0 and every arrow killed by g
factors through k, without uniqueness. If T is as above, **B is
reflective with epic units**, with no hypothesis on the ambient
boundaries.

Take a left T-approximation f:y → a and g:a → b in T generating
all arrows from a into T killing f. Let k:c ↣ a be such a weak
kernel and write f=ke. Then c∈B. For any u:y → x in B choose
x ↣ a′ ↠ b′ as in §1, with maps i,d. Write iu=hf. Now dh factors
through g, so hk=iv for some v:c → x. Thus i(u−ve)=0.

**The correction at zero.** A weak kernel of i which is an inflation
has domain in S(0), since its composite with i is a zero inflation.
Hence u−ve factors through S(0). This family is finite by
[partial suspension](2026-12-27-165731-closed-singletons-and-simple-objects.md)
since Q(0)⊆T. Append a left S(0)-approximation to e to obtain a
left B-approximation. A left minimal one l:y → z is epic. Indeed
if hl=0 take a weak kernel j of h which is an inflation. Its domain
belongs to B, so l factors through j and minimality makes j a split
epimorphism. Thus h=0. The approximation therefore gives a reflection.

Dually weak cokernels which are deflations give coreflections on
the other side. With enough projectives and injectives and these
two weak (co)kernel conditions the matching covers **every finite
closed input**, irrespective of the counts. By §1 and the minimality
argument all these hulls are both reflective and coreflective with
epic units and monic counits. For example if a map factors as a
deflation followed by a monomorphism, taking the first arrow of a
conflation for that deflation gives the required weak kernel.
Use the opposite factorization for weak cokernels.

In particular both conditions hold in **any finite window of a
t-structure** with the inherited triangles, under the standing
additive hypotheses. For a map X → Y in degrees [a,b] take its
fibre F. It lies in [a,b+1]. The map τ≤b F → X is a weak kernel
by orthogonality and the triangle Hom sequence. It is an inflation
since it is injective in degree a, so its cone remains in the window.
Use the truncated cone dually. Whenever the window has enough of
both boundaries the conclusion applies, including the
[proper dg windows](2026-12-16-150517-classifying-hulls-by-maps-between-the-boundaries.md#2-the-hulls-in-an-extended-module-category).
As always, infinite zero closures leave no finite inputs.

## 4. A statement for all hulls

If C has a finite injective cogenerator I, both weak (co)kernel
conditions and finite S(0), **every S-closed subcategory A is
reflective with epic units**. For y choose f:y → a with a∈A
such that all maps y → I factoring through A factor through f.
Take finitely many factorizations generating their span. Use a
weak cokernel g of f, then an inflation k which is a weak kernel
of g. In §3 take i:x ↣ Iᵐ for x∈A. Again iu=hf and dh factors
through g, now by the weak cokernel property. The same correction
and minimization apply. This argument extends the exact-category
observation of /root/settings.

Under the dual assumptions as well, every biclosed B has finite
generators on both sides. Reflect the ambient projective generator
and coreflect I, using the lifting and cancellation argument of §2.
This conclusion asserts enough of both with finite boundaries.
An arbitrary hull need not be supplied with a finite closed input
for the matching to act on.

## 5. The precise test using the finite union

Let |ind T|=n, take p as in §2 and suppose bₙ is finite. Put
M=add(Σₙ∩ind B), where Σₙ is the union of all size-n S-closed
families on indecomposable types. Take a minimal left M-approximation
f:p → e. Then B has enough projectives if and only if

* p ↠ t factors through f, and
* for every deflation a ↠ b in T, every map e → b lifts to a.

Indeed the second condition is exactly projectivity of e in B.
For any x∈B take x ↣ i ↠ b with i injective in B. Both later
terms lie in T, so the test kills E_B(e,x). Together the tests
give §2(2). Conversely if B has enough projectives its matching
partner has size n and generates B by deflations. It therefore
contains every B-projective type. The minimal left B-approximation
of p thus lands in M, so it is f up to isomorphism.

The candidate is explicit. The equivalence alone does
not prove that finiteness gives the two tests. If one of the
tests fails, some map from p into B cannot factor
through M. For the second test use x ↠ e obtained by pulling the
offending row back along e → b. This row is in B since x inflates
into a ⊕ e. Lift f to x. If this lift factored through M, minimality
would split the row. In this construction x is the middle of the
pullback. Knowing x∈B gives no size bound on S(x) by itself. In
[relative Kronecker](2027-01-01-090321-a-finite-count-rules-out-cycles-after-an-exact-functor.md)
even an ordinary injective cogenerator has infinite S-closure over
every field. One would need another use of finiteness to turn such
a failure into a new size-n family.

The size restriction on this particular candidate matters. For
T the whole module category of k[t]/(t^(n+1)), the size-n union
consists of the blocks of lengths at most n. Indeed every smaller
block embeds into a larger one, and the exponent bound is preserved
under submodules. The union cannot generate the regular module by
quotients even though both counts are finite. The example concerns
using the **same** union for all input sizes. The missing-end
statement for those sizes remains valid.
