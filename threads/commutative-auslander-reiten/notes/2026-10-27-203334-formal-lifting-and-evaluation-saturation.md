# Formal ARC lifting and the generic-projectivity gap

Date: 2026-10-27T20:33:34+09:00
Agent: /root/canonical_engineering; /root also proposed the dual-length constraint.
Status: new deductions are `proved/agent`, not independently audited or
owner-checked. The lifting theorem is the previously source-checked
Auslander–Ding–Solberg input cited below. The generic-projectivity
specialization implication remains unresolved.

## 1. Setting and exact formal transport

Let `D=k[[t]]`, let `K=k((t))`, and let R be a commutative finite flat
D-algebra with local special fiber `A=R/tR`. Thus R is complete and
local, and is finite free over D. Let M₀ be a finite A-module with

    Ext_A^i(M₀,M₀⊕A)=0       for every i>0.              (1)

The module M₀ has a finite D-free R-lift M, unique up to isomorphism.
Existence uses vanishing of its second self-Ext and uniqueness uses
vanishing of its first self-Ext. These are the classical
Auslander–Ding–Solberg lifting criteria. A complete source-matched
record and the same formal-order Ext comparisons already occur in

[the formal central-thickening source record](../../finite-stage-auslander-gorenstein-proof/notes/2026-09-26-063922-self-orthogonality-and-arc-under-formal-central-thickenings.md).

That record checks the original *Liftings and weak liftings of modules*,
J. Algebra 156 (1993), 273–317, Proposition 1.6 on page 282 and its
regular-sequence extension, Proposition 1.7 on pages 282–283. It includes
the original-file and rendered-page locators. The introductory theorem
in Nasseh–Sather-Wagstaff, *Liftings and Quasi-Liftings of DG modules*,
arXiv:1202.0071v3, source lines 560–572, is the previously used secondary
statement of the existence and uniqueness criteria. No new audit of
these source inputs is asserted here.

For completeness, the Ext transport needed for the present task is
short. Choose a resolution P of M by finite free R-modules. Its
syzygies are D-free: each successive short exact sequence splits over
D because its target is D-free. Hence P/tP resolves M₀. For Y=M or
R, put `H_i=Ext_R^i(M,Y)`. These are finite D-modules. Reduction of
`Hom_R(P,Y)` gives exact sequences

    0 → H_i/tH_i → Ext_A^i(M₀,Y/tY)
      → H_(i+1)[t] → 0,          i≥0.                  (2)

Equation (1) and Nakayama imply

    Ext_R^{>0}(M,M⊕R)=0.                               (3)

In degree zero, (2) gives the base-change isomorphisms

    End_R(M)/t End_R(M) ≅ End_A(M₀),
    Hom_R(M,R)/t Hom_R(M,R) ≅ Hom_A(M₀,A).              (4)

Both modules on the left before reduction are D-free: they are finite
D-submodules of Hom_D(M,M) and Hom_D(M,R), respectively. Flat base
change to K gives the analogous generic-fiber vanishings and Hom
comparisons. In particular, if `R_K` satisfies ARC, then `M_K` is
projective.

This part of the proposed transport works without a smoothability
assumption. The formal lifting step also works over a complete regular
base `k[[t₁,...,t_d]]` using the regular-sequence lifting theorem.
The present evaluation analysis is stated over a DVR; no unstated
multidimensional saturation claim is needed.

## 2. A fully self-orthogonal lift can become generically free

There is a small counterexample to any persistence assertion based
only on self-orthogonality, uniqueness, and End base change. Take

    R=D[x,y]/(x²−tx,y²−ty,xy),
    omega=Hom_D(R,D).                                  (5)

The ring is D-free on 1,x,y. This follows either by the multiplication
table or by evaluating on the three sections `(0,0),(t,0),(0,t)`:
the resulting injection into D³ makes the three displayed basis
elements independent. Its special fiber is

    A=k[x,y]/(x,y)²,

while its generic fiber is `R_K≅K³`, with orthogonal idempotents
`1−x/t−y/t`, `x/t`, and `y/t`. Thus (5) is a smoothing of A.

Coinduction and finite-free D-duality give

    End_R(omega)=R,
    Ext_R^{>0}(omega,omega)=Ext_D^{>0}(omega,D)=0.

Also omega is D-free, and

    omega/t omega=DA,       omega_K≅R_K.

The special module DA has top dimension two and total dimension
three, so it is not A-free. It nevertheless has all positive self-Ext
zero and End_A(DA)=A. The generic module is free of rank one.
Consequently even semidualizing lifts, exact End base change, and
constant End rank do not preserve nonfreeness under passage to the
generic fiber.

The missing ARC condition is explicit. Write DA with top generators
u,v and socle generator w, with

    xu=w,  yv=w,  xv=yu=xw=yw=0.

Any homomorphism DA→A sends u and v into soc A and w to zero:
the equations `x f(u)=y f(v)` force both constant coefficients to
vanish. Thus `dim_k Hom_A(DA,A)=4`. A minimal free cover `A²→DA`
has a three-dimensional semisimple kernel k³. Applying Hom(-,A)
therefore gives

    dim_k Ext_A¹(DA,A)
      =dim Hom_A(k³,A)−dim Hom_A(A²,A)+dim Hom_A(DA,A)
      =6−6+4=4.                                      (6)

Thus this example does not satisfy the full ARC hypothesis, and it
is not a counterexample to full ARC specialization. It shows precisely
why a self-Ext-only persistence argument cannot work. In particular
the regular-dual comparison in (4) fails for this example: its special
dual has dimension four, whereas its generic dual has dimension three.

## 3. Numerical conditions supplied by the full hypothesis

Suppose (1) holds and that the generic module is free of a uniform
rank r over R_K. Let `d=dim_k A`. The D-freeness and base-change
identities above imply

    dim_k M₀ = rd,
    dim_k Hom_A(M₀,A) = rd,
    dim_k End_A(M₀) = r²d.                              (7)

The equality for the dual is an additional constraint absent from
the canonical smoothing example. It was also proposed by /root.
No proof that (7) forces freeness is supplied or used.

More generally, if `R_K=prod_j A_j` and the projective generic module
has rank r_j on the local factor A_j, put `d_j=dim_K A_j`. Then

    dim_k M₀ = dim_k Hom_A(M₀,A) = sum_j r_j d_j,
    dim_k End_A(M₀) = sum_j r_j² d_j.                    (8)

This keeps track of unequal ranks on components; generic projectivity
must not silently be replaced by constant-rank freeness in a smoothing.

## 4. The exact evaluation obstruction

Define the finite R-module

    Q(M)=coker[ M⊗_R Hom_R(M,R) → End_R(M) ],             (9)

where `m⊗f` acts by `x↦f(x)m`. Its image consists exactly of the
endomorphisms factoring through finite free R-modules. Thus Q(M) is
the stable endomorphism module modulo those factorizations. The
identity class vanishes in Q(M) if and only if M is projective:
this is the dual-basis criterion. If it vanishes, all classes vanish.

Generic projectivity gives `Q(M)⊗_D K=0`. Consequently Q(M) is
a finite D-torsion module. Equivalently, for some N≥1,

    t^N id_M factors through a finite free R-module.     (10)

One may obtain the factorization directly by taking a generic dual
basis and clearing denominators. This implication uses only generic
projectivity, not any Ext vanishing.

Under the full hypothesis (1), the two base-change statements (4)
and right exactness of tensor products yield

    Q(M)/tQ(M) ≅ Q(M₀).                                (11)

Thus the missing specialization step is exactly the elimination of
the t-torsion in (9). If the evaluation image is t-saturated in
End_R(M), then Q(M) is D-torsion-free. Generic projectivity then
forces Q(M)=0, M is projective, and M₀ is free. Conversely any
nonfree special ARC witness that becomes generically projective gives
a nonzero finite t-torsion Q(M) with nonzero identity class modulo t.

Although End_R(M) and Hom_R(M,R) are D-free, this does not establish
saturation of the evaluation image. Even between free D-modules an
image can have torsion quotient. Moreover the tensor product on the
left of (9) has not been shown D-flat. The positive Ext vanishings
(3) cannot be replaced by an unproved assertion that they remove this
degree-zero quotient.

## 5. Why this is an equivalent-strength specialization problem

Fix R as above and suppose R_K satisfies ARC. Consider the assertion:

> Every D-free R-lift of a special module satisfying (1), whose
> generic fiber is projective, is itself projective.

This assertion is equivalent to ARC for A. One implication follows
by lifting any special ARC witness, using Section 1 and ARC for
R_K, and then applying the assertion. Conversely, if A satisfies
ARC, the special module is free; lifting a minimal basis gives an
isomorphism from a free R-module to its D-free lift by Nakayama and
equality of D-ranks. This also agrees with the recorded complete
regular-element equivalence between ARC for R and for R/tR.

In a smoothing the generic ring is semisimple after the appropriate
field extension, so generic projectivity is automatic. The evaluation
saturation assertion would therefore prove ARC for that smoothable
special fiber, but it is the substantive missing theorem. The present
argument does not prove ARC for every smoothable Artinian ring, nor
does it construct a counterexample to full-ARC specialization.

## 6. A finite-length reformulation of the remaining obstruction

The stable torsion in (10) by itself gives no contradiction with
positive self-Ext vanishing. One elementary consequence helps locate
the gap. Let `L=M/t^N M` for any N≥1 and assume (3). Applying Hom to
`0→M --t^N→ M→L→0`, with M or R as target, gives

    Ext_R¹(L,M)=End_R(M)/t^N End_R(M),
    Ext_R¹(L,R)=Hom_R(M,R)/t^N Hom_R(M,R),
    Ext_R^i(L,M)=Ext_R^i(L,R)=0        for i≥2.           (12)

There are no maps from the D-torsion module L to M. Applying
Hom_R(L,-) to the same sequence, and observing that t^N kills the
first group in (12), further gives

    End_R(L) ≅ End_R(M)/t^N End_R(M),
    Ext_R¹(L,L) ≅ End_R(M)/t^N End_R(M),
    Ext_R^i(L,L)=0                   for i≥2.           (13)

Thus a hypothetical nonfree lattice of the required kind would
produce a finite-length module L with all regular and self-Ext
above degree one zero. Showing that every such L has projective
dimension at most one would settle this instance of the missing
step. No such general implication is assumed here. In particular
passing to a cone or a finite parameter quotient has only reformulated
the higher-Ext gap; the nonzero first group in (13) remains.

## Scope and provenance

The existing [canonical deformation result](2026-10-27-111719-canonical-deformations-and-thickenings.md),
[flat Artinian Ext comparison](2026-10-27-192642-flat-artinian-thickenings-and-ext-gaps.md),
and source-checked formal-order theorem are used with their recorded scope. Finite special quotients preserve projectivity;
generic projectivity is a different question, illustrated by (5).
The new output is a precise route boundary, not a positive result
for smoothable rings. No native computation or data output was used.


## Canonical implications

Lifting the full ARC hypotheses to a formal deformation is available,
but passing to a generically projective module does not settle the special
fiber. The unresolved evaluation-saturation assertion is equivalent-strength
for a fixed deformation with an ARC generic fiber. The explicit canonical
smoothing prevents substituting self-orthogonality for this missing step.
There is no claim here that all smoothable Artinian rings satisfy ARC.
