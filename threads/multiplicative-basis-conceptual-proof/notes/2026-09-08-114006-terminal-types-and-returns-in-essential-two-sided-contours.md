Date: 2026-09-08T11:40:06+09:00
Agent: Codex; bounded independent audit by /root/audit_two_object_return
Status: proved/agent; general contour compatibility and the full basis theorem remain open

# Terminal types and returns in essential two-sided contours

## 1. Setting and conclusions

Let A0=kP be the actual categorical companion of a representation-finite
basic algebra over an algebraically closed field, in any characteristic.
Fix a positive primitive ray-weight character chi. At an object v with
local-generator character chi write q_v for that generator; at the other
objects put q_v=0. A chi-shiftable ray is L, R, or B according as only
its left action, only its right action, or both actions survive. In the
last case the two shifted rays agree. Composition is left to right.

An essential whole chi-shiftable common ray f:x→z has type B by the
[two-sided contour theorem](2026-09-08-111005-essential-whole-contours-have-two-sided-primitive-action.md).
Its two ordinary paths are internally vertex-disjoint, with unique whole
proper segments. Write their distinct ordinary terminal arrows as

```text
f=gamma alpha=delta beta,
alpha:y→z,      beta:t→z.                              (1)
```

The objects x,y,t,z are distinct. Each terminal arrow is B or R.
We prove:

1. The two terminal arrows cannot both be R. Dually, the two first
   arrows cannot both be L.
2. If alpha is B and beta is R, the entire gamma-alpha path consists
   of B arrows. There are whole reverse rays k:y→x and lambda:z→y
   with

   ```text
   gamma k=q_x,    k gamma=q_y,
   alpha lambda=q_y,    lambda alpha=q_z.              (2)
   ```

   The other path starts with an L arrow and ends with its R arrow beta.
   Moreover q_x²=q_y²=q_z²=0. The reverse rays themselves need not be B.
3. Consequently every such contour has one of two endpoint patterns:
   the pattern in part 2, allowing interchange of its branches; or
   both first arrows and both terminal arrows are B.

In the square-zero character presentation, the row in part 2 is exactly

```text
sum_(arrows of the all-B path)[b] - [first L] - [last R]=0. (3)
```

The other path can have further interior arrows, whose substitutions
vanish. Part 3 does not assert that paths in its second pattern are
entirely B. Nor does (3) make its L or R variables private across other
contours. Saturation and indicator coverage remain open.

## 2. The finite configurations used in the proof

We use exactly the full-weight separating finite cover and corner-quotient
test of Section 2 of the two-sided contour theorem. For the finitely many
displayed lifts (v_i,w_i), choose a positive integer weight separating
every actual ray weight from every unequal difference w_j-w_i. Choose
the modulus greater than both twice the maximal ray degree and the maximal
ray degree plus max_(i,j)|h(w_j-w_i)|. Then the Hom spaces between these
lifts are precisely their full-weight ray lines, with no wraparound.
The cover is representation-finite by the already proved weight-lifting
and fibre-sum argument, in every characteristic.

For an oriented tree with nonzero images of all paths, omitted Hom lines
span an ideal if every factorization of a selected path through a retained
intermediate uses selected path rays. Its corner quotient is then the
tree's path algebra. The checks in Sections 5 and 7 consider every retained
intermediate. Positivity excludes radical factorizations of identities.

We also use faithful projective and injective support incidence quotients.
A comparison r→s in projective support means r h=s; in injective support
it means h r=s. The existing four-point crown and four-leaf star arguments
give infinite brick families on those full subposets. For the star
1→c→u,v,w, put k² at c, k at the leaves, and use incoming column
(1,0)^T and outgoing rows (1,0),(1,1),(1,s). The fixed maps force scalar
endomorphisms and the parameter s distinguishes isomorphism classes.

We will also use a six-crown: three lower and three upper points whose
comparisons form an alternating six-cycle. Put k at all six points,
give five edges coefficient one and the last coefficient s∈k*. These
are bricks, and the alternating product ratio distinguishes s. No longer
paths or additional incidence relations occur.

In weight arithmetic a ray letter denotes its full weight. A ray below
a whole Hom generator by a positive multiple of chi does not exist.
A ray one chi above it, if present, is a proper endpoint layer. Such
a proper ray cannot factor a whole chi-shiftable ray. These are the whole-path and
endpoint-chain facts used in the preceding contour theorem; categorical
degree equality is never substituted for equality of full weights.

## 3. A return at the B terminal forces a return along its prefix

Assume alpha is B and beta is R. The product masks make gamma B
and delta L. Put xi=q_x, tau=q_y, and rho=q_z. Thus

```text
xi gamma=gamma tau,    tau alpha=alpha rho,
xi f=f rho≠0.                                         (4)
```

Suppose first that alpha has the reverse lambda in (2). We reuse the
six-lift tree and its full factorization check from Section 4 of the
two-sided contour theorem. Its lifts and selected arrows are

```text
U=(x,-gamma), C=(y,0), O=(z,alpha), B=(y,-chi),
Z=(z,alpha-chi), T=(t,alpha-chi-beta);

U→gamma C→alpha O,   B→alpha Z→lambda C,   T→beta Z.
```

Its longer images are tau, epsilon=beta lambda, rho, alpha rho,
beta rho, and f, all nonzero. Every below-whole, negative-weight, and
ordinary-arrow exclusion from that check remains unchanged. We spell out
every place where its former source-action contradiction must be replaced.

An equality rho=h f is impossible: f rho=(f h)f≠0 would contradict
the [no-return theorem](2026-09-08-094105-one-sided-contours-and-closed-two-sided-walks.md),
Section 5, which says f A0(z,x)=0. This deals also with a factorization
of lambda through U. If epsilon=n gamma, then

```text
f rho=delta epsilon alpha=(delta n)f.
```

Primitivity identifies delta n=xi. Since delta(n delta)=xi delta≠0,
this supplies a target action of character chi on delta, contrary to L.
The possible equality beta rho=n f has the same contradiction.
Finally, alpha rho=k f cancels against alpha to give tau=k gamma.

It follows that, unless tau=k gamma for some ray k, every unwanted
factorization remains excluded. The same six-vertex tree would then be
a finite-cover corner quotient. Its explicit infinite brick family in
the cited proof gives a contradiction. Hence k gamma=tau. The nonzero
product gamma k gamma=gamma tau identifies gamma k=xi. The primitive
return argument makes k whole; the same argument makes lambda whole.

Every nonempty ordinary prefix u of gamma, writing gamma=u v, satisfies

```text
u(v k)=xi,     u((v k)u)=xi u≠0.
```

Primitivity gives the first target generator in the second equation, so
u is B. Applying the product masks to successive B prefixes makes
each ordinary arrow of gamma B. This proves the claimed implication
without a nilpotence hypothesis.

## 4. Two preliminary restrictions when the terminal has no return

Continue with alpha B and beta R, but suppose alpha has no primitive
reverse. Then neither alpha h=tau nor h alpha=rho is possible: either
one, after nonzero multiplication by alpha, gives the other.

First, an equality beta rho=psi alpha is impossible. In injective support
at z, the four points rho,alpha,alpha rho,beta rho would form a full
crown. The lower pair are incomparable by the absent return and ordinary
irreducibility; the upper pair are incomparable by cancellation against
rho. This is precisely the crown in Section 5 of the preceding contour
theorem, whose proof does not use the former R type of f.

Second, an equality

```text
xi delta=gamma eta                                    (5)
```

is impossible. In projective support at x, take
1_x,gamma,xi gamma,f,xi delta. Their full order is the four-leaf star
1_x→gamma→xi gamma,f,xi delta. To check this, the two shifted prefixes
are incomparable by cancellation against xi and incomparability of gamma,
delta. Neither can lie below the whole f. An equality f h=xi gamma
would give alpha h=tau after cancellation against gamma. An equality
f h=xi delta would give a chi target action beta h on delta, contrary
to its type L. Reverse comparisons to gamma either put it in a proper
layer or have negative degree. Thus the full star gives a contradiction.

If gamma has a primitive reverse k, equation (5) follows from
xi delta=gamma(k delta). Its right side is nonzero. Consequently a
return for gamma forces a return for alpha. Together with Section 3,
either both returns exist or neither does.

If rho²≠0, the
[external incoming chain theorem](2026-09-08-074847-external-hom-chains-and-local-two-sided-obstructions.md),
Section 2, already forces a return for alpha. Indeed beta's source lies
outside the cyclic return corner S_z, since beta is R. If alpha had
no return, its source would lie outside too. The two whole incoming
generators would then be comparable, contradicting their ordinary
irreducibility. The remaining case is rho²=0 with neither return.

## 5. A nine-lift tree forces a return in the remaining mixed case

Assume rho²=0 and that neither return exists. Use the following lifts:

| Lift | Object and full weight |
|---|---|
| A | (x,0) |
| B | (x,chi) |
| C | (t,delta+chi) |
| D | (y,gamma) |
| E | (y,gamma-chi) |
| F | (z,f-chi) |
| G | (z,f-2chi) |
| H | (t,delta-2chi) |
| I | (t,delta) |

Select the tree

```text
A→xi B→delta C,     A→gamma D←tau E→alpha F←rho G←beta H,
A→delta I.                                            (6)
```

Its arm lengths at A are (2,5,1). The only paths of length two are
A→C, with image xi delta, and H→F, with image beta rho. All displayed
images are nonzero. Here is the complete check of extra intermediates.

- For xi:A→B, C has second weight -delta. D would give a reverse
  for gamma. E,F,G,H require first weights gamma-chi, f-chi, f-2chi,
  delta-2chi, all below whole. I gives xi=delta n and makes delta B.
- For delta:B→C, A has first weight -chi. D,E,F,G,H,I require first
  weights gamma-chi, gamma-2chi, f-2chi, f-3chi, delta-3chi, delta-chi.
- For gamma:A→D, B has second weight gamma-chi. C requires a proper
  successor of delta, which cannot factor the whole f after multiplication
  by alpha. E,F,G,H have first weights below gamma,f,f,delta. I compares
  gamma and delta, contradicting the two distinct proper paths.
- For tau:E→D, A gives tau=k gamma, an excluded reverse. B has second
  weight gamma-chi. At C, postcomposition by alpha gives a second factor
  of weight beta-chi. F gives tau=alpha h, another excluded reverse.
  G has first weight alpha-chi. At H, postcomposition by alpha gives a
  nonzero ray of weight beta+2chi, impossible since beta is right-cyclic
  for the primitive generator rho and rho²=0. At I, the same
  postcomposition would factor the ordinary beta nontrivially.
- Alpha:E→F and beta:H→G are ordinary arrows and have no radical
  factorization through a distinct retained lift.
- For rho:G→F, A,B,C,D,I have second weights f-chi, f-2chi, beta-2chi,
  alpha-chi, beta-chi. E gives rho=lambda alpha, the excluded return.
  H has first weight -beta.
- For delta:A→I, B has second weight delta-chi and C second weight
  -chi. D compares the two prefixes. E,F,G,H have first weights below
  gamma,f,f,delta.
- For xi delta:A→C, B is intended. D gives (5), and I supplies a
  chi target action on delta, contrary to L. E,F,G,H again have first
  weights below gamma,f,f,delta.
- For beta rho:H→F, G is intended. E gives the excluded cross
  beta rho=psi alpha. D,A,B,C,I have second weights alpha-chi, f-chi,
  f-2chi, beta-2chi, beta-chi.

Thus the omitted Hom lines form an ideal. The quotient is the path
algebra of (6), contradicted by the explicit family in Section 8 below.
At least one return exists; Sections 3–4 give both and the all-B path.

## 6. Two R terminal arrows cannot occur: the support restrictions

Now suppose instead that both alpha and beta are R. The product masks
make both gamma and delta L. In injective support at z use

```text
1_z, rho, alpha, beta, alpha rho, beta rho.
```

Unless one of the cross factorizations

```text
alpha rho=phi beta,       beta rho=psi alpha          (7)
```

occurs, their full order is
1_z→rho→alpha rho,beta rho and 1_z→alpha,beta. Here alpha cannot lie
below alpha rho: that would give a source action of character chi and
make it B. The same holds for beta. An equality rho=h alpha would
also make alpha B, since alpha h alpha=alpha rho≠0. Reverse comparisons
with rho put ordinary arrows in proper layers. The two ordinary arrows
are incomparable; cancellation against rho excludes comparability of their
successors. Comparisons from successors to ordinary arrows are likewise
excluded by proper layers. These exhaust the extra comparisons apart
from (7).

This tree has two adjacent trivalent vertices. Put k² at 1_z and rho,
identity on their connecting edge, and k at its four leaves. Use rows
(1,0),(0,1) at alpha,beta and (1,1),(1,s) at the other leaves.
The first two rows force a common central endomorphism to be diagonal,
the third makes it scalar, and the fourth distinguishes s. This infinite
brick family forces at least one cross. Relabel so alpha rho=phi beta.
Multiplication by gamma and cancellation against beta give

```text
gamma phi=xi delta.                                  (8)
```

Both crosses cannot occur. Otherwise delta psi=xi gamma, and projective
support at x would contain the full six-crown

```text
lower: xi, gamma, delta;       upper: xi gamma, xi delta, f;
xi→xi gamma,xi delta; gamma→xi delta,f; delta→xi gamma,f.
```

The missing lower-to-upper comparisons are excluded by f being whole and
gamma,delta being L. Comparisons xi→gamma,delta make whole rays proper;
reverse comparisons supply a forbidden target action. The prefixes are
incomparable, as are their successors by cancellation against xi. A
successor cannot lie below f. Finally f h=xi gamma gives a chi target
action alpha h on gamma, and f h=xi delta similarly contradicts delta
being L. Reverse upper-to-lower comparisons are excluded by these same
incomparabilities and the displayed edges. This proves fullness and gives
the six-crown contradiction. We retain

```text
alpha rho=phi beta,       beta rho≠psi alpha for every psi. (9)
```

We must also have rho²=0. Otherwise both R terminal arrows have their
sources outside S_z, so the high-root incoming chain compares them,
contradicting ordinary irreducibility.

## 7. The same nine-vertex tree excludes the remaining two-R case

Use the full-weight cover with lifts

| Lift | Object and full weight |
|---|---|
| A | (x,0) |
| B | (x,chi) |
| C | (y,gamma+chi) |
| D | (t,delta) |
| E | (y,gamma-chi) |
| F | (z,f-chi) |
| G | (z,f-2chi) |
| H | (t,delta-2chi) |
| I | (y,gamma) |

Select

```text
A→xi B→gamma C,     A→delta D←phi E→alpha F←rho G←beta H,
A→gamma I.                                           (10)
```

This has exactly the abstract tree and orientation of (6). The only
length-two images are xi gamma:A→C and beta rho:H→F. We check every
extra intermediate; phi is not assumed ordinary.

- For xi:A→B, C has second weight -gamma. D or I would supply a
  primitive return for delta or gamma, making that L prefix B. E,F,G,H
  require first weights gamma-chi, f-chi, f-2chi, delta-2chi.
- For gamma:B→C, A has first weight -chi. D,E,F,G,H,I require first
  weights delta-chi, gamma-2chi, f-2chi, f-3chi, delta-3chi, gamma-chi.
- For delta:A→D, B has second weight delta-chi. C supplies a proper
  successor of gamma, unable to factor the whole f after postcomposition
  by beta. E,F,G,H have first weights below gamma,f,f,delta. I compares
  the two proper prefixes.
- For phi:E→D, A would give phi=n delta and alpha rho=n f. Then
  f rho=(gamma n)f identifies gamma n=xi and makes gamma B, impossible.
  B has second weight delta-chi. At C, postcompose with beta: the
  second factor would have weight alpha-chi. At F, phi=alpha h gives
  h beta=rho by cancellation in alpha rho=alpha h beta; beta rho≠0
  then makes beta B. G has first weight alpha-chi. At H,
  postcomposition with beta would give a nonzero ray of weight beta+2chi,
  excluded by right-cyclicity and rho²=0. At I, postcomposition factors
  the ordinary alpha as h beta.
- Alpha:E→F and beta:H→G are ordinary arrows.
- For rho:G→F, A,B,C,D,I have second weights f-chi, f-2chi, alpha-2chi,
  beta-chi, alpha-chi. E gives rho=h alpha and makes alpha B. H has
  first weight -beta.
- For gamma:A→I, B has second weight gamma-chi, C second weight -chi,
  and D compares the two prefixes. E,F,G,H have first weights below
  gamma,f,f,delta.
- For xi gamma:A→C, B is intended. At D, xi gamma=delta eta gives
  eta alpha=beta rho by multiplication with alpha and cancellation against
  delta, contradicting (9). I supplies a target chi action on gamma,
  contrary to L. E,F,G,H have first weights below gamma,f,f,delta.
- For beta rho:H→F, G is intended. E contradicts (9). A,B,C,D,I have
  second weights f-chi, f-2chi, alpha-2chi, beta-chi, alpha-chi.

In the phi-through-H check the second factor before postcomposition has
local weight 2chi. We do not identify it with a particular square: the
nonzero postcomposition would have weight beta+2chi, which is absent.
Thus no square-zero assumption at t or another object is hidden here.

The omitted lines again form an ideal. Section 8 contradicts finite type
of the resulting tree quotient. Both R terminals are impossible.
Passing to the opposite category excludes two L initial arrows.

## 8. An explicit infinite family for the common nine-vertex tree

Initially orient all three arms toward A. Put V=k^6 at A. On the
five-edge arm use the standard full flag of dimensions 1,2,3,4,5, with
all maps inclusions toward V. On the two-edge arm use

```text
span(e5,e6) ⊂ span(e3,e4,e5,e6) ⊂ V.
```

On the short arm put k³ and embed it by the matrix M_s whose six rows are

```text
(0,1,1), (1,0,0), (1,0,1), (0,1,0), (1,s,0), (0,0,1),  s∈k*.
```

An endomorphism of V preserving both flags is block diagonal with three
upper-triangular 2-by-2 blocks [[a_i,b_i],[0,d_i]]. Compatibility with the
even rows of M_s makes the endomorphism of k³ equal to
diag(d_1,d_2,d_3). Let v_1=(0,1,1), v_2=(1,0,1), v_3=(1,s,0).
The odd rows then say

```text
a_i v_i+b_i e_i=v_i diag(d_1,d_2,d_3).
```

Their zero ith coordinates give b_i=0; their other nonzero coordinates
make all a_i and d_i equal. Since all arm maps are injective, the
endomorphism on each arm is determined at V. The representation is a
brick. The same equations for an isomorphism between parameters s,t first
force a common nonzero scalar using the five fixed nonzero off-diagonal
entries, and the remaining entry forces s=t.

The initial orientation is C→B→A, H→G→F→E→D→A, I→A.
Reflect first at the sink A, then at the successive sources C,H,G,F.
This gives exactly the orientation (6), and hence (10). Dimensions stay

```text
A:6, B:4, C:2, D:5, E:4, F:3, G:2, H:1, I:3.
```

The first incident map is surjective because the standard 5-space and
the opposite 4-space span V. Each later total outgoing map is injective:
a nonzero kernel at a source would split off a source simple, contradicting
the retained nonsimple brick property. The reflection operations are the
elementary kernel/cokernel constructions explained in Section 5 of the
preceding contour theorem. Their short exact sequences reconstruct the
original representation and every morphism, so they preserve brickness and
the parameter distinctions. This constructs infinitely many bricks for
the desired orientation over every algebraically closed field. Neither
the Dynkin classification nor a computation is used.

## 9. The first arrow, local squares, and exact row

Return to the mixed-terminal case and its reverses (2). Let a be the
first ordinary arrow of the delta branch. It is L or B, since xi a≠0.
Also f lambda=gamma tau=xi gamma, so a lies below xi gamma in projective
support at x. If a were B, the four points

```text
xi,a;        xi gamma,xi a
```

would be a full crown. Both lower-to-upper comparisons are present for
each lower point. Comparability of the upper points would cancel xi and
compare the two distinct proper prefixes gamma,a. A comparison xi→a
makes the ordinary a proper. Conversely a h=xi would give a primitive
return for a; the primitive-return chain from Section 4 of
[the return theorem](2026-09-07-202807-primitive-returns-cyclic-corners-and-forest-reduction.md)
would then compare a with gamma, again impossible. Thus a is L.

The no-return theorem for f and its opposite now gives

```text
0=f(lambda k)=xi²,        0=(lambda k)f=rho².
```

If tau²≠0, the high-root primitive-factorization theorem, Section 7 of
the return theorem, applies to k gamma=tau and alpha lambda=tau.
It places x,z inside the cyclic return corner S_y. That full corner is
cyclic Nakayama; its whole ray f:x→z therefore has a nonzero reverse
product, contrary to no-return. Hence tau²=0 as well.

Every arrow on the gamma-alpha path is B. On the other path the first
arrow is L and the last is R. The product masks therefore retain exactly
the first and last substitutions there, and every B substitution on the
first path. This is (3).

Finally, if both terminals are B, both first arrows must be B. Two L
first arrows are excluded by Section 7 and duality; mixed first types
would invoke the opposite of the mixed-terminal theorem and force a
terminal R arrow. This proves the two endpoint alternatives in Section 1.

## 10. Dependency cost, audit, and the remaining problem

The proof uses the reconstructed endpoint chains, primitive returns,
finite weight covers, incidence supports, whole paths, two-branch theorem,
product masks, no-return theorem, and high-root external chain. It reuses
the six-lift factorization check from the preceding contour theorem with
all changed cases identified in Section 3. Its new longer obstruction is
one nine-vertex tree, used with two explicitly checked sets of lift weights.
Its module family is given in Section 8. The other obstructions are the
four-point crown, four-leaf star, six-vertex tree, and six-crown.

These are explicit local diagram arguments. No old generated factorization
list, contour classification, overlap catalogue, cleaving-functor theorem,
or algebra-standardness theorem is an input. The pre-existing companion
basis used throughout is the independently constructed graded companion's
basis; a basis for the original characteristic-two algebra is not assumed.
No computation or new literature input enters this proof.

The independent auditor checked the mixed six-lift adaptation, its prefix
argument, every retained intermediate in both nine-lift constructions, all
support orders, the parameter family and reflection sequence, the first-arrow
crown, and all three square-zero conclusions. The finite-cover convention
is explicitly retained in Section 2. The assembled-text audit passed after
restricting its whole-path exclusion explicitly to chi-shiftable whole rays;
every use of that exclusion in the proof is within this scope.
These are bounded audits of the stated
argument and interfaces, not an audit of the entire characteristic-two program.

The remaining second endpoint pattern can still contain interior one-sided
arrows. Even for rows (3), occurrence of their one-sided variables in other
rows has not been excluded. Thus this theorem does not establish a saturated
integral presentation, the weaker coverage condition T⊂K, or the full
normed multiplicative-basis theorem.

## Canonical implications

Essential whole two-sided contours now have only the two endpoint patterns
of Section 1. The mixed pattern has a completely two-sided branch with
primitive returns, an opposite branch starting L and ending R, and
square-zero generators at the three specified return vertices. Its masked
row has the exact form (3). The other endpoint pattern and global row
compatibility remain open.
