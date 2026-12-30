Date: 2026-09-08T11:10:05+09:00
Agent: Codex; bounded independent audit by /root/audit_two_object_return

# Essential whole contours have two-sided primitive action

Status: proved/agent; compatibility of two-sided contour equations remains open

## 1. The theorem

Let A0=kP be an actual categorical companion of a basic representation-finite
algebra over an algebraically closed field, in any characteristic. Fix a
positive primitive ray-weight character chi and put q=sum_(c_x=chi) q_x.
A chi-shiftable ray has type L, R, or B according as only qr, only rq,
or both are nonzero. In type B these products are its same successor.
Composition is left to right.

**Theorem.** Every chi-shiftable whole common ray of an essential contour
has type B. Essential whole common rays of type L or R do not occur.

This is a statement about the common ray. The ordinary paths representing
a B common ray may still contain one-sided arrows; their interior positions
are not determined by this theorem.

In the square-zero character setting, the nonzero-product equation group
G_chi consequently has one individually primitive path-comparison row for
each essential whole B common ray, and no L or R essential rows. There
are at most |Y| rows, where Y={x:c_x=chi}; their sources are distinct and
their targets are distinct. One-sided ordinary-arrow variables may still occur
in these B rows. Saturation and indicator coverage are not asserted.

## 2. Finite covers that distinguish the required weights

We first specify how the two finite diagrams below are realized. For a
finite list of proposed lift objects (x_i,w_i), with w_i in the ray-weight
dual lattice, choose an integer ray weight h satisfying:

1. h(r)>0 for every nonidentity ray r;
2. for every pair i,j and every ray r:x_i→x_j with
   weight(r)!=(w_j-w_i), their h-values are different.

Such an h exists. Positivity holds on an open neighborhood of the categorical
degree functional. The second requirement removes finitely many proper rational
hyperplanes from that neighborhood. Choose a rational point in the complement
and clear denominators. This is an existence argument, not an enumeration or
a computation.

Let D_h=max_r h(r), and choose an integer modulus m greater than
D_h+max_(i,j)|h(w_j-w_i)| and greater than 2D_h. Use the finite grading
cover modulo m. Then between the selected lifts its Hom spaces are exactly
the full-weight spaces specified by w_j-w_i, with no wraparound. Each is at
most one-dimensional: the endpoint Hom chain has strictly increasing h-degrees.

The cover is representation-finite. Section 2 of the
[weight-lifting theorem](2026-09-07-183653-canonical-weights-and-marking-polynomials.md)
grades every indecomposable A0-module by h. Here is the resulting density
argument. For a cover module M, pullback of its fibre sum is the direct
sum of its m deck translates and contains M. Decompose the fibre sum into
indecomposable A0-modules and choose their h-gradings. Each one's pullback
splits into the m translates of that chosen lift. Thus every indecomposable
cover module is one of finitely many such translates. This uses literal
direct-sum decompositions and no division by m.

We will realize a finite oriented tree T on selected distinct lifts with
every oriented path having a nonzero image. In the full corner on these
lifts, omit all ray lines that are not images of T-paths. These omitted
lines span a two-sided ideal provided the following condition holds:

```text
If a selected T-path ray factors through a retained intermediate lift,
both factors are themselves selected T-path rays.                  (1)
```

Indeed any product of an omitted ray with another ray is then either zero
or omitted. The resulting quotient is exactly kT: the retained Hom lines
are the unique oriented paths in the tree, and all their products agree.
The selected identities admit no radical factorization, by positive degree.
It therefore suffices to check (1) for each selected nonidentity path.
Since corners and quotients preserve finite representation type, an explicit
infinite family for kT contradicts this construction.

No general coefficient-projection criterion or generated factorization list
is an input to (1). The two checks below are given in full.

## 3. The one-sided contour setup

It suffices to exclude type R and then pass to the opposite category.
Suppose f:x→z is an essential whole R common ray. The
[endpoint-type theorem](2026-09-08-094105-one-sided-contours-and-closed-two-sided-walks.md),
Section 3, gives exactly one B terminal arrow alpha and one R terminal
arrow beta. Write the two paths as

```text
f=gamma alpha=delta beta,
alpha:y→z,     beta:t→z.                                  (2)
```

The objects x,y,t,z are distinct. The proper segments gamma,delta are whole
and have unique ordinary paths; neither factors through the other. These are
the established whole-path and two-branch results. Put

```text
rho=q_z,       tau=q_y,
alpha rho=tau alpha!=0,
gamma tau alpha=f rho!=0.                                 (3)
```

The product masks make gamma type R. Throughout, a nonzero equality
s f=f rho with a local endomorphism ray s at x is impossible. Its full
weight is chi, so primitivity makes it the first source generator, contrary
to f being R. We call this the source-action contradiction.

The following two basic rules simplify the factor checks. A weight below
that of a whole Hom generator by a positive multiple of chi has no ray:
its categorical degree is below the first endpoint layer. A weight above
it by chi, if present, is its successor and is a proper endpoint layer.
Furthermore no such proper ray can occur as a factor of the whole f.
Otherwise a factorization of f would contain a local radical generator,
contrary to Section 4 of the
[whole-path proof](2026-09-08-062049-square-zero-loop-ideals-and-simple-path-equations.md).
These statements use the full weights; equality of categorical degrees alone
is not being substituted for them.

## 4. A terminal reverse is impossible

First suppose there is a primitive reverse lambda:z→y with

```text
alpha lambda=tau,       lambda alpha=rho.                 (4)
```

No square-zero hypothesis is needed in this section. The reverse need not
be a B ray itself. Put epsilon=beta lambda; it is nonzero because
epsilon alpha=beta rho!=0.

In weight arithmetic below, a ray symbol means its full weight. Choose
these six lifts using Section 2:

| Lift | Object and weight |
|---|---|
| U | (x,-gamma) |
| C | (y,0) |
| O | (z,alpha) |
| B | (y,-chi) |
| Z | (z,alpha-chi) |
| T | (t,alpha-chi-beta) |

The selected tree is

```text
U --gamma--> C --alpha--> O,
B --alpha--> Z --lambda--> C,
T --beta---> Z.                                          (5)
```

Its selected paths of length at least two are B→C with image tau,
T→C with image epsilon, Z→O with image rho, B→O with image alpha rho,
T→O with image beta rho, and U→O with image f. They are all nonzero.
The following list checks every extra intermediate in (1).

- Each occurrence of alpha or beta is an ordinary arrow of A0. It
  cannot factor through a distinct retained lift by two nonidentity rays.
- For gamma:U→C, the intermediates B,Z,T require first factors of weights
  gamma-chi, f-chi, delta-chi. These lie below whole rays. The intermediate
  O requires a second factor of weight -alpha, which has negative degree.
- For lambda:Z→C, the intermediate U gives lambda=h gamma and hence
  rho=h f. Then f rho=(f h)f gives the source-action contradiction.
  The other intermediates O,B,T require a factor of weight -alpha or -beta.
- For tau:B→C, U gives tau=k gamma, so
  f rho=gamma tau alpha=(gamma k)f, a source-action contradiction.
  At O the second weight is -alpha. At T the second factor has the
  weight of epsilon and hence is epsilon; an equality tau=h epsilon
  becomes alpha lambda=h beta lambda. Nonzero cancellation gives
  alpha=h beta, contradicting ordinary irreducibility. Z is the intended
  intermediate on (5).
- For epsilon:T→C, U gives epsilon=n gamma and therefore
  f rho=delta epsilon alpha=(delta n)f, a source-action contradiction.
  At B, epsilon=h tau=h alpha lambda would give beta=h alpha after
  nonzero cancellation against lambda, again contradicting irreducibility.
  At O the second weight is -alpha. Z is intended.
- For rho:Z→O, U gives rho=h f and the same source-action contradiction.
  At B or T the first weight is -alpha or -beta. C is intended.
- For alpha rho:B→O, U gives alpha rho=k f=k gamma alpha;
  cancellation against alpha gives tau=k gamma, already excluded.
  At T, alpha rho=h beta rho would give alpha=h beta by cancellation
  against rho. C and Z are intended intermediates.
- For beta rho:T→O, U gives beta rho=n f and then
  f rho=(delta n)f, a source-action contradiction. At B, cancellation in
  beta rho=h alpha rho gives beta=h alpha. C and Z are intended.
- For f:U→O, B,Z,T require first factors below gamma,f,delta respectively.
  C is the intended intermediate.

Every cancellation just used is against a nonzero product. Thinness identifies
rays of the same stated endpoints and full weight. This proves (1), so a
corner quotient of the finite cover is the path algebra of (5).

That tree has two adjacent trivalent vertices C,Z and four leaves. Its
infinite brick family is explicit. Put k^2 at C,Z, let lambda be the
identity, and put k at U,O,B,T. Use column (1,0)^T on U→C, row (1,0)
on C→O, column (1,1)^T on B→Z, and column (1,s)^T on T→Z. The first
column and row make a common central endomorphism diagonal; the third
makes it scalar. The fourth distinguishes s under isomorphism. The family
works in every characteristic. Thus (4) is impossible.

## 5. If rho squares to zero, a terminal reverse is forced

Assume rho^2=0. Suppose, for a contradiction, that no lambda with
lambda alpha=rho exists. Then no equality alpha h=tau exists either:
postcomposing with alpha and using alpha rho=tau alpha!=0 identifies
h alpha=rho. Also tau=h gamma is impossible by the source-action
contradiction.

We first exclude the cross factorization

```text
beta rho=psi alpha.                                      (6)
```

In the faithful injective support at z, equivalently the projective support
in the opposite category, take rho,alpha,alpha rho,beta rho. In the
predivisibility order rho lies below both shifted rays. The B property puts
alpha below alpha rho, and (6) puts it below beta rho. The lower two
points are incomparable: one comparison gives lambda alpha=rho, and the
other puts the ordinary alpha in a proper layer. The upper two are
incomparable by cancellation against rho and irreducibility of alpha,beta.
This is the full four-point crown. Its four one-dimensional spaces with
three coefficients one and one coefficient s in k* give infinitely many
bricks. Finite type excludes (6).

Choose these eight lifts, again writing ray symbols for full weights:

| Lift | Object and weight |
|---|---|
| A | (x,-gamma) |
| B | (x,chi-gamma) |
| C | (y,0) |
| D | (y,chi) |
| E | (z,alpha) |
| F | (z,alpha-chi) |
| G | (t,alpha+chi-beta) |
| H | (t,alpha-chi-beta) |

The selected tree is

```text
G <--delta-- B --gamma--> D <--tau-- C --alpha--> E <--rho-- F <--beta-- H,
A --gamma--> C.                                          (7)
```

It has arm lengths (3,3,1) at C. Its only length-two paths are A→D with
image gamma tau, A→E with image f, and H→E with image beta rho. There
are no longer paths. All the displayed images are nonzero by (3).
We check (1).

- For delta:B→G, the intermediates A,C,E,F,H require first weights
  -chi, gamma-chi, f-chi, f-2chi, delta-2chi. They are negative or below
  whole rays. The remaining D would give delta=gamma h, excluded by
  unique proper paths of (2).
- For gamma:B→D, the intermediates A,C,E,F,H give the same absent
  first weights. The remaining G gives gamma=delta h, likewise excluded.
- For gamma:A→C, B requires a second factor below gamma; D or E
  requires negative second degree; F or H requires a first factor below
  f or delta. At G the first factor has weight delta+chi. If it
  existed, it would be a proper layer factoring f after postcomposition
  with alpha, which is impossible.
- Alpha and beta are ordinary, excluding all their extra factorizations.
- For tau:C→D, A requires a first factor of weight -gamma. At B,
  tau=h gamma gives the source-action contradiction. At E, tau=alpha h
  gives the excluded terminal reverse. F requires a first factor below
  alpha. At G, postcompose a proposed tau=u h with alpha. The
  nonzero h alpha has weight beta, so h alpha=beta, contradicting the
  ordinary arrow beta. At H, the same procedure would give a nonzero
  h alpha of weight beta+2chi. Such a ray does not exist: beta is
  right-cyclic for the primitive character chi and rho^2=0. This is the
  only use of square-zero nilpotence in the eight-lift proof.
- For rho:F→E, C gives the excluded factorization through alpha. At A,
  rho=h f=h gamma alpha gives the same forbidden factorization. At D,B,G
  the second weights are alpha-chi, f-chi, beta-chi, all below whole rays.
  At H the first weight is -beta.
- For gamma tau:A→D, B would supply a source action of weight chi
  on gamma and hence on f. At E, gamma tau=f h=gamma alpha h gives
  tau=alpha h by nonzero cancellation, an excluded reverse. F and H
  require first factors below f and delta. At G, postcomposition with
  alpha again gives h alpha=beta and factors an ordinary arrow. C is
  the intended intermediate.
- For f:A→E, B requires a second factor below f. D and G require
  proper successors of gamma or delta as factors of the whole f.
  F and H require first factors below f and delta. C is intended.
- For beta rho:H→E, C gives (6). At A the second factor is f, so
  beta rho=h f=h gamma alpha also gives (6). D,B,G require second
  factors below alpha,f,beta respectively. F is intended.

Thus the omitted Hom lines form an ideal and the quotient is kT for (7).

Here is an explicit infinite family for this tree, without a classification
input. First orient all three arms toward C. Put k^4 at C. On the two
long arms use the standard and opposite complete flags, with dimensions
1,2,3 and their inclusions. On the short arm use k^2, embedded by columns

```text
(1,1,1,0)^T,          (0,1,s,1)^T.                        (8)
```

Preserving both flags makes a central endomorphism diagonal. Compatibility
with the plane (8), using its first, fourth, second, and third rows in that
order, makes all four diagonal entries equal. An isomorphism between two
parameters similarly forces their equality. Since every arm map is injective,
all other endomorphisms are determined at the center. These are bricks.

Apply elementary kernel reflection at the sink C, then at the short-arm
leaf A (now a sink), and finally cokernel reflection at the long-arm leaf
G (a source). This gives exactly the orientation (7). The dimensions remain
4 at C, 3,2,1 on each long arm, and 2 at A. The first reflection's
incident map is surjective because the two 3-spaces span k^4. The next
map onto the short-arm 2-space is surjective for the same reason. The
last reflected map is the unchanged injective 1-space inclusion into a
2-space. These operations preserve the brick family and its parameters:
at a sink with surjective incident map, replace its space by the kernel
and reverse the arrows using the kernel projections; at a source use the
cokernel dually. The corresponding short exact sequence reconstructs the
original representation and all its morphisms from the reflected one.
Thus these are inverse fully faithful operations on the stated subcategories.
This is a direct construction, not a use of the Dynkin classification.

The resulting infinite family contradicts finite type of the corner quotient.
Therefore a reverse lambda with lambda alpha=rho must exist when rho^2=0.
Then (alpha lambda)alpha=alpha rho!=0, so alpha lambda is nonzero of
full weight chi. Primitivity gives alpha lambda=tau, supplying both
equalities in (4). Section 4 excludes this reverse.
No essential whole R common ray can occur with rho^2=0.

## 6. The higher-nilpotence case

Suppose instead rho^2!=0. Use the existing
[external incoming chain theorem](2026-09-08-074847-external-hom-chains-and-local-two-sided-obstructions.md),
Section 2, at the primitive root z. Let S_z be its cyclic return corner.
The source t of beta is outside S_z: an internal whole incoming Hom to z
has primitive transport on both endpoints, whereas beta is R.

If y, the source of alpha, were also outside S_z, that chain theorem
would compare the two whole incoming rays alpha,beta. They are distinct
ordinary terminal arrows, so either comparison contradicts irreducibility.
Therefore y lies inside S_z. Its whole incoming ray alpha has a primitive
reverse as in (4). Section 4 again gives a contradiction.

This excludes R in both nilpotence cases. Passing to the opposite category
excludes L and proves the theorem. The terminal-exit refinement is not a
load-bearing input: the earlier first/last endpoint-type result suffices.

## 7. The remaining integral equations

When every supporting generator squares to zero, the
[simple-path presentation](2026-09-08-062049-square-zero-loop-ideals-and-simple-path-equations.md)
and the [essential two-branch reduction](2026-09-08-063855-two-branches-and-uniqueness-of-controlled-contours.md)
present G_chi by essential whole chi-shiftable common rays. The theorem
makes all of them B. Controlling-source uniqueness gives distinct sources
in Y, hence at most |Y| rows; controlling-target uniqueness gives distinct
targets as well. Each row is individually primitive by the earlier path
proof.

Consequently there are no L/R essential-row graphs and no periods from
eliminating those rows. The earlier graph construction remains a valid
conditional construction, but its nontrivial components cannot occur in this
actual-companion setting. This removes that whole subsystem from the current
problem.

It does not make the remaining B rows scalar ray-weight relations: a B-output
path can have an initial B prefix, an effective L arrow, an effective R
arrow, and a final B suffix. The one-sided variables in these rows can
still meet other rows through interior positions. Neither their independence
nor saturation has been proved. Indicator coverage and the full
characteristic-two normed multiplicative-basis theorem remain open.

## 8. Dependency cost and audit

The proof uses the already reconstructed endpoint chains, primitive-return
transport, finite weight gradings, projective incidence quotients, whole-path
and two-branch facts, endpoint types, and the high-root external chain.
The finite corner quotient test is proved in Section 2. The new infinite
families are given explicitly in Sections 4 and 5.

The two tree shapes were suggested by the old manuscript's endpoint-factor
argument (body.tex, Section 6.1, source 8) and its one-sided diamond exclusion
(Section 6.4, source 24). Their old generated factorization lists, the
endpoint-factor theorem, extendable-zigzag theorem, remaining source catalogue,
and contour classification are not inputs. The displayed factorization checks
replace those lists by checking every retained intermediate directly. There
is one eight-vertex tree and one six-vertex tree, together with the already
used four-point crown. No computer search, certificate, or literature
classification enters this proof.

The bounded independent auditor checked both diagrams against every retained
intermediate, the omitted-Hom ideal argument, nonzero cancellations, and both
explicit families. Its full-weight separation and modulus clarification is
incorporated in Section 2. It separately verified that Section 5 requires
only rho^2=0, and checked the high-root argument in Section 6. The final
assembled-text audit passed. Its requested bridge from lambda alpha=rho
to both equalities in (4) is incorporated at the end of Section 5.
These were bounded audits of this argument and its stated interfaces,
not a fresh audit of the entire characteristic-two basis program.

## Canonical implications

At positive primitive character, essential whole controlled contours are
necessarily two-sided. In the square-zero character presentation this removes
all one-sided essential rows and their functional-graph periods, reducing the
open compatibility problem to the two-sided essential rows alone.
