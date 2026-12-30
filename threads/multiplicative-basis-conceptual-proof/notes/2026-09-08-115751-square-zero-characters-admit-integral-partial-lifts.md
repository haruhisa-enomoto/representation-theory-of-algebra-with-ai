Date: 2026-09-08T11:57:51+09:00
Agent: Codex; bounded independent audit by /root/audit_two_object_return
Status: proved/agent; the general higher-power basis problem remains open

# Square-zero characters admit integral partial lifts

## 1. The theorem

Let A0=kP be the actual categorical companion of a representation-finite
basic algebra over an algebraically closed field. Fix a positive primitive
ray-weight character chi. Write q_x for the first local radical generator
when c_x=chi, and q_x=0 otherwise. A chi-shiftable ray is L, R, or B
according as only its left action, only its right action, or both actions
survive. In the B case these actions agree. Composition is left to right.

We first complete the path alternatives for essential whole chi-shiftable
contours, in every characteristic and without a square-zero hypothesis.
Each such common ray has exactly two ordinary paths, and either:

1. both paths consist entirely of B arrows; or
2. one path consists entirely of B arrows, while the other starts with
   an L arrow and ends with an R arrow.

The second alternative has the primitive returns and three square-zero
generators established in the
[terminal-type theorem](2026-09-08-114006-terminal-types-and-returns-in-essential-two-sided-contours.md).
Its only effective one-sided substitution coefficients are those of its
first and last arrows. This is an assertion about essential contours,
not all whole B rays with unique ordinary paths.

Assume now

```text
q_x²=0 for every x with c_x=chi.                       (1)
```

Then the nonzero-product Leibniz equation group G_chi of the
[coverage criterion](2026-09-08-052404-the-exact-obstruction-to-zero-product-coverage.md)
is free abelian. In particular, every solution modulo two of its surviving-
product equations lifts integrally. In characteristic two this proves
zero-pair indicator coverage at chi. If (1) holds at every residual
character of a given companion, the earlier integrated indicator family
therefore supplies the full normed multiplicative basis for every
representation-finite algebra with that categorical companion, including
the original algebra and its original split nonbasic matrix sizes.

The theorem does not assert vanishing of actual HH² at chi. Actual
derivations also satisfy zero-product equations, which can impose further
relations on the free group G_chi. Nor does it settle general characters
with a supporting generator whose square is nonzero.

## 2. A contour with two B terminals has a terminal return

Use the endpoint alternative left open by the terminal-type theorem. Write

```text
f=gamma alpha=delta beta,
alpha:y→z,     beta:t→z,                              (2)
```

where alpha,beta are distinct ordinary B terminal arrows. Then gamma,delta
are B whole proper prefixes. All four objects x,y,t,z are distinct, and
the prefixes are incomparable. Put xi=q_x, tau=q_y, sigma=q_t, rho=q_z.
Thus xi gamma=gamma tau, xi delta=delta sigma, and xi f=f rho≠0.
Both first arrows are B by Section 9 of the terminal-type theorem.

At least one of gamma,delta,alpha,beta has a primitive reverse. Otherwise,
in injective support at z the following six points form a full six-crown:

```text
lower: rho,alpha,beta;      upper: alpha rho,beta rho,f;
rho→alpha rho,beta rho; alpha→alpha rho,f; beta→beta rho,f.
```

Here rho→f would put the whole f in a proper layer. Comparisons between
rho and alpha or beta either supply the excluded terminal return or
make an ordinary arrow proper. Alpha and beta are incomparable. Their
successors are incomparable by cancellation against rho, and cannot lie
below f. An equality alpha rho=h f=h gamma alpha gives tau=h gamma,
a reverse for gamma; the analogous comparison gives a reverse for delta.
Finally beta rho=psi alpha is excluded by the four-crown with lower
points rho,alpha and upper points alpha rho,beta rho, since alpha has
no return. The opposite cross uses beta in the same way. These exclusions
and the displayed edges also exclude reverse upper-to-lower comparisons.
This proves fullness. The explicit six-crown family from Section 2 of
the terminal-type theorem contradicts finite type.

In fact a terminal has a return. Suppose neither alpha nor beta does.
By the preceding paragraph one prefix has a return, say gamma k=xi,
k gamma=tau. Then xi delta=gamma(k delta)≠0. Projective support at x
contains the full star

```text
1_x→gamma→xi gamma,f,xi delta.
```

The shifted prefixes are incomparable by cancellation against xi, and
cannot lie below the whole f. A comparison f→xi gamma would give an
alpha return. A comparison f h=xi delta=delta sigma would cancel against
delta to give beta h=sigma, a beta return. Reverse comparisons toward
gamma are excluded by proper layers or negative degree. The same
four-leaf star family gives a contradiction. Thus alpha or beta returns.

## 3. A terminal return forces the opposite branch to be all B

Relabel so alpha has a primitive reverse lambda, with alpha lambda=tau
and lambda alpha=rho. Reuse the full six-lift factorization check from
Section 4 of the
[two-sided contour theorem](2026-09-08-111005-essential-whole-contours-have-two-sided-primitive-action.md)
and its adaptation in Section 3 of the terminal-type theorem. The same
lifts and tree apply with beta B. Its only possible failures, after all
weight and ordinary-arrow exclusions, are

```text
tau=k gamma,       beta lambda=n gamma,
alpha rho=k f,     beta rho=n f,
```

and rho=h f. The last is still excluded by the essential B no-return
theorem: f rho=(f h)f≠0 would contradict f A0(z,x)=0. The first and
third equalities give a primitive return for gamma by cancellation and
primitivity. The second and fourth give delta n=xi, and hence
n delta=sigma, a primitive return for delta. All remaining factorization
exclusions in the cited table are unchanged. If neither prefix returned,
the same tree quotient and explicit infinite family would contradict
finite type. At least one prefix therefore returns.

They cannot both return: the primitive-return chain theorem would compare
gamma and delta. If gamma returned, delta would not. But alpha's return
gives f lambda=xi gamma, so delta lies below xi gamma in projective
support at x. Since delta is B, the four points

```text
lower: xi,delta;       upper: xi gamma,xi delta
```

would form a full crown. A comparison delta→xi is precisely its absent
primitive return; the reverse makes delta proper. Upper comparisons cancel
xi and compare the two prefixes. Thus gamma cannot return. Delta must
have a primitive reverse n, and gamma has none.

Every ordinary arrow of delta is B by the prefix-return argument in
Section 3 of the terminal-type theorem. Since beta is B, the entire
delta-beta branch is B. We have proved the following conditional statement
without assuming that the other branch is all B:

```text
With two B terminals, a return at one terminal forces the
opposite prefix to return and the opposite entire branch to be all B. (3)
```

Let b be the first arrow of delta, writing delta=b v. Its reverse is
v n: indeed b(v n)=xi and b((v n)b)=xi b≠0. Primitivity identifies
(v n)b with the first target generator, and the primitive-return argument
makes the reverse whole.

Apply (3) to the opposite category. Both original first arrows are B,
and b is its returning terminal. The opposite branch is the original
gamma-alpha path; (3) makes that entire path B as well. This use is
noncircular: the conditional statement was proved before asserting anything
about its other branch. Both paths in (2) are all B, completing the
two alternatives in Section 1.

## 4. Every effective one-sided variable belongs to just one row

Assume (1). The
[simple-path presentation](2026-09-08-062049-square-zero-loop-ideals-and-simple-path-equations.md),
Section 5, and
[essential-row reduction](2026-09-08-063855-two-branches-and-uniqueness-of-controlled-contours.md),
Section 6, present G_chi on chi-shiftable ordinary arrows, with one row
for each essential whole common ray. All such rays are B by the
two-sided contour theorem. By Sections 2–3 and the terminal-type theorem,
these rows are either ordinary all-B path comparisons or

```text
sum_(all-B branch)[b] - [a_L] - [a_R]=0,             (4)
```

where a_L and a_R are the first and last arrows of the other branch.

If an L variable occurs effectively in any row, it must be that row's
first arrow in (4). A second effective occurrence would therefore be
another essential common ray with the same controlling source, contrary
to controlling-source uniqueness. Every effective R variable likewise occurs
in only one row, by controlling-target uniqueness. Ineffective occurrences
inside longer paths contribute no coefficient and do not affect this argument.

Eliminate each row (4) using its private L variable, whose coefficient
is -1. No such elimination changes another row. Let E_B be free abelian
on the B ordinary arrows and let R_B be the subgroup generated by the
all-B essential path-comparison rows. We obtain an integral direct-sum
decomposition

```text
G_chi ≅ (E_B/R_B) ⊕ Z^s.                            (5)
```

The free summand contains all one-sided variables not eliminated. Distinct
contours may still share B arrows. Freeness of the first summand requires
the separate quotient construction below.

## 5. A quotient whose ray-weight group is exactly E_B/R_B

Let J be the ideal of A0 generated by every nonidentity ray that is
not B, including unshiftable rays. The normed ray table makes J ray-spanned.
Put

```text
C=A0/J.                                             (6)
```

Its basis consists of the surviving rays, and it is representation-finite
as a quotient of A0. Its scalar ray-weight group is an integral group
determined by this ray table. When the original characteristic is two,
also use the same ray ideal in the fixed integral lift A_R=Z_2 P,
giving C_R=A_R/J_R. This lift is free on the surviving rays. Its
geometric special and characteristic-zero generic fibres are representation-
finite, by the fixed-lift theorem and passage to quotients. These are the
precise fibres used in Section 2 of
[the unequal-action theorem](2026-09-08-033956-unequal-endpoint-actions-contain-positive-obstructions.md).
No change-of-characteristic finite-type assertion is needed when the starting
field has characteristic different from two.

A nonidentity ray r survives if and only if it is B and every ordinary
A0-path representing it consists of B arrows. Necessity is immediate:
otherwise r itself, or an ordinary arrow on a representing path, is a
generator of J. For sufficiency, suppose r lies in J. Since the ideal
is ray-spanned, there is a nonzero factorization r=u v w with v not B;
the outside factors may be identities. Expand the factors into ordinary
paths. By hypothesis the resulting path for r is all B. The nonzero
action q_x r transfers along all its B arrows, so every nonempty segment
has nonzero left and right chi actions. In particular v is B, a
contradiction. This argument uses the surviving action on the complete
product r; an arbitrary product of B arrows need not remain shiftable.

Consequently the ordinary arrows of C are precisely the original B
ordinary arrows. Each survives and remains ordinary, and every surviving
ray has a decomposition using those arrows. Every essential all-B common
ray f survives as well: it is B and its exactly two ordinary paths
are all B.

Let W(C) denote the scalar ray-weight group, free on the nonidentity
surviving rays modulo

```text
[r]+[s]-[rs]=0 whenever rs≠0 in C.                   (7)
```

Eliminating ray generators by ordinary path decompositions presents W(C)
on the B ordinary arrows, with the unmasked path-sum differences of all
parallel nonzero paths in C. Every row in R_B is among these relations,
since its common ray survives.

Conversely take any two such paths for a surviving ray r. Both are
ordinary paths of A0. Apply the interlacing induction on categorical degree
from the essential-row reduction. Every intermediate path still represents
r and is all B, by the survival criterion. Every nonempty segment is
B by the same transfer of the surviving action. Thus each substitution
of a proper parallel subpath reduces to essential B subcontours with
both ordinary paths all B. Their unmasked sums are precisely the rows
in R_B. Induction terminates because a nonidentity outside context strictly
lowers the degree of the replaced common ray. If the original pair is
noninterlaced it is already one of these essential contours.

This proves that there are no additional relations:

```text
W(C)=E_B/R_B.                                        (8)
```

The interlacing argument is applied in A0, where all rays and segments
in question are chi-shiftable. It does not assert that their successors
survive in C; in fact the supporting generators themselves are killed
under (1). Only C's scalar ray-weight group is used.

## 6. Freeness and the basis consequence

If the starting field has characteristic different from two, apply the
already reconstructed away-from-two normalization and
[projective walk cover](2026-09-07-120830-scalar-removal-from-normalized-modules.md),
Sections 2–6, directly to the actual quotient C. In characteristic two,
use C_R from Section 5 and its characteristic-zero geometric fibre;
Section 2 of the unequal-action theorem spells out this exact argument.
Finite type of that fibre follows from Sections 4–5 of the
[fixed integral-lift theorem](2026-09-08-021617-integral-lifts-over-the-fixed-ray-algebra.md)
and passage to the quotient. Both routes use the same ray table as C.

The resulting walk cover has free deck group. Its augmented nonzero-
composition complex gives free integral H_1 of C's ray nerve. If C_i
denotes that chain complex, the exact sequence

```text
0→H_1→C_1/im(partial_2)→im(partial_1)→0
```

then makes W(C)=C_1/im(partial_2) free: the last group is a subgroup
of the free vertex group. This concerns the universal presented group,
not merely its torsion-blind weight dual. No cohomology base-change
assertion or external contour-exactness or standardness theorem is imported.

Equations (5) and (8) prove that G_chi is free. Thus its full
2-primary torsion subgroup has zero image T in G_chi/2G_chi. The exact
coverage criterion T⊂K holds, where K is the span of active zero-pair
equations. The already proved affine zero-product integration and binary-form
classification give the basis consequence stated in Section 1 whenever
this condition holds for every residual character.

No actual derivation-lifting assertion follows merely from (5): adding the
zero-product equations may impose new torsion. The conclusion is integral
partial lifting and indicator coverage, which is the sufficient target
for multiplicative-basis existence.

## 7. Dependency cost and audit

The new path argument uses only the explicit six-crown, four-leaf star,
and six-lift tree already constructed in the terminal-type theorem and
its predecessor. All changed factorization cases are identified in Section
3. No further diagram shape, generated list, algebra catalogue, or
computation enters. The quotient step uses the already reconstructed
free-H1 theorem for actual ray-ideal quotients. Its basis input is the
graded companion's independently constructed basis, not the original
characteristic-two algebra's desired basis.

The independent auditor passed the path alternatives, the noncircular dual
application, and the private-variable elimination. Its requested explicit
exclusion rho→f is included in Section 2. It separately checked both
directions of the quotient identification, the universal presented group
in the free-H1 input, and the assembled Sections 5–6. Its scope repairs
are incorporated: modulo-two lifting is a consequence of freeness, the
basis conclusion concerns representation-finite algebras with the prescribed
companion, and the fixed Z_2 lift is used only for a characteristic-two
starting companion. The other characteristics use their own actual quotient
and the away-from-two cover directly. These are bounded audits of this
proof and its cited interfaces, not a fresh audit of the whole program.

## Canonical implications

The all-square-zero character case now has a free nonzero-product equation
group and hence indicator coverage. Essential whole contours have the two
path alternatives of Section 1; their mixed rows have private one-sided
variables. The remaining full basis problem concerns characters with higher
local powers, beyond the previously settled support hypotheses and detecting
return chains. General vanishing of square-zero-character HH² is a stronger
question and is not proved here.
