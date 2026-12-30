Date: 2026-07-13 08:15 JST
Agent: codex
Type: proof

# The adjacent two-fan order-four identity

## 0. Outcome

The finite order-four gate left open in
`2026-07-13-0752-codex-two-branch-flux-propagation-and-fourth-moment.md`
closes for the natural wall-completed adjacent packet, with arbitrary rail
wall flags and arbitrary projective-injective stub counts.

Let `J` be a set of `h` matched rails.  A subset `L` records the rails whose
inner arm is nonprojective and therefore has a singleton projective tail; a
subset `R` records the rails whose outer arm is noninjective and therefore
has a singleton injective successor.  Put

```text
lambda=|L|,       mu=|R|,       omega=|L cap R|.           (0.1)
```

Attach `c` projective-injective stubs to the first fan and `d`
projective-injective stubs to the second.  Call the resulting packet
`Delta(J;L,R;c,d)`.  Reversal is

```text
Delta(J;L,R;c,d)^op = Delta(J;R,L;d,c).                   (0.2)
```

> **Adjacent two-fan theorem (ATF).**  For every admissible
> `(h,lambda,mu,omega,c,d)`, the Q and S factor-ladder polynomials of
> `Delta(J;L,R;c,d)` agree.

No full-coverage hypothesis is needed for this packet identity.  Therefore
every full-coverage acyclic exact marked TQ whose reduced nonlinear core is
one such packet has reversal-invariant profile after multiplication by the
ordinary paired sigma-string factors.

The proof has the desired Eulerian form

```text
accepted polynomial = symmetric serial bulk - total rejected fan flux.   (0.3)
```

The rejected flux consists of the one-fan correction, all bad endpoint
pairs, and the successor triples lying immediately above those pairs.  There
are no other exceptional states.  After their complete symbolic sum, the
flux is symmetric under `(lambda,c)<->(mu,d)`.  Thus the fourth moment is a
reversal coboundary in this entire packet family.

The theorem contains all three compulsory controls:

```text
hereditary D4:       h=3, L=J, R=empty, c=d=0;
16-vertex witness:  h=4, L=J, |R|=1, c=d=0;
Theorem ST1:         h=1, L=R=empty, arbitrary c,d>=1.    (0.4)
```

It does not yet include unmatched injective-only first-fan arms or unmatched
projective-only second-fan arms.  Those are a strictly broader boundary
decoration, not hidden in the words “arbitrary rail wall flags.”

## 1. The packet and its exact clauses

The central rails are

```text
a -> x_j -> m -> y_j -> z,                   j in J.      (1.1)
```

The translations are

```text
tau(m)=a,             tau(y_j)=x_j,          tau(z)=m.    (1.2)
```

For `j in L`, add a projective root `p_j` and

```text
p_j -> a,             tau(x_j)=p_j.                       (1.3)
```

For `j notin L`, declare `x_j` projective.  Dually, for `j in R`, add an
injective successor `s_j` and

```text
z -> s_j,             tau(s_j)=y_j,                       (1.4)
```

while for `j notin R`, declare `y_j` injective.  The first PI stub set `C`
has arrows `a->gamma->m`; the second PI stub set `D` has arrows
`m->delta->z`.  Thus

```text
P={a,p_j (j in L),x_j (j notin L)} union C union D,
I={z,s_j (j in R),y_j (j notin R)} union C union D.       (1.5)
```

This is an acyclic exact multiplicity-free marked translation quiver.  Its
only nonsingleton meshes end at `m,z` when both displayed fan sizes are at
least two.

Fix a deleted set.  Write

```text
X={j:x_j selected},       Y={j:y_j selected},
K=X cap L,                W=X-L,
k=|K|,                    w=|W|,
ell=|Y|,                  q=|K cap Y|.                    (1.6)
```

The first fan has the exact clauses

```text
x_j selected, j in L   => a selected,

m selected => C selected, or W nonempty,
              or [a selected and k>=2],

y_j selected => m selected and the preceding condition
                holds after replacing X by X-{j}.         (1.7)
```

Assume now that no second PI stub is selected.  Starting at `z`, the first
four nonwall layers give coefficient

```text
(ell-1)(k-1)-q                                           (1.8)
```

at `a`.  More completely, for `ell>=2`, the selected first PI stubs have
coefficient `ell-1`, and a selected projective inner arm `x_j`, `j notin L`,
has coefficient

```text
ell-1-1_(j in Y).                                        (1.9)
```

Consequently `z` is selectable exactly when `m` is selected and one of

```text
C is nonempty;
some selected j in W has ell-1-1_(j in Y)>0;
a is selected and (ell-1)(k-1)-q>0                       (1.10)
```

holds.  A selected second PI stub makes `z` automatically selectable.  For
`j in R`, the immediate successor clause is exactly

```text
s_j selectable iff z is selected and the z-test
                      remains true after Y -> Y-{j}.      (1.11)
```

Equations `(1.7)`--`(1.11)` are the complete Q clauses.  The complete S
clauses are obtained by the literal transpose

```text
(L,C,a,x,p) <-> (R,D,z,y,s).                              (1.12)
```

In particular, `(1.8)` is the flux
`(ell-1)(k-1)-q` of the 07:52 note with all wall coefficients retained.

## 2. Exhaustion of the exceptional endpoint and successor states

The ordinary endpoint failures `ell=0,1` occur for every upstream state.  We
now remove them, assume `C=D=empty`, and impose all first-fan eligibility
clauses `(1.7)`.  Every further bad endpoint state has `ell=2` and belongs to
exactly one of the following three rows:

```text
M:  w=0, k=3, and Y is a two-subset of K;

A:  w=2, k=0 or 1, and Y=W;

B:  w=1, k=2, and Y consists of W and one member of K.    (2.1)
```

Here the letter `A` is only a row label, not the root `a`.

### Proof of exhaustion

If `w=0`, first-fan eligibility gives `k>=2`.  At `ell=2`, the nominal
inequality failure is `k-1<=q`.  The case `k=2` is eliminated because
`(1.7)` permits only outer indices outside `K`; hence `q=0`.  The only
remaining case is `k=3,q=2`, row M.  For `ell>=3`,

```text
(ell-1)(k-1)>q
```

for every eligible state.

If `w>0`, every `ell>=3` state reaches a projective arm by `(1.9)`.  At
`ell=2`, failure means `W subset Y` and `k-1<=q`.  If `w=1,k<=1`, the unique
member of `W` is itself ineligible as an outer index by `(1.7)`.  The
surviving possibilities are exactly `w=2,k<=1,Y=W` and
`w=1,k=2,Y=W union {one K}`, rows A and B.  This proves `(2.1)`.

For a good endpoint with `ell=2`, deleting any selected distinguished outer
arm leaves `ell=1`; hence every selected successor-capable arm loses its
successor.  For `ell=3`, a successor is lost exactly when deleting its arm
produces one of the pairs `(2.1)`.  Thus all nonordinary successor failures
are:

```text
M1: Y=K for a three-set K; a successor on j in K cap R is lost;
M2: Y contains two elements of a three-set K and one j outside K;
    the successor on j is lost when j in R;

A1: Y=W union {j}, |W|=2; the successor on j is lost when j in R;

B1: Y=W union K, |W|=1, |K|=2; successors on K cap R are lost;
B2: Y={W, one K, j} with j outside W union K; the successor on j
    is lost when j in R.                                  (2.2)
```

No `ell>=4` state can lose a successor, because its reduced endpoint still
has at least three outer arms and is outside `(2.1)`.  This proves that
`(2.1)`--`(2.2)` are exhaustive and that moments through order four suffice.
The S-side list is exactly its transpose `(1.12)`.

In the symmetric wall-free sector `L=R=J`, row M2 has total multiplicity

```text
binom(h,3) * 3 * (h-3) = 12 binom(h,4),                   (2.3)
```

which recovers the sharp fourth moment of the 07:52 note.

## 3. The symbolic rejected-flux sum

Put

```text
rho=1+t,                    A_j=1+t rho^j.                 (3.1)
```

As usual, `binom(n,j)=0` outside its natural range.  Negative powers of
`rho` below are harmless Laurent notation; every boundary specialization is
an ordinary polynomial.

The one-fan rejected packet at the first fan is

```text
G_lambda = rho^(lambda+1)
  + h t^2 rho^lambda
  + lambda(h-lambda)t^4 rho^(lambda-1)
  + binom(lambda,2)t^4(1+rho)rho^(lambda-2).              (3.2)
```

This is exactly the one-branch `G_(h-lambda,0,lambda)` from the normalized
one-branch theorem.

We now sum the second-fan wall-free rejection.  For an eligible outer set of
size `g`, of which `u` indices belong to `R`, define

```text
P(g,u)=t^2[
  binom(g,2)rho^mu
 -binom(g-u,2)rho^mu
 -u(g-u)rho^(mu-1)
 -binom(u,2)rho^(mu-2)],

B(g,u)=rho^mu(1+g t)+P(g,u).                              (3.3)
```

The first two terms of `B` are the rejected `ell=0,1` layers.  The term `P`
is the total loss over good two-subsets: if a pair contains `j` members of
`R`, its successor factor drops from `rho^mu` to `rho^(mu-j)`.

For the bad pairs and triples put

```text
Q(j)=t^2 rho^(mu-j),
T(j)=t^3(rho^mu-rho^(mu-j)).                              (3.4)
```

Thus `Q(j)` changes a nominally good pair into a bad endpoint, while `T(j)`
is the loss of `j` immediate successors above a bad pair.

The sum of first-fan states with no selected PI stub and with `m` eligible is

```text
U=rho^(h-lambda)-1+t(rho^h-1-lambda t).                   (3.5)
```

There are two outer-eligibility corrections.  The state `w=1,k<=1` removes
the unique member of `W` from the eligible outer set; the state `w=0,k=2`
removes both members of `K`.  Their total contribution is

```text
E = (t rho+lambda t^3){
      (mu-omega)[B(h-1,mu-1)-B(h,mu)]
     +(h-lambda-mu+omega)[B(h-1,mu)-B(h,mu)]}

  +t^3 sum_(q=0)^2 binom(omega,q)binom(lambda-omega,2-q)
                 [B(h-2,mu-q)-B(h,mu)].                  (3.6)
```

It remains to insert rows M, A, B of `(2.1)` and the triples over them.  Put

```text
r_0=mu-omega,             n_0=h-lambda-mu+omega.          (3.7)
```

The three exact corrections are

```text
X_M = t^4 sum_(q=0)^3 binom(omega,q)binom(lambda-omega,3-q)
 { sum_(u=0)^2 binom(q,u)binom(3-q,2-u)Q(u)
   +T(q)+3(mu-q)T(1)},                                   (3.8)

X_A = (t^2 rho+lambda t^4)
 sum_(q=0)^2 binom(r_0,q)binom(n_0,2-q)
 {Q(q)+(mu-q)T(1)},                                      (3.9)

X_B = t^4 sum_(q_w=0)^1 binom(r_0,q_w)binom(n_0,1-q_w)
             sum_(q_k=0)^2 binom(omega,q_k)
                              binom(lambda-omega,2-q_k)
 {q_k Q(q_w+1)+(2-q_k)Q(q_w)
   +T(q_k)+2(mu-q_w-q_k)T(1)}.                           (3.10)
```

Every term has a direct state meaning from `(2.1)`--`(2.2)`.  For example,
the factor `3(mu-q)T(1)` in `(3.8)` chooses a two-subset of a selected
three-set and then a distinguished successor index in `R` outside that
three-set.  Thus `(3.8)` contains `(2.3)` literally rather than by
interpolation.

Let `J(lambda,mu,omega;c)` denote the complete rejected second-fan flux when
no second PI stub is selected.  The exhaustive sum is

```text
J = rho^(mu+c+h-lambda) A_lambda

 +t{[(rho^c-1)rho^(h-lambda)A_lambda+U]B(h,mu)
      +E+X_M+X_A+X_B}.                                   (3.11)
```

The first line is the `m`-absent stratum.  In the second line,
`(rho^c-1)` is the nonempty first-PI-stub sector, `U` is the wall-free
first-fan sector, `(3.6)` repairs the two small outer-eligibility states, and
`(3.8)`--`(3.10)` are the complete endpoint/successor corrections.  Hence
`(3.11)` follows from the disjoint classification and contains no
unaccounted state.

## 4. Symmetric bulk minus flux

Before the second fan is tested, the accepted first-fan packet is the
one-branch tensor

```text
P_1=rho^(h-lambda)
       [rho^c A_lambda A_h-t G_lambda].                   (4.1)
```

The `lambda` projective tails contribute `rho^lambda`.  Summing the second
PI stubs gives `rho^d`; whenever one is selected, `z` and all `mu` immediate
successors have the bulk factor `A_mu`.  When none is selected, the deficit
is precisely `(3.11)`.  Therefore the exact Q polynomial is

```text
F_Q(lambda,mu,omega;c,d)
 =rho^lambda[rho^d A_mu P_1-t J(lambda,mu,omega;c)].       (4.2)
```

Equivalently,

```text
F_Q = rho^(h+c+d) A_lambda A_h A_mu
      -t Psi(lambda,mu,omega;c,d),                         (4.3)

Psi(lambda,mu,omega;c,d)
 =rho^(h+d)A_mu G_lambda
   +rho^lambda J(lambda,mu,omega;c).                       (4.4)
```

The first term of `(4.3)` is the serial implication bulk.  It is manifestly
invariant under

```text
(lambda,c)<->(mu,d).                                      (4.5)
```

The rejected flux is invariant too:

```text
Psi(lambda,mu,omega;c,d)
 =Psi(mu,lambda,omega;d,c).                               (4.6)
```

Here is a direct algebra check of the last identity.  In `(3.3)`--`(3.10)`
replace every binomial coefficient by its falling-factorial formula, expand
the sums of lengths at most four, and temporarily regard

```text
rho^h, rho^lambda, rho^mu, rho^c, rho^d                   (4.7)
```

as independent Laurent indeterminates.  On collecting the difference of
the two sides of `(4.6)`, every coefficient has the common factor

```text
rho-1-t.                                                  (4.8)
```

No numerical value of any parameter is used.  The remaining coefficients
are ordinary polynomials in `h,lambda,mu,omega,t,rho`; `(4.8)` is obtained
using only

```text
binom(x,2)=x(x-1)/2,
binom(x,3)=x(x-1)(x-2)/6                                  (4.9)
```

and collection.  Since `rho=1+t`, the difference vanishes.  This proves
`(4.6)`, and `(4.3)` proves Theorem ATF.  The calculation is an identity in
the six symbolic counts, not a bounded verification.

As an independent diagnostic, a scratch Boolean enumerator reconstructed
`(1.7)`--`(1.11)` and agreed with `(4.2)` for every four-type rail packet
through `h=3`, all `c,d<=1`, and several hostile `h=4,5` packets.  This check
is not proof input.

## 5. Mandatory controls

### 5.1 Hereditary `D_4`

For

```text
h=lambda=3,       mu=omega=c=d=0,                         (5.1)
```

formula `(4.2)` simplifies to

```text
F_Q=F_S=rho^3(1+t^2)^2[6]_t                              (5.2)
```

with coefficient list

```text
[1,4,9,16,23,28,30,28,23,16,9,4,1].                     (5.3)
```

This is exactly the audited hereditary `D_4` factor-ladder profile.

### 5.2 The sixteen-vertex fourth-moment witness

Take

```text
h=lambda=4,       mu=omega=1,       c=d=0.                (5.4)
```

Thus every inner rail has a projective tail and exactly one outer rail has
an immediate successor.  This is the sixteen-vertex TQ in the 07:52 note.
Formula `(4.2)` gives the deleted-size profile

```text
[1,5,14,32,63,110,179,274,389,
 497,547,495,350,182,64,13,1].                            (5.5)
```

Reversing `(5.5)` gives the kept-size profile recorded there,

```text
[1,13,64,182,350,495,547,497,389,
 274,179,110,63,32,14,5,1],                              (5.6)
```

and both sides have `3216` states.  The distinguished bad-successor witness
is one of the row-M2 terms in `(3.8)`.

### 5.3 The one-through serial theorem

For

```text
h=1,       lambda=mu=omega=0,       c,d>=1,               (5.7)
```

the packet is exactly `Xi_(c,d)` of Theorem ST1.  Formula `(4.2)` becomes

```text
F_Q=F_S
 =rho(1+t rho)(rho^(c+1)-t)(rho^(d+1)-t),                 (5.8)
```

which is the ST1 formula.  At `c=d=1` it is
`rho(1+t rho)^3` with profile `[1,4,9,13,13,9,4,1]`.

## 6. Scope and next boundary

The order-four obstruction of the minimally wall-completed adjacent packet
is now closed.  Combining this theorem with the prior reduced-core results
settles every adjacent serial core whose unmatched arms are PI stubs and
whose matched rails end at the first available projective/injective walls.

The next genuine extension is not another moment: it is the boundary type
omitted here.  One may attach unmatched injective-only arms at the first fan
or unmatched projective-only arms at the second fan.  Their reversal swaps
the two counts, but they alter the first-layer coefficients rather than only
the PI absorption flag.  A general exactly-two-branch theorem must either
extend `(3.11)` to those two arm classes or show that actual AR realizability
removes them.

No general two-branch OP theorem, no all-acyclic-TQ theorem, and no general
OP theorem is asserted here.

## Proposed ledger changes

None without owner instruction.  If later recorded, Theorem ATF and the
order-four flux identity should be `proved/agent`; general two-branch OP and
general OP remain open.
