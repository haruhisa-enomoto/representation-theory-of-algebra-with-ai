# Boundary multiplicity one from submodules of a Schur injective

Date: 2026-09-10T11:35:11+09:00
Agent: Codex (GPT-6)

## Result

Status: `proved/agent`; the new proof has not been independently reviewed or
formalized.

For a representation-finite representation-directed algebra over an
algebraically closed field, the unit tau-boundary and zero-end multiplicity
estimates follow from Iyama's abstract realization and an elementary
submodule argument. The new proof avoids the support reduction to a sincere
directing module, projective-dimension and Coxeter calculations, weak
positivity, and the separate Jans/Martinez-Villa--de la Pena input used in
the [earlier zero-end proof](2026-08-23-135659-hammock-free-zero-end-boundary.md).
Those remain valid alternative arguments.

The dependency order matters. First apply Iyama's existence theorem using
the additive composition function, without any unit-boundary estimate.
Next use only Sections 1--2 of the
[faithful reconstruction](2026-09-10-095630-faithful-quotient-and-concrete-realization.md).
The elementary lemma below then proves the unit boundary. Only afterwards
identify the boundary as an incidence category and invoke its subspace
realization. This avoids using the incidence model to justify its own input.

Throughout, modules are finite-dimensional right modules. Algebra
endomorphisms multiply by composition, so restricted Yoneda takes values in
right modules over the endomorphism algebra.

## 1. Images distinguish maps between Schur projectives and injectives

**Lemma.** Let Lambda be a finite-dimensional algebra over an infinite
field k. Let Q be projective and J injective, with
End_Lambda(Q)=End_Lambda(J)=k and soc J simple. If only finitely many
isomorphism classes occur among submodules of J, then

```text
dim_k Hom_Lambda(Q,J)<=1.                               (1)
```

In fact the assignment [f] |-> Im f injects the projective space of
Hom_Lambda(Q,J) into the isomorphism classes of indecomposable submodules
of J. Here [f] means a nonzero map up to multiplication by a scalar.

Every nonzero image has the same simple socle as J, since that socle is
essential, and is therefore indecomposable. Suppose Im f and Im g are
isomorphic. Extend an isomorphism between them to an endomorphism of J by
injectivity. The extension is a nonzero scalar, so Im f=Im g as submodules.
Now projectivity of Q lifts the corestriction of f through the surjection
g:Q -> Im g. Thus f=g h for some h in End_Lambda(Q)=k, and [f]=[g].
This proves injectivity. If the Hom space had dimension at least two, its
projective space would be infinite, proving (1) by contradiction.

Both scalar endomorphism assumptions are used. No claim based just on the
absence of loops in an ordinary quiver is being made. Infinitude of k is
also used explicitly; no assertion over a finite field is made here.

## 2. The primitive factor before the boundary estimate

Let A be basic, representation-finite, and representation-directed over an
algebraically closed field k. Fix a simple E with primitive idempotent e.
Put

```text
B=A/AeA,             D=(mod A)/[mod B],
P=P_A(E),            I=I_A(E),
d_X=[X:E],           F=D(P,-).
```

Every indecomposable A-module has endomorphism ring k: a nonzero
noninvertible endomorphism would be a cycle of nonisomorphisms, and a
finite-dimensional division algebra over k is k. The same holds for each
surviving indecomposable of D. Its endomorphism ring is a quotient of k and
its identity survives. The category D is finite and directed.

Maps from P through a B-module are zero, so

```text
D(P,X)=Hom_A(P,X) ~= X e.
```

If a map f:X -> Y induces zero on X e, it kills the trace X(AeA) of P and
factors through the B-module X/X(AeA). Thus F is faithful on D. Similarly,
maps through B vanish into I, and D(X,I)=Hom_A(X,I) has dimension d_X.
Every surviving indecomposable therefore receives a nonzero map from P and
has a nonzero map to I. Directedness makes P the unique source and I the
unique sink. Equivalently, a nonisomorphism into P or out of I would close
a nonempty cycle with one of those maps.

Iyama's factor theorem makes D a tau-category by deleting the B-vertices
from the ambient AR species. In particular, the middle term of a right or
left tau-sequence is the surviving part of its ambient middle term. An
ambient translate survives as translate if both it and the endpoint
survive and the middle term has a surviving summand.

We now check additivity directly, without assuming any bound on d_X. In an
ambient almost-split sequence ending at X, exactness gives

```text
d_X - d_(theta_A^+ X) + d_(tau_A X) = 0.                (2)
```

Discarded summands have d-value zero. If X and tau_A X both survive, (2)
forces a surviving middle summand, so the factor retains the translate.
If tau_A X is discarded, its d-value is zero. In either case (2) remains
the right additivity equation in D. For an ambient indecomposable
projective X, use its radical inclusion instead:

```text
d_X - d_(rad_A X) = [top X:E] = 1 if X=P, else 0.       (3)
```

The dual calculation uses the almost-split sequences starting at X and
the quotients of injectives by their socles. Thus, writing
phi^+=1-theta^++tau^+ and phi^-=1-theta^-+tau^- in D,

```text
d(phi^+ X)=1 if X=P, else 0,
d(phi^- X)=1 if X=I, else 0.                            (4)
```

The function d is positive on the surviving indecomposables, is additive
on both sides, and satisfies d^-={I}=ind_0^- D. These are precisely the
hypotheses of Iyama IV, Theorem 3.4(5). Conditions (3) and (4) of that
theorem give an abstract equivalence D ~= mod_sp R and strictness of D.
No unit-boundary, standardness, quadratic-form, or Schurian-algebra theorem
has entered the argument.

The exact Iyama sources checked for this dependency order are:

- Osamu Iyama, *tau-Categories II: Nakayama Pairs and Rejective
  Subcategories*, Algebras and Representation Theory 8 (2005), 449--477,
  Section 1.4(2)--(3), printed p. 454; the
  local text,
  lines 426--436, describes both the factor and the possible disappearance
  of the translate when the entire middle term is deleted.
- Osamu Iyama, *The relationship between homological properties and
  representation theoretic realization of artin algebras*, arXiv
  math/0307392v1, local TeX,
  lines 403--405 for the additive-function definition, 707--736 for
  Theorem 3.4, and 1296--1300 for the factor-species statement. The source
  uses left modules; we use its opposite-side version where necessary.

## 3. Thinness of the tau-projective boundary

Apply Sections 1--2 of the faithful-reconstruction note to D ~= mod_sp R.
They replace R by a faithful quotient with the same category and identify
the tau-projectives of D with all projectives of the new algebra. Morita
theory gives the concrete functor

```text
H=D(U,-):D -> mod_sp Lambda,
U=direct_sum_(Q indecomposable tau-projective) Q,
Lambda=End_D(U).                                        (5)
```

This is an equivalence onto the displayed category. Every projective
Lambda-module belongs to it, and Lambda is a basic finite-dimensional
k-algebra. For its vertex corresponding to Q,

```text
e_Q Lambda e_Q = End_D(Q) = k.                          (6)
```

Here and below, dimensions and the k-action agree with those of D, by the
scalar-transport argument in the reconstruction note.

The source P corresponds to a simple projective Lambda-module S=e_s Lambda.
Indeed, a projective which is not simple receives the nonzero radical
inclusion, while every simple projective is a source in mod_sp Lambda.
Conversely a source has zero right tau term and hence corresponds to a
projective by the reconstruction. Thus S is the unique simple projective.

Let J=I_Lambda(S). Its socle is S, so J and all its submodules belong to
mod_sp Lambda. Every nonzero submodule is indecomposable, since its socle
is simple. This category has finitely many indecomposables by (5).
Moreover End_Lambda(J)=k, either by its corresponding indecomposable in D
or by (6) at s. Each e_Q Lambda is projective and has scalar endomorphisms
by (6). Section 1 therefore gives

```text
dim_k Hom_Lambda(e_Q Lambda,J) = dim_k J e_Q <= 1.       (7)
```

Since J is the k-dual of Lambda e_s,

```text
dim J e_Q = dim e_Q Lambda e_s
          = dim Hom_Lambda(S,e_Q Lambda)
          = dim D(P,Q) = d_Q.                           (8)
```

The middle equality uses S=e_s Lambda, a projective simple. The last is
the equivalence (5), not a pre-existing incidence identification. Since
Q survives, d_Q>0, and (7)--(8) prove d_Q=1 on every tau-projective.
Apply the same argument to A^op, with the k-dual of E, to get d_Q=1 on
every tau-injective of D.

Only at this point do we use the unit values to make the projective
boundary an incidence category. Sections 3--4 of the faithful-reconstruction
note now apply unchanged: they identify the concrete subspace functor and
derive grading purity from degree projections. Their former zero-end input
has been supplied by the preceding argument in the opposite order.

## 4. The zero-end estimate and its uses

Consider an ambient almost-split sequence

```text
0 -> X -> Y -> Z -> 0.
```

If [X:E]=0 and [Z:E]>0, then X is deleted in D and Z survives. Iyama's
factor description makes Z tau-projective, so Section 3 gives [Z:E]=1.
If Z is also deleted the assertion is immediate. The dual reasoning gives

```text
[X:E]=0  implies  [Z:E]<=1,
[Z:E]=0  implies  [X:E]<=1.                             (9)
```

An ambient indecomposable projective which survives is also tau-projective
in D, so it too has E-multiplicity one. The dual assertion holds for
ambient injectives. Thus this same proof supplies all the multiplicity
inputs in the earlier zero-end note; the separate Schurian-algebra citation
is unnecessary for this route.

The crossing-arrow count and the
[ordinary Ext boundary proof](2026-09-10-091708-boundary-compensation-by-ext-exact-sequences.md)
use only these precise zero-end and projective/injective bounds. They
therefore apply with (9) as their replacement input. For locally bounded
locally representation-finite directed categories, retain the established
finite convex localization from the
[local-curvature package](2026-08-26-111029-minimal-local-curvature-package.md).
No new claim about infinite-support modules is required.

The new dependency order for the local theorem is

```text
primitive factor + elementary composition additivity
  -> Iyama abstract existence
  -> faithful quotient and projective reconstruction
  -> submodules of a Schur injective
  -> unit boundary and zero-end estimate
  -> incidence realization and intrinsic positivity;
     ordinary Ext boundary compensation.
```

Standardness remains the source of the homogeneous mesh grading for
intrinsic positivity. The universal-cover argument and the equality
descent to special biseriality remain as previously established. In
particular this note replaces the quadratic proof of (9), not the theorem
providing the mesh model.

## Canonical implications

Claims 3 and 9 now admit the unit-boundary and zero-end argument above.
Consequently Claim 21's simplified proof can use one Iyama realization
both to obtain the boundary estimate and to realize the intrinsic term.
The older support-restricted Euler-form proof and its independent audit
are alternative evidence, not prerequisites of this route. Evidence status
remains `proved/agent`; no owner check or independent review is inferred
from approval to continue the investigation. Paper and Lean integration
are outside this checkpoint.
