# Strict growth for the four-dimensional noncommutative return

Date: 2026-10-10T04:35:31+09:00
Agent: /root/regular_ext_construction.
Status: proved/agent, not independently audited or owner-checked.
No computations, numerical census, or data outputs.

This continues the [actual L4 action and its strict maps](2026-10-10-041631-dense-zero-class-return-and-noncommutative-coefficient-detection.md). It proves that H=ab has no nonzero shifted periodic
perfect object for EVERY arrow tuple with a(E)=a(F)=L, retaining
the fixed noncommutative action in b. It does not classify arbitrary
endomorphism kernels on Perf(L), or different projective images for a.

## 1. Exact input and module conventions

Let

    L=k⟨c,η⟩/(c^2,η^2,cη),   |c|=0, |η|=1, d=0,
    Eη=L/(c,ηc).

The basis of L is 1,c,η,ηc, with ηc nonzero. Write Perf(L) for
right dg modules. The left quotient module Eη fits into the actual
exact sequence

    0→Eη --ι--> L→Eη→0,
    ι(1)=c,  ι(η)=ηc.                                      (1.1)

Thus -⊗L^L Eη detects zero objects, as proved previously: tensoring
this triangle makes P vanish whenever P⊗L^L Eη vanishes. For a perfect
P this tensor product has finite total cohomology, so

    d(P)=dim_k H*(P⊗L^L Eη)                                 (1.2)

is a finite integer, positive precisely for P≠0, and invariant under
cohomological shifts.

Let C be the mixed two-object category on E,F, with α1,α2 in
Hom^0(E,F) and β1,β2 in Hom^1(E,F). The actual generator G and the
left L action defining b:Perf(L)→C are the preceding construction:
in the ordinary A10 model, G=Cone(f:T→T), T=U⊕V,
f=[[x22,b1],[a1,0]], c acts by (b1,0) on the two cone terms, and
η is the identity from the source term to the target term.

In the free mixed model put

    U'=Tw(E⊕F1⊕F2, d=(β1,β2)),   T'=U'⊕F3,
    f:E→F2 by α2,   E→F3 by α1,   F3→F1 by Id.

Then G=Cone(f). The same left L action is strict in this model:
c sends F3_source to F1_source and is zero on target coordinates;
η sends each source coordinate to its matching target coordinate.
In particular ηc is retained as an actual nonzero chain map. Its
boundary homotopy is the source projection onto F3.

For the original functor a:C→Perf(L), both projectives go to L and

    α1↦1,   α2↦c,   β1↦η,   β2↦η.

Set H=ab. Its bimodule is a(G), with the inherited LEFT L action and
the RIGHT L coefficient action. We analyze it without replacing its
left action by the action on cohomology.

## 2. The finite left module controlling growth

For later generality take

    a(α1)=1,
    a(α2)=v+u c,
    a(βi)=λi η+μi ηc,                                      (2.1)

where all coefficients are in k. These are arbitrary arrow choices
with α1 fixed to the identity. Define the LEFT dg L-module

    W=a(G)⊗L^L Eη.                                         (2.2)

The image a(G) is finite semifree on the RIGHT, so ordinary tensor
computes (2.2). After this tensor, the right coefficients become
α2=v and βi=λiη. Change the F3 coordinate to r=F3+vF2, and put
p=F1, q=F2, e=E. Then on the four right Eη generators of T',

    d(e)=λ1 pη+λ2 qη,
    f(e)=r,   f(r)=p,   f(p)=f(q)=0.

The left action on Cone(f) remains c(r_source)=p_source, c=0
elsewhere, and η_source→target is the identity coordinatewise.

The q source and target coordinates with RIGHT coefficient 1 form
a strict direct summand Eη[1] of W. Left η maps the former to the
latter. No differential enters or leaves these two coordinates;
the internal q-component of d(e) has right coefficient η instead.

Here is the complete remaining left-module model. Use generators

    n0=r_source with right coefficient 1,       degree -1,
    n1=r_source with right coefficient η,       degree 0,
    e0=e_source with right coefficient 1,       degree -1,
    e1=e_source with right coefficient η,       degree 0,
    q1=q_source with right coefficient η,       degree 0.

The n0 and n1 generators are free LEFT L generators: their c-images
are the corresponding p_source coordinates, their η-images are the
r_target coordinates, and their ηc-images are the p_target coordinates.
Each of e0,e1,q1 generates a copy of the LEFT quotient module Eη.
Their actual differentials are

    d(n0)=ηc n0,
    d(n1)=ηc n1,
    d(e0)=η n0-λ1 c n1-λ2 q1,
    d(e1)=η n1,
    d(q1)=0.                                                (2.3)

These formulas specify all signs: the two negative terms in d(e0)
are the shifted source differential in the cone. Extending by the
left dg module rule gives d^2=0, using η^2=cη=c^2=0. They also
retain the ηc-boundary homotopy, rather than declaring ηc zero.

## 3. Two small coefficient modules

Define a finite LEFT dg module N whose underlying graded module is
free on n in degree 0, but whose differential is

    d(n)=ηc n.                                              (3.1)

No perfection, semifreeness, or compactness of N is asserted.
Define D on the underlying graded left module Ln⊕Eη e, with both
generators in degree 0, by

    d(n)=ηc n,   d(e)=η n.                                  (3.2)

This is well-defined because cη=0. There is an actual short exact
sequence of left dg modules, and hence a triangle,

    N→D→Eη→N[1].                                           (3.3)

These are finite-dimensional coefficient modules. Tensoring them
with a perfect right module always has finite total cohomology,
irrespective of their own perfection.

If λ2≠0, cancel the identity multiple from the Eη e0 coordinate
to Eη q1 in (2.3). This is an ordinary contractible pair of copies
of Eη. There is no incoming differential to e0 and no outgoing
differential from q1, so this cancellation adds no new differential
on n0,n1,e1. It is valid in LEFT dg L-modules, not merely vector
complexes. Consequently

    W ≃ Eη[1] ⊕ N[1] ⊕ D.                                 (3.4)

The shifted left module N[1] includes the standard sign on the
odd left action; under that shift its displayed generator differential
is again ηc times the generator, agreeing with n0 in (2.3).

If λ2=0, both q-coordinate pairs, with right coefficients 1 and η,
are isolated instead. Thus W has an actual direct summand

    Eη[1]⊕Eη.                                              (3.5)

No claim about the remaining summand in this case is needed.

## 4. Strict growth, including the actual nonsplit part

For perfect P, derived tensor associativity gives

    H(P)⊗L^L Eη ≃ P⊗L^L W.                                (4.1)

If λ2≠0, formula (3.4) therefore gives the exact equality

    d(H(P))=d(P)
       +dim H*(P⊗L^L N)+dim H*(P⊗L^L D).                   (4.2)

For P≠0 the last two terms cannot BOTH be zero. Otherwise (3.3)
would give P⊗L^L Eη=0, contrary to (1.1). Thus

    d(H(P))>d(P)   for every nonzero P in Perf(L).             (4.3)

If λ2=0, (3.5) instead gives d(H(P))≥2d(P), which implies the
same strict inequality. These arguments apply over every field.

The N,D pair is essential in the first case. We do not replace
either by its cohomology as a formal left module. In particular,
finite cohomology in two degrees does not justify a Postnikov
decomposition into augmentation modules for this positive dg algebra.
The exact triangle (3.3), not a cohomology dimension comparison,
is what makes the extra term in (4.2) nonzero.

## 5. No shifted periodic perfect object

Strict growth also proves H conservative. If P≠0 and p≥1, iterating
(4.3) gives

    d(H^p(P))≥d(P)+p.

Since d is shift invariant, an isomorphism H^p(P)≅P[t] is impossible.
Thus the original actual H=ab has NO nonzero shifted periodic perfect
object. Neither the zero intrinsic class of H(L) nor the strict
noncommutative action supplies a periodic witness in this family.

## 6. The second degree-zero arrow is the unit

The remaining cases require different actual cancellations; they do
not follow by interchanging α1 and α2 in G. Let the scalar part of
a(α1) be zero and that of a(α2) be nonzero. After scalar rescaling,
the RIGHT Eη reduction has f(e)=q and f(r)=p. The same notation as
section 2 now gives the complete left-module differential

    d(n0)=ηc n0,     d(n1)=ηc n1,
    d(e0)=η q0-λ1 c n1-λ2 q1,
    d(e1)=η q1,
    d(q0)=d(q1)=0,                                          (6.1)

where n0,e0,q0 have generator degree -1, n1,e1,q1 have degree 0;
the n-generators are free over L, and the e,q-generators generate
copies of the left module Eη. The coefficients involving c in αi
and involving ηc in βi vanish in the right Eη reduction. They have
not been set to zero in the original bimodule.

If λ2≠0, use the actual left-module changes of generators

    q1'=q1-λ2^(-1)ηq0+(λ1/λ2)c n1,
    e1'=e1-λ2^(-1)ηe0.

Both new quotient generators are annihilated by c, so these changes
respect the LEFT L action. Their differentials are

    d(e0)=-λ2 q1',     d(q1')=0,
    d(e1')=-(λ1/λ2)ηc n1.

Cancel e0,q1'. The remaining module is

    W ≃ Eη[1] ⊕ N[1] ⊕ D',                                (6.2)

where D' has underlying graded module Ln1⊕Eη e1', differential
dn1=ηc n1 and de1'=-(λ1/λ2)ηc n1. Thus there is again an actual
triangle N→D'→Eη→N[1]. The strict-growth argument of (4.2) applies
verbatim using that triangle.

If λ2=0, (6.1) has a direct summand K1 consisting of e1,q1 with
d(e1)=ηq1. The remaining module decomposes as N[1]⊕R, where
R contains n1,e0,q0. Its quotient by N is K0, the analogous two-cell
module on e0,q0. Thus

    W=N[1]⊕R⊕K1,
    N→R→K0→N[1],
    K0≅K1[1].                                              (6.3)

Each Ki is the two-cell cone of multiplication by η on Eη, with
the indicated shifts. Put V=P⊗L^L Eη. Then P⊗L^L Ki is the
corresponding cone of the degree-one, square-zero η-action on V.
If m=dim H*V and r is the total rank of that action on cohomology,
the cone has total cohomology dimension 2m-2r. The square-zero
relation gives r≤m/2, hence

    dim H*(P⊗L^L K1)≥d(P).                                 (6.4)

Moreover P⊗L^L K0=0 implies V=0: a square-zero map cannot be an
isomorphism on a nonzero object. Consequently if both P⊗N[1] and
P⊗R vanished, (6.3) would force P=0 by the detector (1.1).
For nonzero P at least one of those additional terms contributes
positive dimension. Equations (6.3)--(6.4) again prove strict growth.

This handles in particular the materially different tuple
α1↦0, α2↦1 with arbitrary βi. Its scalar cone consists of two
length-two chains, and the proof uses their actual coupling in (6.1).

## 7. Both degree-zero arrows are radical

Suppose both a(αi) have zero scalar part. After RIGHT Eη reduction
we have f(e)=0 and f(r)=p. With the same generators as in (6.1),

    d(n0)=ηc n0,     d(n1)=ηc n1,
    d(e0)=-λ1 c n1-λ2 q1,
    d(e1)=d(q0)=d(q1)=0.                                   (7.1)

If λ2=0, q0 and q1 give isolated copies Eη[1] and Eη. If λ2≠0,
put q1'=q1+(λ1/λ2)c n1 and cancel the contractible pair e0,q1'.
The remaining q0 and e1 then give those two isolated copies instead.
In either case W has Eη[1]⊕Eη as a direct summand, proving

    d(H(P))≥2d(P).                                         (7.2)

## 8. Complete scope of this actual-map family

A degree-zero arrow value is in k⊕kc and is a unit exactly when its
scalar part is nonzero. A degree-one arrow value is in kη⊕kηc.
The cases above are therefore exhaustive. When α1 is a unit, the
normalization to α1=1 used in section 2 is a change of basis of the
target regular projective image. It is a natural isomorphism of the
enhanced functor a and transports the full left action on a(G).

**Theorem.** Fix the noncommutative L action defining b. For EVERY
enhanced functor a:C→Perf(L) specified by a(E)=a(F)=L and arbitrary
closed arrow values of the correct degrees, H=ab satisfies

    d(H(P))>d(P)  for each nonzero perfect P.

In particular H is conservative and has no nonzero shifted periodic
perfect object. The result allows zero arrows and every scalar choice,
over every field. It is an exact finite family proof, not a census.

Different projective-image coefficients for a, a changed left action
defining b, arbitrary perfect endomorphism kernels on L, and changed
formal coefficient relations are outside this theorem. No minimality
claim for Perf(L) is made.

## Provenance and campaign implication

The actual L4 action, its boundary homotopy, and the factorization a,b
come from that linked constructing-agent record. Root proposed the
standalone periodicity test. The finite decomposition (2.3)--(3.5)
and strict-growth argument, including the distinct cancellations of
sections 6--7, are new constructing work here. The result
closes this common-regular-image periodic repair ingredient; it is not a claim
of minimality for Perf(L), a universal periodicity theorem for L, or
an intrinsic GSC counterexample on the mixed two-object base.
